"""SQLAlchemy ORM models."""

from datetime import datetime
from typing import Optional

from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
    Text,
    JSON,
)
from sqlalchemy.orm import relationship

from database.connection import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(100), unique=True, index=True, nullable=False)
    email = Column(String(255), unique=True, index=True)
    experience_level = Column(String(50), default="beginner")
    programming_language = Column(String(50), default="python")
    learning_goal = Column(String(255))
    interview_target = Column(String(100))
    daily_learning_time = Column(Integer, default=60)  # minutes
    preferred_model = Column(String(50), default="auto")
    preferred_theme = Column(String(20), default="dark")
    preferred_learning_speed = Column(String(20), default="normal")
    xp = Column(Integer, default=0)
    level = Column(Integer, default=1)
    daily_streak = Column(Integer, default=0)
    weekly_streak = Column(Integer, default=0)
    monthly_streak = Column(Integer, default=0)
    last_active_date = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    roadmaps = relationship("Roadmap", back_populates="user", cascade="all, delete-orphan")
    progress_records = relationship("Progress", back_populates="user", cascade="all, delete-orphan")
    quiz_results = relationship("QuizResult", back_populates="user", cascade="all, delete-orphan")
    interview_sessions = relationship("InterviewSession", back_populates="user", cascade="all, delete-orphan")
    achievements = relationship("Achievement", back_populates="user", cascade="all, delete-orphan")
    bookmarks = relationship("Bookmark", back_populates="user", cascade="all, delete-orphan")
    notes = relationship("Note", back_populates="user", cascade="all, delete-orphan")


class Roadmap(Base):
    __tablename__ = "roadmaps"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    title = Column(String(255), default="My Learning Roadmap")
    weeks = Column(JSON, default=list)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    user = relationship("User", back_populates="roadmaps")
    topics = relationship("Topic", back_populates="roadmap", cascade="all, delete-orphan")


class Topic(Base):
    __tablename__ = "topics"

    id = Column(Integer, primary_key=True, index=True)
    roadmap_id = Column(Integer, ForeignKey("roadmaps.id"), nullable=False)
    name = Column(String(255), nullable=False)
    slug = Column(String(255), index=True)
    week_number = Column(Integer, default=1)
    difficulty = Column(String(50), default="beginner")
    estimated_time = Column(Integer, default=30)  # minutes
    status = Column(String(50), default="pending")
    order_index = Column(Integer, default=0)
    content = Column(JSON, default=dict)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    roadmap = relationship("Roadmap", back_populates="topics")
    progress_records = relationship("Progress", back_populates="topic", cascade="all, delete-orphan")


class Progress(Base):
    __tablename__ = "progress"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    topic_id = Column(Integer, ForeignKey("topics.id"))
    activity_type = Column(String(50))  # lesson, quiz, interview
    xp_earned = Column(Integer, default=0)
    completion_percentage = Column(Float, default=0.0)
    time_spent = Column(Integer, default=0)  # minutes
    completed_at = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="progress_records")
    topic = relationship("Topic", back_populates="progress_records")


class QuizResult(Base):
    __tablename__ = "quiz_results"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    topic_name = Column(String(255))
    quiz_type = Column(String(50))
    questions = Column(JSON, default=list)
    answers = Column(JSON, default=list)
    score = Column(Float, default=0.0)
    total_questions = Column(Integer, default=0)
    feedback = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="quiz_results")


class InterviewSession(Base):
    __tablename__ = "interview_sessions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    topic_name = Column(String(255))
    difficulty = Column(String(50), default="intermediate")
    questions = Column(JSON, default=list)
    answers = Column(JSON, default=list)
    scores = Column(JSON, default=list)
    overall_score = Column(Float, default=0.0)
    feedback = Column(Text)
    status = Column(String(50), default="in_progress")
    created_at = Column(DateTime, default=datetime.utcnow)
    completed_at = Column(DateTime)

    user = relationship("User", back_populates="interview_sessions")


class Achievement(Base):
    __tablename__ = "achievements"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    badge_name = Column(String(100), nullable=False)
    badge_type = Column(String(50))  # streak, milestone, quiz, interview
    description = Column(Text)
    icon = Column(String(50))
    earned_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="achievements")


class Bookmark(Base):
    __tablename__ = "bookmarks"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    topic_slug = Column(String(255), nullable=False)
    topic_name = Column(String(255))
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="bookmarks")


class Note(Base):
    __tablename__ = "notes"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    topic_slug = Column(String(255))
    title = Column(String(255))
    content = Column(Text)
    note_type = Column(String(50), default="general")  # flashcard, cheat_sheet, revision
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    user = relationship("User", back_populates="notes")


class ActivityLog(Base):
    __tablename__ = "activity_logs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    action = Column(String(100))
    details = Column(JSON, default=dict)
    created_at = Column(DateTime, default=datetime.utcnow)
