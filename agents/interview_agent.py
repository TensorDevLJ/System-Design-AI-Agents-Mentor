"""Interview Agent - conducts mock system design interviews."""

import json

from config.constants import AgentType, TaskType
from agents.base import AgentRequest, AgentResponse, BaseAgent
from prompts.interview_prompts import INTERVIEW_SYSTEM_PROMPT, INTERVIEW_QUESTION_PROMPT


class InterviewAgent(BaseAgent):
    agent_type = AgentType.INTERVIEW
    task_type = TaskType.INTERVIEW
    system_prompt = INTERVIEW_SYSTEM_PROMPT

    async def process(self, request: AgentRequest) -> AgentResponse:
        action = request.action
        if action in ("start_interview", "interview"):
            return await self._start_interview(request)
        elif action == "next_interview_question":
            return await self._next_question(request)
        return self.error_response(f"Unknown action: {action}")

    async def _start_interview(self, request: AgentRequest) -> AgentResponse:
        topic = request.payload.get("topic", "Load Balancer")
        difficulty = request.payload.get("difficulty", "intermediate")

        prompt = INTERVIEW_QUESTION_PROMPT.format(
            topic=topic,
            difficulty=difficulty,
            question_number=1,
            previous_qa="",
        )

        try:
            response = self.invoke_llm(prompt, request.preferred_model)
            question_data = self._parse_question(response)
            return self.success_response(
                data={
                    "topic": topic,
                    "difficulty": difficulty,
                    "question_number": 1,
                    "question": question_data,
                },
                message="Interview started! Here's your first question.",
            )
        except Exception as e:
            return self.error_response(str(e))

    async def _next_question(self, request: AgentRequest) -> AgentResponse:
        payload = request.payload
        topic = payload.get("topic", "")
        difficulty = payload.get("difficulty", "intermediate")
        question_number = payload.get("question_number", 2)
        previous_qa = payload.get("previous_qa", "")

        prompt = INTERVIEW_QUESTION_PROMPT.format(
            topic=topic,
            difficulty=difficulty,
            question_number=question_number,
            previous_qa=previous_qa,
        )

        try:
            response = self.invoke_llm(prompt, request.preferred_model)
            question_data = self._parse_question(response)
            return self.success_response(
                data={
                    "topic": topic,
                    "question_number": question_number,
                    "question": question_data,
                },
                message=f"Question {question_number} ready!",
            )
        except Exception as e:
            return self.error_response(str(e))

    def _parse_question(self, response: str) -> dict:
        try:
            start = response.find("{")
            end = response.rfind("}") + 1
            if start >= 0 and end > start:
                return json.loads(response[start:end])
        except (json.JSONDecodeError, ValueError):
            pass
        return {"question": response, "hints": [], "expected_topics": []}
