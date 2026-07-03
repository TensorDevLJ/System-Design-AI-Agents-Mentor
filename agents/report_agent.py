"""Report Agent - generates professional learning reports."""

from config.constants import AgentType, TaskType
from agents.base import AgentRequest, AgentResponse, BaseAgent
from database.connection import get_db_session
from database.repositories.progress_repository import ProgressRepository
from database.repositories.roadmap_repository import RoadmapRepository
from database.repositories.user_repository import UserRepository


class ReportAgent(BaseAgent):
    agent_type = AgentType.REPORT
    task_type = TaskType.REPORT

    async def process(self, request: AgentRequest) -> AgentResponse:
        user_id = request.user_id

        with get_db_session() as db:
            user_repo = UserRepository(db)
            progress_repo = ProgressRepository(db)
            roadmap_repo = RoadmapRepository(db)

            user = user_repo.get_by_id(user_id)
            if not user:
                return self.error_response("User not found")

            roadmap = roadmap_repo.get_active_roadmap(user.id)
            stats = {"completion_percentage": 0}
            topics = []
            if roadmap:
                stats = progress_repo.get_completion_stats(user.id, roadmap.id)
                topics = roadmap_repo.get_topics(roadmap.id)

            achievements = progress_repo.get_achievements(user.id)
            recent_progress = progress_repo.get_user_progress(user.id, limit=50)

            report_data = {
                "user": {
                    "username": user.username,
                    "level": user.level,
                    "xp": user.xp,
                    "streak": user.daily_streak,
                },
                "roadmap": {
                    "title": roadmap.title if roadmap else "No roadmap",
                    "weeks": roadmap.weeks if roadmap else [],
                },
                "stats": stats,
                "completed_topics": [t.name for t in topics if t.status == "completed"],
                "pending_topics": [t.name for t in topics if t.status == "pending"],
                "achievements": [
                    {"name": a.badge_name, "description": a.description}
                    for a in achievements
                ],
                "recent_activity": [
                    {"type": p.activity_type, "xp": p.xp_earned}
                    for p in recent_progress
                ],
            }

            # Generate AI recommendations
            try:
                prompt = f"""Based on this learning progress data, provide:
1. Top 3 strengths
2. Top 3 weak areas
3. 5 personalized recommendations

Data: {report_data}

Return as JSON with keys: strengths, weak_areas, recommendations"""
                ai_insights = self.invoke_llm(prompt, request.preferred_model)
                report_data["ai_insights"] = ai_insights
            except Exception:
                report_data["ai_insights"] = {}

            return self.success_response(
                data=report_data,
                message="Report generated successfully!",
            )
