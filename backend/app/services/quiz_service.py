"""Quiz service with caching and business logic"""
from sqlalchemy.orm import Session
from typing import Optional, List, Dict
from cachetools import TTLCache
from ..models import Quiz, Question
from ..schemas import KeyEntities, QuestionResponse, QuizResponse, QuizListItem
from .scraper import WikipediaScraper
from .llm_service import LLMService


class QuizService:
    """Service to handle quiz generation and retrieval"""
    
    def __init__(self):
        self.scraper = WikipediaScraper()
        self.llm_service = LLMService()
        # Cache to prevent duplicate scraping (bonus feature)
        # Cache for 1 hour (3600 seconds)
        self.url_cache = TTLCache(maxsize=100, ttl=3600)
    
    def generate_quiz(self, url: str, db: Session) -> QuizResponse:
        """
        Generate quiz from Wikipedia URL
        
        Args:
            url: Wikipedia article URL
            db: Database session
            
        Returns:
            QuizResponse with all quiz data
        """
        # Check if URL already exists in database (bonus: caching)
        existing_quiz = db.query(Quiz).filter(Quiz.url == str(url)).first()
        if existing_quiz:
            return self._build_quiz_response(existing_quiz)
        
        # Check in-memory cache
        if str(url) in self.url_cache:
            cached_data = self.url_cache[str(url)]
            # Return cached quiz from database
            quiz = db.query(Quiz).filter(Quiz.id == cached_data["quiz_id"]).first()
            if quiz:
                return self._build_quiz_response(quiz)
        
        # Scrape Wikipedia article
        scraped_data = self.scraper.scrape_article(str(url))
        
        # Generate quiz using LLM
        quiz_questions = self.llm_service.generate_quiz(
            title=scraped_data["title"],
            summary=scraped_data["summary"],
            content=scraped_data["content"],
            sections=scraped_data["sections"]
        )
        
        # Generate related topics
        related_topics = self.llm_service.generate_related_topics(
            title=scraped_data["title"],
            content=scraped_data["content"],
            sections=scraped_data["sections"]
        )
        
        # Create Quiz record
        quiz = Quiz(
            url=str(url),
            title=scraped_data["title"],
            summary=scraped_data["summary"],
            key_entities=scraped_data["key_entities"],
            sections=scraped_data["sections"],
            related_topics=related_topics,
            raw_html=scraped_data["raw_html"]  # Bonus: store raw HTML
        )
        
        db.add(quiz)
        db.flush()  # Get quiz.id
        
        # Create Question records
        for q_data in quiz_questions:
            question = Question(
                quiz_id=quiz.id,
                question_text=q_data["question"],
                options=q_data["options"],
                correct_answer=q_data["answer"],
                explanation=q_data.get("explanation"),
                difficulty=q_data["difficulty"],
                section=q_data.get("section"),
                order=q_data["order"]
            )
            db.add(question)
        
        db.commit()
        db.refresh(quiz)
        
        # Cache the result
        self.url_cache[str(url)] = {"quiz_id": quiz.id}
        
        return self._build_quiz_response(quiz)
    
    def get_quiz_by_id(self, quiz_id: int, db: Session) -> Optional[QuizResponse]:
        """Get quiz by ID"""
        quiz = db.query(Quiz).filter(Quiz.id == quiz_id).first()
        if not quiz:
            return None
        return self._build_quiz_response(quiz)
    
    def get_all_quizzes(self, db: Session, skip: int = 0, limit: int = 100) -> List[QuizListItem]:
        """Get all quizzes (for history tab)"""
        quizzes = db.query(Quiz).order_by(Quiz.created_at.desc()).offset(skip).limit(limit).all()
        
        result = []
        for quiz in quizzes:
            result.append(QuizListItem(
                id=quiz.id,
                url=quiz.url,
                title=quiz.title,
                created_at=quiz.created_at,
                question_count=len(quiz.questions)
            ))
        
        return result
    
    def _build_quiz_response(self, quiz: Quiz) -> QuizResponse:
        """Build QuizResponse from Quiz model"""
        questions = []
        for q in sorted(quiz.questions, key=lambda x: x.order):
            questions.append(QuestionResponse(
                id=q.id,
                question=q.question_text,
                options=q.options,
                answer=q.correct_answer,
                difficulty=q.difficulty,
                explanation=q.explanation,
                section=q.section,
                order=q.order
            ))
        
        return QuizResponse(
            id=quiz.id,
            url=quiz.url,
            title=quiz.title,
            summary=quiz.summary,
            key_entities=KeyEntities(**quiz.key_entities) if quiz.key_entities else None,
            sections=quiz.sections,
            quiz=questions,
            related_topics=quiz.related_topics,
            created_at=quiz.created_at
        )
