"""Motivation Agent - provides encouraging messages and celebrations."""

import random

from config.constants import AgentType, TaskType, MOTIVATION_MESSAGES
from agents.base import AgentRequest, AgentResponse, BaseAgent


class MotivationAgent(BaseAgent):
    agent_type = AgentType.MOTIVATION
    task_type = TaskType.MOTIVATION

    async def process(self, request: AgentRequest) -> AgentResponse:
        context = request.payload.get("context", "lesson_complete")
        streak = request.payload.get("streak", 0)
        level = request.payload.get("level", 1)

        message = random.choice(MOTIVATION_MESSAGES)

        # Add context-specific messages
        extras = []
        if streak >= 7:
            extras.append(f"🔥 {streak}-day streak! You're on fire!")
        if streak >= 30:
            extras.append("🏅 Monthly streak champion!")
        if level >= 5:
            extras.append(f"⭐ Level {level} achiever!")

        celebration = {
            "message": message,
            "extras": extras,
            "show_confetti": True,
            "xp_bonus": 10 if streak >= 7 else 0,
            "badge": self._get_badge(context, streak),
        }

        return self.success_response(data=celebration, message=message)

    def _get_badge(self, context: str, streak: int) -> dict:
        badges = {
            "lesson_complete": {"icon": "📚", "name": "Lesson Master"},
            "quiz_pass": {"icon": "🎯", "name": "Quiz Champion"},
            "interview_complete": {"icon": "💼", "name": "Interview Pro"},
            "streak_milestone": {"icon": "🔥", "name": f"{streak}-Day Streak"},
        }
        return badges.get(context, {"icon": "🌟", "name": "Achiever"})
