"""Resource Agent - finds official documentation and learning resources."""

import json

from config.constants import AgentType, TaskType
from agents.base import AgentRequest, AgentResponse, BaseAgent
from resources.topic_resources import get_resources_for_topic
from resources.global_resources import GLOBAL_PLATFORMS, YOUTUBE_CHANNELS, DOCUMENTATION_SITES


class ResourceAgent(BaseAgent):
    agent_type = AgentType.RESOURCE
    task_type = TaskType.RESOURCE

    async def process(self, request: AgentRequest) -> AgentResponse:
        topic = request.payload.get("topic", "")

        resources = {
            "learning_platforms": list(GLOBAL_PLATFORMS),
            "youtube_channels": [
                {"title": ch["name"], "url": ch["url"], "description": ch["description"], "source": ch["name"]}
                for ch in YOUTUBE_CHANNELS
            ],
            "documentation": list(DOCUMENTATION_SITES),
        }

        topic_resources = get_resources_for_topic(topic)
        for key, items in topic_resources.items():
            if key in resources:
                resources[key] = items + resources[key]
            else:
                resources[key] = items

        if topic_resources:
            return self.success_response(
                data={"topic": topic, "resources": resources},
                message=f"Resources for {topic} found!",
            )

        prompt = f"""List learning resources for system design topic: {topic}

Return ONLY valid JSON:
{{
  "videos": [{{"title": "...", "url": "https://www.youtube.com/watch?v=...", "description": "...", "source": "Channel Name"}}],
  "official_docs": [{{"title": "...", "url": "...", "description": "..."}}],
  "architecture_blogs": [{{"title": "...", "url": "...", "description": "..."}}]
}}

Include real YouTube links from Gaurav Sen, ByteByteGo, or Arsh Goyal when relevant."""

        try:
            response = self.invoke_llm(prompt, request.preferred_model)
            parsed = self._parse_json(response)
            if parsed:
                for key, items in parsed.items():
                    if key in resources:
                        resources[key] = items + resources.get(key, [])
                    else:
                        resources[key] = items
        except Exception:
            pass

        return self.success_response(
            data={"topic": topic, "resources": resources},
            message=f"Resources for {topic}!",
        )

    def _parse_json(self, response: str) -> dict:
        try:
            start = response.find("{")
            end = response.rfind("}") + 1
            if start >= 0 and end > start:
                return json.loads(response[start:end])
        except (json.JSONDecodeError, ValueError):
            pass
        return {}
