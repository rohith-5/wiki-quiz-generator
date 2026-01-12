"""FastAPI main application"""
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List

from .config import settings
from .database import engine, get_db, Base
from .schemas import QuizGenerateRequest, QuizResponse, QuizListItem, ErrorResponse
from .services.quiz_service import QuizService

# Create database tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI(
    title="Wiki Quiz Generator API",
    description="AI-powered quiz generation from Wikipedia articles",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize quiz service
quiz_service = QuizService()


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Wiki Quiz Generator API",
        "version": "1.0.0",
        "endpoints": {
            "generate_quiz": "POST /api/generate-quiz",
            "get_quiz": "GET /api/quizzes/{quiz_id}",
            "get_all_quizzes": "GET /api/quizzes"
        }
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}


@app.post(
    "/api/generate-quiz",
    response_model=QuizResponse,
    status_code=status.HTTP_201_CREATED,
    responses={
        400: {"model": ErrorResponse},
        500: {"model": ErrorResponse}
    }
)
async def generate_quiz(
    request: QuizGenerateRequest,
    db: Session = Depends(get_db)
):
    """
    Generate a quiz from a Wikipedia article URL
    
    - **url**: Valid Wikipedia article URL
    
    Returns quiz with questions, entities, sections, and related topics
    """
    try:
        quiz = quiz_service.generate_quiz(str(request.url), db)
        return quiz
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to generate quiz: {str(e)}"
        )


@app.get(
    "/api/quizzes/{quiz_id}",
    response_model=QuizResponse,
    responses={
        404: {"model": ErrorResponse}
    }
)
async def get_quiz(
    quiz_id: int,
    db: Session = Depends(get_db)
):
    """
    Get a specific quiz by ID
    
    - **quiz_id**: Quiz ID
    
    Returns complete quiz data
    """
    quiz = quiz_service.get_quiz_by_id(quiz_id, db)
    if not quiz:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Quiz with ID {quiz_id} not found"
        )
    return quiz


@app.get(
    "/api/quizzes",
    response_model=List[QuizListItem]
)
async def get_all_quizzes(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """
    Get all quizzes (for history view)
    
    - **skip**: Number of records to skip (pagination)
    - **limit**: Maximum number of records to return
    
    Returns list of quiz summaries
    """
    quizzes = quiz_service.get_all_quizzes(db, skip, limit)
    return quizzes


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host=settings.BACKEND_HOST,
        port=settings.BACKEND_PORT,
        reload=settings.ENVIRONMENT == "development"
    )
