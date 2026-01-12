"""LLM service for quiz generation using Gemini via LangChain"""
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import PromptTemplate
from langchain.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field
from typing import List, Optional
import json
from ..config import settings


class QuizQuestion(BaseModel):
    """Schema for a single quiz question"""
    question: str = Field(description="The quiz question text")
    options: List[str] = Field(description="Four answer options (A-D)")
    answer: str = Field(description="The correct answer (must be one of the options)")
    difficulty: str = Field(description="Difficulty level: easy, medium, or hard")
    explanation: str = Field(description="Brief explanation of the correct answer")
    section: Optional[str] = Field(description="The article section this question relates to")


class QuizOutput(BaseModel):
    """Schema for complete quiz output"""
    questions: List[QuizQuestion] = Field(description="List of 5-10 quiz questions")


class RelatedTopics(BaseModel):
    """Schema for related topics"""
    topics: List[str] = Field(description="List of 5-8 related Wikipedia topics")


class LLMService:
    """Service to interact with Gemini LLM for quiz generation"""
    
    def __init__(self):
        """Initialize Gemini model"""
        if not settings.GEMINI_API_KEY:
            raise ValueError("GEMINI_API_KEY not configured")
        
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-pro",
            google_api_key=settings.GEMINI_API_KEY,
            temperature=0.7,
            convert_system_message_to_human=True
        )
        
        # Setup parsers
        self.quiz_parser = PydanticOutputParser(pydantic_object=QuizOutput)
        self.topics_parser = PydanticOutputParser(pydantic_object=RelatedTopics)
    
    def generate_quiz(
        self,
        title: str,
        summary: str,
        content: str,
        sections: List[str]
    ) -> List[dict]:
        """
        Generate quiz questions based on Wikipedia article content
        
        Args:
            title: Article title
            summary: Article summary
            content: Full article content
            sections: List of section headings
            
        Returns:
            List of quiz questions
        """
        # Create prompt template
        quiz_template = """You are an expert quiz generator. Based on the following Wikipedia article, create 8 high-quality multiple-choice questions.

Article Title: {title}

Article Summary: {summary}

Article Sections: {sections}

Article Content (partial):
{content}

REQUIREMENTS:
1. Generate EXACTLY 8 questions
2. Each question must have EXACTLY 4 options (A, B, C, D)
3. Questions should cover different aspects and sections of the article
4. Mix difficulty levels: 3 easy, 3 medium, 2 hard
5. The correct answer MUST be one of the 4 options
6. Provide a brief explanation (1-2 sentences) referencing the article
7. All information must be DIRECTLY from the article - NO hallucinations
8. Assign each question to a relevant section from the article
9. Make questions interesting and test real understanding

{format_instructions}

Generate the quiz now:"""

        prompt = PromptTemplate(
            template=quiz_template,
            input_variables=["title", "summary", "sections", "content"],
            partial_variables={"format_instructions": self.quiz_parser.get_format_instructions()}
        )
        
        # Truncate content if too long (Gemini has token limits)
        content_truncated = content[:4000] if len(content) > 4000 else content
        sections_str = ", ".join(sections[:10]) if sections else "No sections"
        
        # Generate quiz
        chain = prompt | self.llm
        
        try:
            response = chain.invoke({
                "title": title,
                "summary": summary,
                "sections": sections_str,
                "content": content_truncated
            })
            
            # Parse response
            quiz_output = self.quiz_parser.parse(response.content)
            
            # Convert to dict and validate
            questions = []
            for idx, q in enumerate(quiz_output.questions, 1):
                questions.append({
                    "question": q.question,
                    "options": q.options,
                    "answer": q.answer,
                    "difficulty": q.difficulty.lower() if q.difficulty.lower() in ["easy", "medium", "hard"] else "medium",
                    "explanation": q.explanation,
                    "section": q.section,
                    "order": idx
                })
            
            return questions
            
        except Exception as e:
            print(f"Error generating quiz: {str(e)}")
            # Fallback: Generate basic questions if parsing fails
            return self._generate_fallback_quiz(title, summary, sections)
    
    def generate_related_topics(self, title: str, content: str, sections: List[str]) -> List[str]:
        """
        Generate related Wikipedia topics for further reading
        
        Args:
            title: Article title
            content: Article content
            sections: Article sections
            
        Returns:
            List of related topic names
        """
        topics_template = """Based on the following Wikipedia article, suggest 6 related Wikipedia topics for further reading.

Article Title: {title}

Article Sections: {sections}

Content Preview:
{content}

REQUIREMENTS:
1. Suggest EXACTLY 6 related Wikipedia topics
2. Topics should be directly related to the article
3. Use proper Wikipedia article names (e.g., "World War II", "Albert Einstein")
4. Topics should represent concepts, people, or events mentioned or related to the article
5. Do NOT include the current article title

{format_instructions}

Generate related topics now:"""

        prompt = PromptTemplate(
            template=topics_template,
            input_variables=["title", "sections", "content"],
            partial_variables={"format_instructions": self.topics_parser.get_format_instructions()}
        )
        
        content_truncated = content[:2000] if len(content) > 2000 else content
        sections_str = ", ".join(sections[:10]) if sections else "No sections"
        
        chain = prompt | self.llm
        
        try:
            response = chain.invoke({
                "title": title,
                "sections": sections_str,
                "content": content_truncated
            })
            
            topics_output = self.topics_parser.parse(response.content)
            return topics_output.topics
            
        except Exception as e:
            print(f"Error generating related topics: {str(e)}")
            # Fallback topics
            return [
                f"{title} History",
                f"{title} Impact",
                "Related Concepts"
            ]
    
    def _generate_fallback_quiz(self, title: str, summary: str, sections: List[str]) -> List[dict]:
        """Generate basic fallback quiz if main generation fails"""
        return [
            {
                "question": f"What is the main topic of this article?",
                "options": [title, "Alternative Topic 1", "Alternative Topic 2", "Alternative Topic 3"],
                "answer": title,
                "difficulty": "easy",
                "explanation": f"The article is about {title}.",
                "section": sections[0] if sections else None,
                "order": 1
            }
        ]
