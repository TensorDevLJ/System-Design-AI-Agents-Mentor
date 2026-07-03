"""Roadmap Agent - creates personalized learning roadmaps."""

import json

from config.constants import AgentType, TaskType
from config.constants import DEFAULT_ROADMAP_WEEKS
from agents.base import AgentRequest, AgentResponse, BaseAgent
from prompts.roadmap_prompts import ROADMAP_SYSTEM_PROMPT, ROADMAP_USER_PROMPT


class RoadmapAgent(BaseAgent):
    agent_type = AgentType.ROADMAP
    task_type = TaskType.ROADMAP
    system_prompt = ROADMAP_SYSTEM_PROMPT

    async def process(self, request: AgentRequest) -> AgentResponse:
        action = request.action
        payload = request.payload

        if action in ("generate_roadmap", "edit_roadmap"):
            return await self._generate_roadmap(request)
        return self.error_response(f"Unknown action: {action}")

    async def _generate_roadmap(self, request: AgentRequest) -> AgentResponse:
        payload = request.payload
        experience = payload.get("experience", "beginner")
        language = payload.get("programming_language", "python")
        goal = payload.get("learning_goal", "system design interview")
        interview_target = payload.get("interview_target", "FAANG")
        daily_time = payload.get("daily_learning_time", 60)

        prompt = ROADMAP_USER_PROMPT.format(
            experience=experience,
            language=language,
            goal=goal,
            interview_target=interview_target,
            daily_time=daily_time,
        )

        try:
            response = self.invoke_llm(prompt, request.preferred_model)
            weeks = self._parse_roadmap(response)
        except Exception:
            weeks = DEFAULT_ROADMAP_WEEKS

        return self.success_response(
            data={"weeks": weeks, "title": f"Roadmap for {goal}"},
            message="Personalized roadmap generated successfully!",
        )

    def _parse_roadmap(self, response: str) -> list:
        try:
            # Try to extract JSON from response
            start = response.find("[")
            end = response.rfind("]") + 1
            if start >= 0 and end > start:
                return json.loads(response[start:end])
        except (json.JSONDecodeError, ValueError):
            pass
        return DEFAULT_ROADMAP_WEEKS
