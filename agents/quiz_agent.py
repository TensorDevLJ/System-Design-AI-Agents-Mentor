"""Quiz Agent - generates adaptive quizzes."""

import json

from config.constants import AgentType, TaskType
from agents.base import AgentRequest, AgentResponse, BaseAgent
from prompts.quiz_prompts import QUIZ_SYSTEM_PROMPT, QUIZ_USER_PROMPT


class QuizAgent(BaseAgent):
    agent_type = AgentType.QUIZ
    task_type = TaskType.QUIZ
    system_prompt = QUIZ_SYSTEM_PROMPT

    async def process(self, request: AgentRequest) -> AgentResponse:
        topic = request.payload.get("topic", "")
        quiz_type = request.payload.get("quiz_type", "mcq")
        num_questions = request.payload.get("num_questions", 5)
        difficulty = request.payload.get("difficulty", "intermediate")

        prompt = QUIZ_USER_PROMPT.format(
            topic=topic,
            quiz_type=quiz_type,
            num_questions=num_questions,
            difficulty=difficulty,
        )

        try:
            response = self.invoke_llm(prompt, request.preferred_model)
            questions = self._parse_quiz(response)
            return self.success_response(
                data={
                    "topic": topic,
                    "quiz_type": quiz_type,
                    "questions": questions,
                },
                message=f"Quiz with {len(questions)} questions generated!",
            )
        except Exception as e:
            return self.error_response(str(e))

    def _parse_quiz(self, response: str) -> list:
        try:
            start = response.find("[")
            end = response.rfind("]") + 1
            if start >= 0 and end > start:
                return json.loads(response[start:end])
        except (json.JSONDecodeError, ValueError):
            pass
        return []
