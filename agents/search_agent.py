"""Search Agent - instant concept search."""

from config.constants import AgentType, TaskType
from agents.base import AgentRequest, AgentResponse, BaseAgent
from resources.topic_catalog import TOPIC_CATALOG


class SearchAgent(BaseAgent):
    agent_type = AgentType.SEARCH
    task_type = TaskType.SEARCH

    async def process(self, request: AgentRequest) -> AgentResponse:
        query = request.payload.get("query", "").lower().strip()
        if not query:
            return self.error_response("Search query is required")

        # Search curated catalog first
        results = []
        for topic in TOPIC_CATALOG:
            if query in topic["name"].lower() or query in topic.get("tags", []):
                results.append(topic)

        if results:
            return self.success_response(
                data={"query": query, "results": results[:10]},
                message=f"Found {len(results)} results for '{query}'",
            )

        # AI-powered search fallback
        prompt = f"""Search for system design concepts matching: "{query}"
Return JSON array of results with: name, slug, category, description, relevance_score (0-1)
Include up to 5 results."""

        try:
            response = self.invoke_llm(prompt, request.preferred_model)
            return self.success_response(
                data={"query": query, "results": response, "source": "ai"},
                message=f"AI search results for '{query}'",
            )
        except Exception as e:
            return self.error_response(str(e))
