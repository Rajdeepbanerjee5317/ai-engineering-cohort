"""Tests for tools."""

import pytest
from src.tools import Calculator, StringTool


def test_calculator_addition():
    """Test calculator addition."""
    calc = Calculator()
    result = calc.run(operation="add", a=5, b=3)

    assert result.success is True
    assert result.result == 8
    assert result.error is None


def test_calculator_division():
    """Test calculator division."""
    calc = Calculator()
    result = calc.run(operation="divide", a=10, b=2)

    assert result.success is True
    assert result.result == 5.0


def test_calculator_division_by_zero():
    """Test calculator handles division by zero."""
    calc = Calculator()
    result = calc.run(operation="divide", a=10, b=0)

    assert result.success is False
    assert "zero" in result.error.lower()


def test_calculator_percentage():
    """Test calculator percentage."""
    calc = Calculator()
    result = calc.run(operation="percentage", a=15, b=100)

    assert result.success is True
    assert result.result == 15.0  # 15% of 100


def test_calculator_schema_generation():
    """Test that calculator generates proper Anthropic schema."""
    calc = Calculator()
    schema = calc.to_anthropic_schema()

    assert schema["name"] == "calculator"
    assert "description" in schema
    assert "input_schema" in schema


def test_string_tool_reverse():
    """Test string tool reverse operation."""
    tool = StringTool()
    result = tool.run(operation="reverse", text="hello")

    assert result.success is True
    assert result.result == "olleh"


def test_string_tool_uppercase():
    """Test string tool uppercase operation."""
    tool = StringTool()
    result = tool.run(operation="uppercase", text="hello")

    assert result.success is True
    assert result.result == "HELLO"


def test_string_tool_count_words():
    """Test string tool word count."""
    tool = StringTool()
    result = tool.run(operation="count_words", text="hello world test")

    assert result.success is True
    assert result.result == 3


def test_string_tool_schema():
    """Test string tool schema generation."""
    tool = StringTool()
    schema = tool.to_anthropic_schema()

    assert schema["name"] == "string_tool"
    assert "description" in schema
    assert "input_schema" in schema


def test_invalid_tool_input():
    """Test that invalid inputs are caught."""
    calc = Calculator()

    # Missing required parameter should fail validation
    with pytest.raises(Exception):
        calc.validate_input(operation="add", a=5)  # Missing 'b'
