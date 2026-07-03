"""Progress Agent - tracks learning progress."""

from config.constants import AgentType, TaskType, XP_LESSON_COMPLETE
from agents.base import AgentRequest, AgentResponse, BaseAgent
from database.connection import get_db_session
from database.repositories.progress_repository import ProgressRepository
from database.repositories.roadmap_repository import RoadmapRepository
from database.repositories.user_repository import UserRepository


class ProgressAgent(BaseAgent):
    agent_type = AgentType.PROGRESS
    task_type = TaskType.TUTOR

    async def process(self, request: AgentRequest) -> AgentResponse:
        user_id = request.user_id
        action = request.action

        with get_db_session() as db:
            user_repo = UserRepository(db)
            progress_repo = ProgressRepository(db)
            roadmap_repo = RoadmapRepository(db)

            user = user_repo.get_by_id(user_id)
            if not user:
                return self.error_response("User not found")

            if action == "track_progress":
                return await self._track_completion(request, user_repo, progress_repo, roadmap_repo, user)
            elif action == "progress":
                return await self._get_progress(progress_repo, roadmap_repo, user)

        return self.error_response(f"Unknown action: {action}")

    async def _track_completion(self, request, user_repo, progress_repo, roadmap_repo, user):
        payload = request.payload
        topic_id = payload.get("topic_id")
        activity_type = payload.get("activity_type", "lesson")
        xp = payload.get("xp", XP_LESSON_COMPLETE)

        progress_repo.record_progress(
            user_id=user.id,
            topic_id=topic_id,
            activity_type=activity_type,
            xp_earned=xp,
            completion_percentage=100.0,
        )
        user_repo.add_xp(user, xp)
        user_repo.update_streak(user)

        if topic_id:
            roadmap_repo.update_topic_status(topic_id, "completed")

        return self.success_response(
            data={"xp_earned": xp, "new_total_xp": user.xp, "level": user.level},
            message=f"Progress recorded! +{xp} XP",
        )

    async def _get_progress(self, progress_repo, roadmap_repo, user):
        roadmap = roadmap_repo.get_active_roadmap(user.id)
        stats = {"completion_percentage": 0, "total_topics": 0, "completed": 0}
        if roadmap:
            stats = progress_repo.get_completion_stats(user.id, roadmap.id)

        recent = progress_repo.get_user_progress(user.id, limit=10)
        weekly = progress_repo.get_weekly_progress(user.id)
        achievements = progress_repo.get_achievements(user.id)

        return self.success_response(
            data={
                "user": {
                    "xp": user.xp,
                    "level": user.level,
                    "daily_streak": user.daily_streak,
                },
                "stats": stats,
                "recent_activity": [
                    {"type": p.activity_type, "xp": p.xp_earned, "date": str(p.created_at)}
                    for p in recent
                ],
                "weekly_progress": weekly,
                "achievements": [
                    {"name": a.badge_name, "icon": a.icon, "description": a.description}
                    for a in achievements
                ],
            },
            message="Progress retrieved!",
        )
