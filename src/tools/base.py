"""Base tool class with Pydantic integration."""

from abc import ABC, abstractmethod
from typing import Any, Type
from pydantic import BaseModel
from src.models import ToolInput, ToolOutput


class BaseTool(ABC):
    """Base class for all tools with Pydantic schema support."""

    name: str
    description: str
    input_schema: Type[ToolInput]

    def __init__(self):
        """Initialize the tool."""
        if not hasattr(self, 'name'):
            raise NotImplementedError("Tool must define a 'name' attribute")
        if not hasattr(self, 'description'):
            raise NotImplementedError("Tool must define a 'description' attribute")
        if not hasattr(self, 'input_schema'):
            raise NotImplementedError("Tool must define an 'input_schema' attribute")

    @abstractmethod
    def execute(self, **kwargs) -> ToolOutput:
        """Execute the tool with validated inputs.

        Args:
            **kwargs: Tool-specific parameters matching input_schema

        Returns:
            ToolOutput with results
        """
        pass

    def validate_input(self, **kwargs) -> ToolInput:
        """Validate input against the Pydantic schema."""
        return self.input_schema(**kwargs)

    def run(self, **kwargs) -> ToolOutput:
        """Validate inputs and execute the tool."""
        try:
            validated_input = self.validate_input(**kwargs)
            return self.execute(**validated_input.model_dump())
        except Exception as e:
            return ToolOutput(
                success=False,
                result=None,
                error=str(e)
            )

    def to_anthropic_schema(self) -> dict:
        """Convert to Anthropic tool schema format."""
        return {
            "name": self.name,
            "description": self.description,
            "input_schema": self.input_schema.model_json_schema()
        }
