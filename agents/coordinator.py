"""Coordinator Agent - routes requests to specialized agents."""

from typing import Dict, Optional

from config.constants import AgentType, TaskType
from agents.base import AgentRequest, AgentResponse, BaseAgent


class CoordinatorAgent(BaseAgent):
    """
    Receives every request and decides which specialized agent should handle it.
    Acts as the central orchestrator of the multi-agent system.
    """

    agent_type = AgentType.COORDINATOR
    task_type = TaskType.COORDINATOR

    def __init__(self):
        super().__init__()
        self._agents: Dict[str, BaseAgent] = {}

    def register_agent(self, agent: BaseAgent) -> None:
        self._agents[agent.agent_type.value] = agent

    def _resolve_agent(self, action: str) -> Optional[BaseAgent]:
        action_map = {
            "generate_roadmap": AgentType.ROADMAP,
            "edit_roadmap": AgentType.ROADMAP,
            "explain_topic": AgentType.TUTOR,
            "tutor": AgentType.TUTOR,
            "ask_tutor": AgentType.TUTOR,
            "create_diagram": AgentType.VISUALIZATION,
            "visualize": AgentType.VISUALIZATION,
            "generate_quiz": AgentType.QUIZ,
            "quiz": AgentType.QUIZ,
            "start_interview": AgentType.INTERVIEW,
            "interview": AgentType.INTERVIEW,
            "next_interview_question": AgentType.INTERVIEW,
            "track_progress": AgentType.PROGRESS,
            "progress": AgentType.PROGRESS,
            "motivate": AgentType.MOTIVATION,
            "motivation": AgentType.MOTIVATION,
            "find_resources": AgentType.RESOURCE,
            "resources": AgentType.RESOURCE,
            "generate_report": AgentType.REPORT,
            "report": AgentType.REPORT,
            "send_email": AgentType.EMAIL,
            "email": AgentType.EMAIL,
            "search": AgentType.SEARCH,
            "evaluate": AgentType.EVALUATION,
            "evaluate_quiz": AgentType.EVALUATION,
            "evaluate_interview": AgentType.EVALUATION,
            "plan_schedule": AgentType.PLANNER,
            "planner": AgentType.PLANNER,
            "create_revision": AgentType.REVISION,
            "revision": AgentType.REVISION,
            "flashcards": AgentType.REVISION,
            "cheat_sheet": AgentType.REVISION,
        }
        agent_type = action_map.get(action)
        if agent_type:
            return self._agents.get(agent_type.value)
        return None

    async def process(self, request: AgentRequest) -> AgentResponse:
        agent = self._resolve_agent(request.action)
        if not agent:
            return self.error_response(f"No agent found for action: {request.action}")
        return await agent.process(request)

    async def route(self, action: str, user_id: int, payload: dict = None, preferred_model: str = None) -> AgentResponse:
        request = AgentRequest(
            user_id=user_id,
            action=action,
            payload=payload or {},
            preferred_model=preferred_model,
        )
        return await self.process(request)
