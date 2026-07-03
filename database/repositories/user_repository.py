"""User repository."""

from datetime import datetime
from typing import Optional

from sqlalchemy.orm import Session

from config.constants import LEVEL_THRESHOLDS, XP_DAILY_STREAK
from database.models import User, ActivityLog


class UserRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, user_id: int) -> Optional[User]:
        return self.db.query(User).filter(User.id == user_id).first()

    def get_by_username(self, username: str) -> Optional[User]:
        return self.db.query(User).filter(User.username == username).first()

    def create(self, username: str, email: Optional[str] = None, **kwargs) -> User:
        user = User(username=username, email=email, **kwargs)
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user

    def get_or_create(self, username: str, **kwargs) -> User:
        user = self.get_by_username(username)
        if not user:
            user = self.create(username, **kwargs)
        return user

    def update(self, user: User, **kwargs) -> User:
        for key, value in kwargs.items():
            if hasattr(user, key):
                setattr(user, key, value)
        user.updated_at = datetime.utcnow()
        self.db.commit()
        self.db.refresh(user)
        return user

    def add_xp(self, user: User, amount: int) -> User:
        user.xp += amount
        user.level = self._calculate_level(user.xp)
        self.db.commit()
        self.db.refresh(user)
        return user

    def update_streak(self, user: User) -> User:
        today = datetime.utcnow().date()
        if user.last_active_date:
            last_date = user.last_active_date.date()
            if last_date == today:
                return user
            days_diff = (today - last_date).days
            if days_diff == 1:
                user.daily_streak += 1
                self.add_xp(user, XP_DAILY_STREAK)
            elif days_diff > 1:
                user.daily_streak = 1
        else:
            user.daily_streak = 1

        user.last_active_date = datetime.utcnow()
        self.db.commit()
        self.db.refresh(user)
        return user

    def log_activity(self, user_id: int, action: str, details: dict = None) -> ActivityLog:
        log = ActivityLog(user_id=user_id, action=action, details=details or {})
        self.db.add(log)
        self.db.commit()
        return log

    @staticmethod
    def _calculate_level(xp: int) -> int:
        level = 1
        for i, threshold in enumerate(LEVEL_THRESHOLDS):
            if xp >= threshold:
                level = i + 1
        return min(level, len(LEVEL_THRESHOLDS))
