"""Planner Agent - plans daily learning schedules."""

from config.constants import AgentType, TaskType
from agents.base import AgentRequest, AgentResponse, BaseAgent
from database.connection import get_db_session
from database.repositories.roadmap_repository import RoadmapRepository
from database.repositories.user_repository import UserRepository


class PlannerAgent(BaseAgent):
    agent_type = AgentType.PLANNER
    task_type = TaskType.PLANNER

    async def process(self, request: AgentRequest) -> AgentResponse:
        user_id = request.user_id

        with get_db_session() as db:
            user_repo = UserRepository(db)
            roadmap_repo = RoadmapRepository(db)

            user = user_repo.get_by_id(user_id)
            if not user:
                return self.error_response("User not found")

            roadmap = roadmap_repo.get_active_roadmap(user.id)
            pending_topics = []
            if roadmap:
                topics = roadmap_repo.get_topics(roadmap.id)
                pending_topics = [t for t in topics if t.status == "pending"]

            daily_time = user.daily_learning_time or 60

            schedule = []
            time_remaining = daily_time
            for topic in pending_topics[:5]:
                if time_remaining <= 0:
                    break
                allocated = min(topic.estimated_time or 30, time_remaining)
                schedule.append({
                    "topic": topic.name,
                    "slug": topic.slug,
                    "estimated_time": allocated,
                    "difficulty": topic.difficulty,
                })
                time_remaining -= allocated

            return self.success_response(
                data={
                    "daily_goal_minutes": daily_time,
                    "schedule": schedule,
                    "topics_count": len(schedule),
                },
                message="Today's learning schedule planned!",
            )
