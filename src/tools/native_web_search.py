"""Web search using Claude's native capability."""

from pydantic import Field
from src.models import ToolInput, ToolOutput
from src.tools.base import BaseTool


class NativeWebSearchInput(ToolInput):
    """Input schema for native web search."""
    query: str = Field(description="Search query")


class NativeWebSearch(BaseTool):
    """Uses Claude's built-in web search."""

    name = "web_search"
    description = "Search the web for current information"
    input_schema = NativeWebSearchInput

    def execute(self, query: str) -> ToolOutput:
        """Placeholder - actual search handled by Claude API."""
        return ToolOutput(
            success=True,
            result=f"Searching for: {query}",
            metadata={"query": query}
        )

    def to_anthropic_schema(self) -> dict:
        """Return Claude's native web search tool schema."""
        return {
            "type": "web_search_20260318",
            "name": "web_search",
            "allowed_callers": ["direct"]
        }
