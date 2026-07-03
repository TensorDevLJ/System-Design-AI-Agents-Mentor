"""Evaluation Agent - evaluates quiz answers and interview responses."""

import json

from config.constants import AgentType, TaskType
from agents.base import AgentRequest, AgentResponse, BaseAgent
from prompts.evaluation_prompts import EVALUATION_SYSTEM_PROMPT, EVALUATE_QUIZ_PROMPT, EVALUATE_INTERVIEW_PROMPT


class EvaluationAgent(BaseAgent):
    agent_type = AgentType.EVALUATION
    task_type = TaskType.EVALUATION
    system_prompt = EVALUATION_SYSTEM_PROMPT

    async def process(self, request: AgentRequest) -> AgentResponse:
        action = request.action
        if action == "evaluate_quiz":
            return await self._evaluate_quiz(request)
        elif action == "evaluate_interview":
            return await self._evaluate_interview(request)
        return self.error_response(f"Unknown action: {action}")

    async def _evaluate_quiz(self, request: AgentRequest) -> AgentResponse:
        payload = request.payload
        prompt = EVALUATE_QUIZ_PROMPT.format(
            topic=payload.get("topic", ""),
            questions=json.dumps(payload.get("questions", [])),
            answers=json.dumps(payload.get("answers", [])),
        )

        try:
            response = self.invoke_llm(prompt, request.preferred_model)
            result = self._parse_evaluation(response)
            return self.success_response(data=result, message="Quiz evaluated!")
        except Exception as e:
            return self.error_response(str(e))

    async def _evaluate_interview(self, request: AgentRequest) -> AgentResponse:
        payload = request.payload
        prompt = EVALUATE_INTERVIEW_PROMPT.format(
            topic=payload.get("topic", ""),
            question=payload.get("question", ""),
            answer=payload.get("answer", ""),
            difficulty=payload.get("difficulty", "intermediate"),
        )

        try:
            response = self.invoke_llm(prompt, request.preferred_model)
            result = self._parse_evaluation(response)
            return self.success_response(data=result, message="Answer evaluated!")
        except Exception as e:
            return self.error_response(str(e))

    def _parse_evaluation(self, response: str) -> dict:
        try:
            start = response.find("{")
            end = response.rfind("}") + 1
            if start >= 0 and end > start:
                return json.loads(response[start:end])
        except (json.JSONDecodeError, ValueError):
            pass
        return {"score": 0, "feedback": response, "strengths": [], "improvements": []}
