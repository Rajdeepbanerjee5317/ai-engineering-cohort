"""Tests for agent core functionality."""

import pytest
from src.agent import Agent, ComplexityRouter
from src.tools import Calculator, StringTool


def test_agent_initialization():
    """Test agent initializes correctly."""
    agent = Agent(tools=[Calculator()], verbose=False)

    assert agent.tools is not None
    assert "calculator" in agent.tools
    assert agent.max_iterations > 0
    assert agent.router is not None


def test_agent_with_custom_router():
    """Test agent accepts custom router."""
    custom_router = ComplexityRouter(
        simple_threshold=0.4,
        complex_threshold=0.8
    )

    agent = Agent(
        tools=[Calculator()],
        router=custom_router,
        verbose=False
    )

    assert agent.router.simple_threshold == 0.4
    assert agent.router.complex_threshold == 0.8


def test_agent_with_multiple_tools():
    """Test agent handles multiple tools."""
    agent = Agent(
        tools=[Calculator(), StringTool()],
        verbose=False
    )

    assert len(agent.tools) == 2
    assert "calculator" in agent.tools
    assert "string_tool" in agent.tools


def test_agent_tool_schema_generation():
    """Test agent generates tool schemas."""
    agent = Agent(tools=[Calculator()], verbose=False)

    assert len(agent.tool_schemas) == 1
    assert agent.tool_schemas[0]["name"] == "calculator"
    assert "input_schema" in agent.tool_schemas[0]


def test_agent_max_iterations_config():
    """Test agent respects max iterations setting."""
    agent = Agent(
        tools=[Calculator()],
        max_iterations=5,
        verbose=False
    )

    assert agent.max_iterations == 5


def test_is_native_tool():
    """Test native tool detection."""
    from src.tools import NativeWebSearch

    agent = Agent(
        tools=[Calculator(), NativeWebSearch()],
        verbose=False
    )

    assert agent._is_native_tool("web_search") is True
    assert agent._is_native_tool("calculator") is False


def test_agent_verbose_mode():
    """Test agent verbose mode setting."""
    agent_quiet = Agent(tools=[Calculator()], verbose=False)
    agent_verbose = Agent(tools=[Calculator()], verbose=True)

    assert agent_quiet.verbose is False
    assert agent_verbose.verbose is True
