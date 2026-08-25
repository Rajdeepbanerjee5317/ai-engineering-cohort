"""String manipulation tool."""

from typing import Literal
from pydantic import Field
from src.models import ToolInput, ToolOutput
from src.tools.base import BaseTool


class StringToolInput(ToolInput):
    """Input schema for string operations."""
    operation: Literal["reverse", "uppercase", "lowercase", "count_words", "count_chars", "title_case"] = Field(
        description="String operation to perform"
    )
    text: str = Field(description="Input text to process")


class StringTool(BaseTool):
    """Performs string manipulation operations."""

    name = "string_tool"
    description = "Manipulate strings: reverse, change case, count words/characters"
    input_schema = StringToolInput

    def execute(self, operation: str, text: str) -> ToolOutput:
        """Execute string operation."""
        try:
            result = None

            if operation == "reverse":
                result = text[::-1]
            elif operation == "uppercase":
                result = text.upper()
            elif operation == "lowercase":
                result = text.lower()
            elif operation == "title_case":
                result = text.title()
            elif operation == "count_words":
                result = len(text.split())
            elif operation == "count_chars":
                result = len(text)

            return ToolOutput(
                success=True,
                result=result,
                metadata={"operation": operation, "input_length": len(text)}
            )

        except Exception as e:
            return ToolOutput(
                success=False,
                result=None,
                error=str(e)
            )
