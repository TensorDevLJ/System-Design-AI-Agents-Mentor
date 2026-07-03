"""Application configuration loaded from environment variables."""

from functools import lru_cache
from pathlib import Path
from typing import Optional

from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # Application
    app_name: str = "System Design AI Mentor"
    app_env: str = "development"
    debug: bool = True
    secret_key: str = "change-me-in-production"

    # Database
    database_url: str = f"sqlite:///{BASE_DIR / 'data' / 'system_design.db'}"

    # API
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    api_url: str = "http://127.0.0.1:8000"
    frontend_url: str = "http://localhost:8501"

    # LLM API Keys
    openai_api_key: Optional[str] = None
    anthropic_api_key: Optional[str] = None
    google_api_key: Optional[str] = None
    mistral_api_key: Optional[str] = None
    groq_api_key: Optional[str] = None
    ollama_base_url: str = "http://localhost:11434"

    # Default models per task (no OpenAI — use Groq/Gemini/Claude/Mistral)
    default_model_tutor: str = "groq"
    default_model_quiz: str = "groq"
    default_model_roadmap: str = "gemini"
    default_model_visualization: str = "groq"
    default_model_interview: str = "groq"
    default_model_evaluation: str = "groq"
    default_model_report: str = "groq"
    default_model_search: str = "gemini"

    # Email
    smtp_host: str = "smtp.gmail.com"
    smtp_port: int = 587
    smtp_user: Optional[str] = None
    smtp_password: Optional[str] = None
    smtp_from_email: str = "noreply@systemdesignmentor.com"

    # Vector Store
    vectorstore_path: str = str(BASE_DIR / "data" / "vectorstore")
    embedding_model: str = "sentence-transformers/all-MiniLM-L6-v2"

    @property
    def data_dir(self) -> Path:
        return BASE_DIR / "data"

    @property
    def is_development(self) -> bool:
        return self.app_env == "development"


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
