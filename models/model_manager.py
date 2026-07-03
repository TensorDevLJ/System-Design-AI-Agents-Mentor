"""Multi-LLM Model Manager - abstracts all LLM providers."""

from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional

from langchain_core.language_models import BaseChatModel
from langchain_core.messages import BaseMessage, HumanMessage, SystemMessage

from config.constants import TaskType
from config.settings import settings


class BaseLLMProvider(ABC):
    """Abstract base for LLM providers."""

    provider_name: str = "base"

    @abstractmethod
    def get_model(self, model_name: Optional[str] = None, **kwargs) -> BaseChatModel:
        pass

    @abstractmethod
    def is_available(self) -> bool:
        pass


class OpenAIProvider(BaseLLMProvider):
    provider_name = "gpt"

    def is_available(self) -> bool:
        return bool(settings.openai_api_key)

    def get_model(self, model_name: Optional[str] = None, **kwargs) -> BaseChatModel:
        from langchain_openai import ChatOpenAI

        return ChatOpenAI(
            model=model_name or "gpt-4o-mini",
            api_key=settings.openai_api_key,
            temperature=kwargs.get("temperature", 0.7),
            max_tokens=kwargs.get("max_tokens", 4096),
        )


class AnthropicProvider(BaseLLMProvider):
    provider_name = "claude"

    def is_available(self) -> bool:
        return bool(settings.anthropic_api_key)

    def get_model(self, model_name: Optional[str] = None, **kwargs) -> BaseChatModel:
        from langchain_anthropic import ChatAnthropic

        return ChatAnthropic(
            model=model_name or "claude-3-5-haiku-20241022",
            api_key=settings.anthropic_api_key,
            temperature=kwargs.get("temperature", 0.7),
            max_tokens=kwargs.get("max_tokens", 4096),
        )


class GeminiProvider(BaseLLMProvider):
    provider_name = "gemini"

    def is_available(self) -> bool:
        return bool(settings.google_api_key)

    def get_model(self, model_name: Optional[str] = None, **kwargs) -> BaseChatModel:
        from langchain_google_genai import ChatGoogleGenerativeAI

        return ChatGoogleGenerativeAI(
            model=model_name or "gemini-2.0-flash",
            google_api_key=settings.google_api_key,
            temperature=kwargs.get("temperature", 0.7),
            max_output_tokens=kwargs.get("max_tokens", 4096),
        )


class MistralProvider(BaseLLMProvider):
    provider_name = "mistral"

    def is_available(self) -> bool:
        return bool(settings.mistral_api_key)

    def get_model(self, model_name: Optional[str] = None, **kwargs) -> BaseChatModel:
        from langchain_openai import ChatOpenAI

        return ChatOpenAI(
            model=model_name or "mistral-large-latest",
            api_key=settings.mistral_api_key,
            base_url="https://api.mistral.ai/v1",
            temperature=kwargs.get("temperature", 0.7),
        )


class GroqProvider(BaseLLMProvider):
    """Groq hosts Llama, Qwen, Granite, GPT-OSS models."""

    provider_name = "groq"

    MODEL_MAP = {
        "llama": "llama-3.3-70b-versatile",
        "qwen": "qwen-2.5-32b",
        "granite": "llama-3.3-70b-versatile",
        "gpt-oss": "llama-3.3-70b-versatile",
    }

    def is_available(self) -> bool:
        return bool(settings.groq_api_key)

    def get_model(self, model_name: Optional[str] = None, **kwargs) -> BaseChatModel:
        from langchain_openai import ChatOpenAI

        resolved = self.MODEL_MAP.get(model_name, model_name) or "llama-3.3-70b-versatile"
        return ChatOpenAI(
            model=resolved,
            api_key=settings.groq_api_key,
            base_url="https://api.groq.com/openai/v1",
            temperature=kwargs.get("temperature", 0.7),
        )


class OllamaProvider(BaseLLMProvider):
    """Local Ollama for Llama, Granite, Qwen, Mistral."""

    provider_name = "ollama"

    def is_available(self) -> bool:
        try:
            import httpx

            resp = httpx.get(f"{settings.ollama_base_url}/api/tags", timeout=2)
            return resp.status_code == 200
        except Exception:
            return False

    def get_model(self, model_name: Optional[str] = None, **kwargs) -> BaseChatModel:
        from langchain_community.chat_models import ChatOllama

        return ChatOllama(
            model=model_name or "llama3",
            base_url=settings.ollama_base_url,
            temperature=kwargs.get("temperature", 0.7),
        )


