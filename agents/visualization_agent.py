"""Visualization Agent - creates diagrams and visual explanations."""

from config.constants import AgentType, TaskType
from agents.base import AgentRequest, AgentResponse, BaseAgent
from prompts.visualization_prompts import VISUALIZATION_SYSTEM_PROMPT, VISUALIZATION_USER_PROMPT


class VisualizationAgent(BaseAgent):
    agent_type = AgentType.VISUALIZATION
    task_type = TaskType.VISUALIZATION
    system_prompt = VISUALIZATION_SYSTEM_PROMPT

    async def process(self, request: AgentRequest) -> AgentResponse:
        topic = request.payload.get("topic", "")
        diagram_type = request.payload.get("diagram_type", "architecture")

        prompt = VISUALIZATION_USER_PROMPT.format(
            topic=topic,
            diagram_type=diagram_type,
        )

        try:
            diagram = self.invoke_llm(prompt, request.preferred_model)
            return self.success_response(
                data={
                    "topic": topic,
                    "diagram_type": diagram_type,
                    "mermaid_code": diagram,
                },
                message=f"Diagram for {topic} created!",
            )
        except Exception as e:
            return self.error_response(str(e))
