"""AI-powered topic content generation with file caching."""

import json
import re
from pathlib import Path
from typing import Optional

from config.settings import settings
from config.constants import TaskType
from models.model_manager import model_manager
from resources.topic_content import TOPIC_CONTENT, get_topic_content

CACHE_DIR = settings.data_dir / "content_cache"
CACHE_DIR.mkdir(parents=True, exist_ok=True)

CONTENT_PROMPT = """You are a world-class System Design mentor. Generate comprehensive learning content for: {topic}

Return ONLY valid JSON with this exact structure:
{{
  "name": "{topic}",
  "definition": "Clear 2-3 sentence definition",
  "why_it_exists": "What problem it solves and why engineers need it",
  "analogy": "A relatable real-world analogy anyone can understand",
  "how_it_works": "Step-by-step explanation of internal workings",
  "architecture": "Description of architecture and components",
  "industry_examples": {{"Company1": "How they use it", "Company2": "How they use it"}},
  "types": ["Type1", "Type2", "Type3"],
  "pros": ["Advantage 1", "Advantage 2"],
  "cons": ["Disadvantage 1", "Disadvantage 2"],
  "interview_tips": ["Tip 1 with how to answer", "Tip 2"],
  "common_mistakes": ["Mistake 1", "Mistake 2"],
  "best_practices": ["Practice 1", "Practice 2"],
  "summary": "3-4 sentence summary of key takeaways"
}}

Be detailed, accurate, and interview-focused. Use real company examples."""


def _slugify(text: str) -> str:
    slug = text.lower().strip()
    slug = re.sub(r"[^\w\s-]", "", slug)
    return re.sub(r"[\s_]+", "-", slug)


def _cache_path(slug: str) -> Path:
    return CACHE_DIR / f"{slug}.json"


def _load_cache(slug: str) -> Optional[dict]:
    path = _cache_path(slug)
    if path.exists():
        try:
            return json.loads(path.read_text())
        except (json.JSONDecodeError, OSError):
            pass
    return None


def _save_cache(slug: str, content: dict) -> None:
    _cache_path(slug).write_text(json.dumps(content, indent=2))


def _parse_json_response(response: str) -> dict:
    try:
        start = response.find("{")
        end = response.rfind("}") + 1
        if start >= 0 and end > start:
            return json.loads(response[start:end])
    except (json.JSONDecodeError, ValueError):
        pass
    return {}


def _is_placeholder(content: dict) -> bool:
    definition = content.get("definition", "")
    return (
        "Learn about" in definition
        or "Ask the AI Tutor" in content.get("analogy", "")
        or not content.get("how_it_works")
    )


def generate_ai_content(topic: str) -> dict:
    """Generate full topic content using available LLM."""
    slug = _slugify(topic)
    cached = _load_cache(slug)
    if cached and not _is_placeholder(cached):
        return cached

    prompt = CONTENT_PROMPT.format(topic=topic)
    try:
        response = model_manager.invoke(
            task=TaskType.TUTOR,
            prompt=prompt,
            system_prompt="You are a system design expert. Return only valid JSON, no markdown fences.",
        )
        parsed = _parse_json_response(response)
        if parsed:
            parsed["slug"] = slug
            parsed["name"] = parsed.get("name", topic)
            parsed["ai_generated"] = True
            _save_cache(slug, parsed)
            return parsed
    except Exception:
        pass

    return get_topic_content(slug)


def get_full_topic_content(slug: str) -> dict:
    """Get the richest available content for a topic — curated, cached, or AI-generated."""
    slug = _slugify(slug)

    # 1. Curated content with full data
    if slug in TOPIC_CONTENT:
        content = dict(TOPIC_CONTENT[slug])
        content["slug"] = slug
        return content

    # 2. Cached AI content
    cached = _load_cache(slug)
    if cached and not _is_placeholder(cached):
        return cached

    # 3. Static fallback — trigger AI generation
    topic_name = slug.replace("-", " ").title()
    ai_content = generate_ai_content(topic_name)
    if ai_content and not _is_placeholder(ai_content):
        return ai_content

    # 4. Return whatever we have
    return get_topic_content(slug)
