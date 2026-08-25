"""Calculator tool for mathematical operations."""

from typing import Literal
from pydantic import Field
from src.models import ToolInput, ToolOutput
from src.tools.base import BaseTool


class CalculatorInput(ToolInput):
    """Input schema for calculator operations."""
    operation: Literal["add", "subtract", "multiply", "divide", "power", "percentage"] = Field(
        description="Mathematical operation to perform"
    )
    a: float = Field(description="First number")
    b: float = Field(description="Second number")


class Calculator(BaseTool):
    """Performs basic mathematical calculations."""

    name = "calculator"
    description = "Performs mathematical operations: add, subtract, multiply, divide, power, percentage"
    input_schema = CalculatorInput

    def execute(self, operation: str, a: float, b: float) -> ToolOutput:
        """Execute the calculation."""
        try:
            result = None

            if operation == "add":
                result = a + b
            elif operation == "subtract":
                result = a - b
            elif operation == "multiply":
                result = a * b
            elif operation == "divide":
                if b == 0:
                    raise ValueError("Cannot divide by zero")
                result = a / b
            elif operation == "power":
                result = a ** b
            elif operation == "percentage":
                result = (a / 100) * b

            return ToolOutput(
                success=True,
                result=result,
                metadata={"operation": operation, "inputs": {"a": a, "b": b}}
            )

        except Exception as e:
            return ToolOutput(
                success=False,
                result=None,
                error=str(e)
            )
