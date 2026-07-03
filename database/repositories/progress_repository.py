"""Progress repository."""

from datetime import datetime, timedelta
from typing import List, Optional

from sqlalchemy import func
from sqlalchemy.orm import Session

from database.models import Progress, Topic, Achievement


class ProgressRepository:
    def __init__(self, db: Session):
        self.db = db

    def record_progress(
        self,
        user_id: int,
        topic_id: Optional[int] = None,
        activity_type: str = "lesson",
        xp_earned: int = 0,
        completion_percentage: float = 0.0,
        time_spent: int = 0,
    ) -> Progress:
        progress = Progress(
            user_id=user_id,
            topic_id=topic_id,
            activity_type=activity_type,
            xp_earned=xp_earned,
            completion_percentage=completion_percentage,
            time_spent=time_spent,
            completed_at=datetime.utcnow() if completion_percentage >= 100 else None,
        )
        self.db.add(progress)
        self.db.commit()
        self.db.refresh(progress)
        return progress

    def get_user_progress(self, user_id: int, limit: int = 20) -> List[Progress]:
        return (
            self.db.query(Progress)
            .filter(Progress.user_id == user_id)
            .order_by(Progress.created_at.desc())
            .limit(limit)
            .all()
        )

    def get_completion_stats(self, user_id: int, roadmap_id: int) -> dict:
        topics = self.db.query(Topic).filter(Topic.roadmap_id == roadmap_id).all()
        total = len(topics)
        completed = sum(1 for t in topics if t.status == "completed")
        in_progress = sum(1 for t in topics if t.status == "in_progress")
        return {
            "total_topics": total,
            "completed": completed,
            "in_progress": in_progress,
            "pending": total - completed - in_progress,
            "completion_percentage": (completed / total * 100) if total > 0 else 0,
        }

    def get_weekly_progress(self, user_id: int) -> List[dict]:
        week_ago = datetime.utcnow() - timedelta(days=7)
        results = (
            self.db.query(
                func.date(Progress.created_at).label("date"),
                func.sum(Progress.xp_earned).label("xp"),
                func.count(Progress.id).label("activities"),
            )
            .filter(Progress.user_id == user_id, Progress.created_at >= week_ago)
            .group_by(func.date(Progress.created_at))
            .all()
        )
        return [{"date": str(r.date), "xp": r.xp or 0, "activities": r.activities} for r in results]

    def get_monthly_progress(self, user_id: int) -> List[dict]:
        month_ago = datetime.utcnow() - timedelta(days=30)
        results = (
            self.db.query(
                func.date(Progress.created_at).label("date"),
                func.sum(Progress.xp_earned).label("xp"),
            )
            .filter(Progress.user_id == user_id, Progress.created_at >= month_ago)
            .group_by(func.date(Progress.created_at))
            .all()
        )
        return [{"date": str(r.date), "xp": r.xp or 0} for r in results]

    def award_achievement(
        self, user_id: int, badge_name: str, badge_type: str, description: str, icon: str = "🏆"
    ) -> Achievement:
        existing = (
            self.db.query(Achievement)
            .filter(Achievement.user_id == user_id, Achievement.badge_name == badge_name)
            .first()
        )
        if existing:
            return existing

        achievement = Achievement(
            user_id=user_id,
            badge_name=badge_name,
            badge_type=badge_type,
            description=description,
            icon=icon,
        )
        self.db.add(achievement)
        self.db.commit()
        self.db.refresh(achievement)
        return achievement

    def get_achievements(self, user_id: int) -> List[Achievement]:
        return (
            self.db.query(Achievement)
            .filter(Achievement.user_id == user_id)
            .order_by(Achievement.earned_at.desc())
            .all()
        )
