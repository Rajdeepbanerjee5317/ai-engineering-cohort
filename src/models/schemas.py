"""Pydantic models for structured data and tool I/O."""

from typing import Any, Literal, Optional
from pydantic import BaseModel, Field


class ToolInput(BaseModel):
    """Base model for tool inputs with validation."""
    pass


class ToolOutput(BaseModel):
    """Structured output from tool execution."""
    success: bool
    result: Any
    error: Optional[str] = None
    metadata: dict = Field(default_factory=dict)


class AgentThought(BaseModel):
    """Represents a reasoning step in the ReAct pattern."""
    thought: str = Field(description="The agent's reasoning about what to do next")
    action: Optional[str] = Field(None, description="Tool to use")
    action_input: Optional[dict] = Field(None, description="Input for the tool")


class AgentStep(BaseModel):
    """Complete step in agent execution."""
    thought: str
    action: Optional[str] = None
    action_input: Optional[dict] = None
    observation: Optional[str] = None
    complexity: Literal["simple", "medium", "complex"] = "medium"
    model_used: str = "claude-sonnet-4-5-20250929"


class AgentResult(BaseModel):
    """Final result from agent execution."""
    answer: str
    steps: list[AgentStep] = Field(default_factory=list)
    total_tokens: int = 0
    total_cost: float = 0.0
    iterations: int = 0