# Task-to-provider mapping — prioritise providers that don't need OpenAI
TASK_PROVIDER_MAP: Dict[TaskType, List[str]] = {
    TaskType.TUTOR: ["groq", "claude", "gemini", "mistral", "gpt", "ollama"],
    TaskType.QUIZ: ["groq", "gemini", "claude", "mistral", "gpt"],
    TaskType.ROADMAP: ["gemini", "groq", "claude", "mistral", "gpt"],
    TaskType.VISUALIZATION: ["groq", "gemini", "claude", "mistral", "gpt"],
    TaskType.INTERVIEW: ["groq", "gemini", "mistral", "claude", "gpt"],
    TaskType.EVALUATION: ["groq", "claude", "gemini", "mistral", "gpt"],
    TaskType.REPORT: ["groq", "gemini", "claude", "mistral", "gpt"],
    TaskType.SEARCH: ["gemini", "groq", "claude", "mistral", "gpt"],
    TaskType.MOTIVATION: ["groq", "gemini", "claude", "mistral", "gpt"],
    TaskType.RESOURCE: ["gemini", "groq", "claude", "mistral", "gpt"],
    TaskType.REVISION: ["groq", "claude", "gemini", "mistral", "gpt"],
    TaskType.PLANNER: ["gemini", "groq", "claude", "mistral", "gpt"],
    TaskType.COORDINATOR: ["groq", "gemini", "claude", "mistral", "gpt"],
}


class ModelManager:
    """
    Central model manager that selects the best available LLM for each task.
    The rest of the application never depends on a specific model.
    """

    def __init__(self):
        self._providers: Dict[str, BaseLLMProvider] = {
            "gpt": OpenAIProvider(),
            "claude": AnthropicProvider(),
            "gemini": GeminiProvider(),
            "mistral": MistralProvider(),
            "groq": GroqProvider(),
            "ollama": OllamaProvider(),
            "llama": GroqProvider(),
            "qwen": GroqProvider(),
            "granite": GroqProvider(),
        }
        self._model_cache: Dict[str, BaseChatModel] = {}

    def clear_cache(self) -> None:
        self._model_cache.clear()

    def get_provider(self, provider_name: str) -> Optional[BaseLLMProvider]:
        return self._providers.get(provider_name)

    def get_available_providers(self) -> List[str]:
        return [name for name, provider in self._providers.items() if provider.is_available()]

    def get_model_for_task(
        self,
        task: TaskType,
        preferred_provider: Optional[str] = None,
        **kwargs,
    ) -> BaseChatModel:
        """Select the best available model for a given task."""
        cache_key = f"{task.value}:{preferred_provider}"

        if cache_key in self._model_cache:
            return self._model_cache[cache_key]

        # Try preferred provider first
        if preferred_provider and preferred_provider != "auto":
            provider = self._providers.get(preferred_provider)
            if provider and provider.is_available():
                model = provider.get_model(**kwargs)
                self._model_cache[cache_key] = model
                return model

        # Fall back through task-specific priority list
        priority_list = TASK_PROVIDER_MAP.get(task, ["groq", "gemini", "claude", "mistral", "gpt", "ollama"])
        for provider_name in priority_list:
            provider = self._providers.get(provider_name)
            if provider and provider.is_available():
                model = provider.get_model(**kwargs)
                self._model_cache[cache_key] = model
                return model

        raise RuntimeError(
            f"No LLM provider available for task '{task.value}'. "
            "Please configure at least one API key in .env"
        )

    def invoke(
        self,
        task: TaskType,
        prompt: str,
        system_prompt: Optional[str] = None,
        preferred_provider: Optional[str] = None,
        **kwargs,
    ) -> str:
        """Invoke LLM with automatic fallback across providers."""
        priority = list(TASK_PROVIDER_MAP.get(task, ["groq", "gemini", "mistral", "claude", "gpt"]))
        if preferred_provider and preferred_provider != "auto":
            priority = [preferred_provider] + [p for p in priority if p != preferred_provider]

        messages: List[BaseMessage] = []
        if system_prompt:
            messages.append(SystemMessage(content=system_prompt))
        messages.append(HumanMessage(content=prompt))

        last_error = None
        for provider_name in priority:
            provider = self._providers.get(provider_name)
            if not provider or not provider.is_available():
                continue
            try:
                model = provider.get_model(**kwargs)
                response = model.invoke(messages)
                return response.content
            except Exception as e:
                last_error = e
                continue

        raise RuntimeError(f"All LLM providers failed for task '{task.value}': {last_error}")

    def get_task_default_provider(self, task: TaskType) -> str:
        """Get the configured default provider for a task from settings."""
        mapping = {
            TaskType.TUTOR: settings.default_model_tutor,
            TaskType.QUIZ: settings.default_model_quiz,
            TaskType.ROADMAP: settings.default_model_roadmap,
            TaskType.VISUALIZATION: settings.default_model_visualization,
            TaskType.INTERVIEW: settings.default_model_interview,
            TaskType.EVALUATION: settings.default_model_evaluation,
            TaskType.REPORT: settings.default_model_report,
            TaskType.SEARCH: settings.default_model_search,
        }
        return mapping.get(task, "auto")


# Singleton instance
model_manager = ModelManager()
