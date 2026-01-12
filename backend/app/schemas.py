"""Pydantic schemas for request/response validation"""
from pydantic import BaseModel, HttpUrl, Field
from typing import List, Dict, Optional
from datetime import datetime


class KeyEntities(BaseModel):
    """Key entities extracted from article"""
    people: List[str] = []
    organizations: List[str] = []
    locations: List[str] = []


class QuestionBase(BaseModel):
    """Base schema for quiz question"""
    question: str
    options: List[str] = Field(..., min_length=4, max_length=4)
    answer: str
    difficulty: str = Field(..., pattern="^(easy|medium|hard)$")
    explanation: Optional[str] = None
    section: Optional[str] = None


class QuestionResponse(QuestionBase):
    """Question response schema"""
    id: int
    order: int
    
    class Config:
        from_attributes = True


class QuizGenerateRequest(BaseModel):
    """Request schema for quiz generation"""
    url: HttpUrl


class QuizResponse(BaseModel):
    """Response schema for quiz"""
    id: int
    url: str
    title: str
    summary: Optional[str] = None
    key_entities: Optional[KeyEntities] = None
    sections: Optional[List[str]] = None
    quiz: List[QuestionResponse]
    related_topics: Optional[List[str]] = None
    created_at: datetime
    
    class Config:
        from_attributes = True


class QuizListItem(BaseModel):
    """Schema for quiz list item (history)"""
    id: int
    url: str
    title: str
    created_at: datetime
    question_count: int
    
    class Config:
        from_attributes = True


class ErrorResponse(BaseModel):
    """Error response schema"""
    detail: str
