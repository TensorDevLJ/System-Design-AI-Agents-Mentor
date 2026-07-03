"""Revision Agent - creates flashcards, cheat sheets, and revision notes."""

import json

from config.constants import AgentType, TaskType
from agents.base import AgentRequest, AgentResponse, BaseAgent
from prompts.revision_prompts import REVISION_SYSTEM_PROMPT, FLASHCARD_PROMPT, CHEAT_SHEET_PROMPT, REVISION_NOTES_PROMPT


class RevisionAgent(BaseAgent):
    agent_type = AgentType.REVISION
    task_type = TaskType.REVISION
    system_prompt = REVISION_SYSTEM_PROMPT

    async def process(self, request: AgentRequest) -> AgentResponse:
        action = request.action
        topic = request.payload.get("topic", "")

        if action in ("flashcards", "create_revision"):
            return await self._generate_flashcards(request, topic)
        elif action == "cheat_sheet":
            return await self._generate_cheat_sheet(request, topic)
        elif action == "revision":
            return await self._generate_revision_notes(request, topic)
        return self.error_response(f"Unknown action: {action}")

    async def _generate_flashcards(self, request, topic):
        prompt = FLASHCARD_PROMPT.format(topic=topic)
        try:
            response = self.invoke_llm(prompt, request.preferred_model)
            cards = self._parse_json(response, [])
            return self.success_response(
                data={"topic": topic, "flashcards": cards, "type": "flashcards"},
                message=f"Flashcards for {topic} generated!",
            )
        except Exception as e:
            return self.error_response(str(e))

    async def _generate_cheat_sheet(self, request, topic):
        prompt = CHEAT_SHEET_PROMPT.format(topic=topic)
        try:
            response = self.invoke_llm(prompt, request.preferred_model)
            return self.success_response(
                data={"topic": topic, "cheat_sheet": response, "type": "cheat_sheet"},
                message=f"Cheat sheet for {topic} generated!",
            )
        except Exception as e:
            return self.error_response(str(e))

    async def _generate_revision_notes(self, request, topic):
        prompt = REVISION_NOTES_PROMPT.format(topic=topic)
        try:
            response = self.invoke_llm(prompt, request.preferred_model)
            return self.success_response(
                data={"topic": topic, "notes": response, "type": "revision_notes"},
                message=f"Revision notes for {topic} generated!",
            )
        except Exception as e:
            return self.error_response(str(e))

    def _parse_json(self, response: str, default):
        try:
            start = response.find("[")
            end = response.rfind("]") + 1
            if start >= 0 and end > start:
                return json.loads(response[start:end])
            start = response.find("{")
            end = response.rfind("}") + 1
            if start >= 0 and end > start:
                return json.loads(response[start:end])
        except (json.JSONDecodeError, ValueError):
            pass
        return default
