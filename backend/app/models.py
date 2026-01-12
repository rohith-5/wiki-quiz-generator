"""Database models"""
from sqlalchemy import Column, Integer, String, Text, JSON, DateTime, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .database import Base


class Quiz(Base):
    """Quiz model representing a Wikipedia article quiz"""
    __tablename__ = "quizzes"
    
    id = Column(Integer, primary_key=True, index=True)
    url = Column(String(500), unique=True, nullable=False, index=True)
    title = Column(String(500), nullable=False)
    summary = Column(Text, nullable=True)
    key_entities = Column(JSON, nullable=True)  # {people: [], organizations: [], locations: []}
    sections = Column(JSON, nullable=True)  # List of section names
    related_topics = Column(JSON, nullable=True)  # List of related Wikipedia topics
    raw_html = Column(Text, nullable=True)  # Bonus: Store raw HTML for reference
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationship
    questions = relationship("Question", back_populates="quiz", cascade="all, delete-orphan")


class Question(Base):
    """Question model representing a quiz question"""
    __tablename__ = "questions"
    
    id = Column(Integer, primary_key=True, index=True)
    quiz_id = Column(Integer, ForeignKey("quizzes.id"), nullable=False)
    question_text = Column(Text, nullable=False)
    options = Column(JSON, nullable=False)  # List of 4 options
    correct_answer = Column(String(500), nullable=False)
    explanation = Column(Text, nullable=True)
    difficulty = Column(String(20), nullable=False)  # easy, medium, hard
    section = Column(String(200), nullable=True)  # Bonus: Section-wise grouping
    order = Column(Integer, nullable=False)  # Question order in quiz
    
    # Relationship
    quiz = relationship("Quiz", back_populates="questions")
