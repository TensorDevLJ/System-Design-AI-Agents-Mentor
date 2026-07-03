"""Learning service - orchestrates learning operations."""

from typing import Optional

from database.connection import get_db_session
from database.repositories.roadmap_repository import RoadmapRepository
from database.repositories.user_repository import UserRepository
from database.repositories.progress_repository import ProgressRepository
from agents import coordinator
from services.content_service import get_full_topic_content


class LearningService:
    async def generate_roadmap(self, user_id: int, preferences: dict) -> dict:
        response = await coordinator.route(
            action="generate_roadmap",
            user_id=user_id,
            payload=preferences,
        )
        if response.success:
            with get_db_session() as db:
                repo = RoadmapRepository(db)
                roadmap = repo.create_roadmap(
                    user_id=user_id,
                    weeks=response.data.get("weeks", []),
                    title=response.data.get("title", "My Learning Roadmap"),
                )
                return {"roadmap_id": roadmap.id, "weeks": roadmap.weeks}
        return {"error": response.error}

    async def get_dashboard_data(self, user_id: int) -> dict:
        with get_db_session() as db:
            user_repo = UserRepository(db)
            roadmap_repo = RoadmapRepository(db)
            progress_repo = ProgressRepository(db)

            user = user_repo.get_by_id(user_id)
            if not user:
                return {"error": "User not found"}

            roadmap = roadmap_repo.get_active_roadmap(user_id)
            stats = {"completion_percentage": 0, "total_topics": 0, "completed": 0, "pending": 0}
            today_topic = None
            topics = []

            if roadmap:
                stats = progress_repo.get_completion_stats(user_id, roadmap.id)
                topics = roadmap_repo.get_topics(roadmap.id)
                pending = [t for t in topics if t.status == "pending"]
                today_topic = pending[0] if pending else None

            weekly = progress_repo.get_weekly_progress(user_id)
            monthly = progress_repo.get_monthly_progress(user_id)
            achievements = progress_repo.get_achievements(user_id)
            recent = progress_repo.get_user_progress(user_id, limit=5)

            return {
                "user": {
                    "username": user.username,
                    "xp": user.xp,
                    "level": user.level,
                    "daily_streak": user.daily_streak,
                    "experience_level": user.experience_level,
                },
                "roadmap": {
                    "title": roadmap.title if roadmap else None,
                    "weeks": roadmap.weeks if roadmap else [],
                } if roadmap else None,
                "today_topic": {
                    "name": today_topic.name,
                    "slug": today_topic.slug,
                    "difficulty": today_topic.difficulty,
                    "estimated_time": today_topic.estimated_time,
                } if today_topic else None,
                "stats": stats,
                "weekly_progress": weekly,
                "monthly_progress": monthly,
                "achievements": [
                    {"name": a.badge_name, "icon": a.icon, "description": a.description}
                    for a in achievements
                ],
                "recent_activity": [
                    {"type": p.activity_type, "xp": p.xp_earned, "date": str(p.created_at)}
                    for p in recent
                ],
                "topics": [
                    {"name": t.name, "slug": t.slug, "status": t.status, "week": t.week_number}
                    for t in topics
                ],
            }

    def get_topic_content(self, slug: str) -> dict:
        return get_full_topic_content(slug)

    async def get_topic_content_async(self, slug: str) -> dict:
        """Get topic content, generating via AI if needed."""
        return get_full_topic_content(slug)

    async def explain_topic(self, user_id: int, topic: str, difficulty: str = "beginner") -> dict:
        response = await coordinator.route(
            action="explain_topic",
            user_id=user_id,
            payload={"topic": topic, "difficulty": difficulty},
        )
        return response.data if response.success else {"error": response.error}

    async def complete_topic(self, user_id: int, topic_id: int) -> dict:
        response = await coordinator.route(
            action="track_progress",
            user_id=user_id,
            payload={"topic_id": topic_id, "activity_type": "lesson"},
        )
        if response.success:
            motivation = await coordinator.route(
                action="motivate",
                user_id=user_id,
                payload={"context": "lesson_complete"},
            )
            return {**response.data, "celebration": motivation.data}
        return {"error": response.error}
