"""Tutor Agent - explains topics like a mentor and answers any question."""

from config.constants import AgentType, TaskType
from agents.base import AgentRequest, AgentResponse, BaseAgent
from prompts.tutor_prompts import TUTOR_SYSTEM_PROMPT, TUTOR_USER_PROMPT


class TutorAgent(BaseAgent):
    agent_type = AgentType.TUTOR
    task_type = TaskType.TUTOR
    system_prompt = TUTOR_SYSTEM_PROMPT

    async def process(self, request: AgentRequest) -> AgentResponse:
        topic = request.payload.get("topic", "")
        question = request.payload.get("question", "")
        difficulty = request.payload.get("difficulty", "beginner")

        if question:
            return await self._answer_question(request, topic, question, difficulty)
        if not topic:
            return self.error_response("Topic name is required")
        return await self._explain_topic(request, topic, difficulty)

    async def _explain_topic(self, request, topic, difficulty):
        focus = request.payload.get("focus", "comprehensive")
        prompt = TUTOR_USER_PROMPT.format(topic=topic, difficulty=difficulty, focus=focus)
        try:
            explanation = self.invoke_llm(prompt, request.preferred_model)
            return self.success_response(
                data={"topic": topic, "explanation": explanation, "difficulty": difficulty},
                message=f"Explanation for {topic} generated!",
            )
        except Exception as e:
            return self.error_response(str(e))

    async def _answer_question(self, request, topic, question, difficulty):
        prompt = f"""You are a patient System Design mentor. A student is learning about "{topic}" and asks:

"{question}"

Answer in detail like a mentor would. Always include:
1. Direct answer to the question
2. Why it matters in system design
3. Real-world example (Netflix, Amazon, Google, etc.)
4. How it relates to interviews
5. A simple analogy if helpful

Difficulty level: {difficulty}
Be thorough but clear. Use markdown formatting."""

        try:
            answer = self.invoke_llm(prompt, request.preferred_model)
            return self.success_response(
                data={"topic": topic, "question": question, "answer": answer},
                message="Answer generated!",
            )
        except Exception as e:
            return self.error_response(str(e))
