"""Base agent class for all specialized agents."""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any, Dict, Optional

from config.constants import AgentType, TaskType
from models.model_manager import model_manager


@dataclass
class AgentRequest:
    """Standard request format for all agents."""
    user_id: int
    action: str
    payload: Dict[str, Any] = field(default_factory=dict)
    preferred_model: Optional[str] = None


@dataclass
class AgentResponse:
    """Standard response format from all agents."""
    success: bool
    agent_type: str
    data: Dict[str, Any] = field(default_factory=dict)
    message: str = ""
    error: Optional[str] = None


class BaseAgent(ABC):
    """Abstract base class for all AI agents."""

    agent_type: AgentType
    task_type: TaskType
    system_prompt: str = "You are a helpful AI assistant."

    def __init__(self):
        self.model_manager = model_manager

    @abstractmethod
    async def process(self, request: AgentRequest) -> AgentResponse:
        """Process an agent request and return a response."""
        pass

    def invoke_llm(self, prompt: str, preferred_model: Optional[str] = None, **kwargs) -> str:
        """Invoke the LLM for this agent's task type."""
        return self.model_manager.invoke(
            task=self.task_type,
            prompt=prompt,
            system_prompt=self.system_prompt,
            preferred_provider=preferred_model,
            **kwargs,
        )

    def success_response(self, data: Dict[str, Any], message: str = "") -> AgentResponse:
        return AgentResponse(
            success=True,
            agent_type=self.agent_type.value,
            data=data,
            message=message,
        )

    def error_response(self, error: str) -> AgentResponse:
        return AgentResponse(
            success=False,
            agent_type=self.agent_type.value,
            error=error,
        )
