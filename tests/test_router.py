"""Tests for complexity router."""

import pytest
from src.agent.router import ComplexityRouter


@pytest.fixture
def router():
    """Create a router instance for testing."""
    return ComplexityRouter(simple_threshold=0.3, complex_threshold=0.7)


def test_simple_query_routing(router):
    """Test that simple queries route to Haiku."""
    queries = [
        "What is 2+2?",
        "Calculate 15% of 100",
        "Who is the president?",
    ]

    for query in queries:
        complexity = router.assess_complexity(query)
        assert complexity == "simple", f"Query '{query}' should be simple, got {complexity}"


def test_medium_query_routing(router):
    """Test that medium complexity queries route to Sonnet."""
    queries = [
        "Search for information about machine learning and explain the basics in detail",
        "Compare the advantages and disadvantages of Python versus JavaScript for web development",
    ]

    for query in queries:
        complexity = router.assess_complexity(query)
        assert complexity == "medium", f"Query '{query}' should be medium, got {complexity}"


def test_complex_query_routing(router):
    """Test that complex queries route to Opus."""
    queries = [
        "Analyze the philosophical implications of artificial intelligence "
        "and compare multiple perspectives on consciousness",
        "Design a comprehensive strategy for implementing a multi-agent "
        "system with consideration for scalability and performance",
    ]

    for query in queries:
        complexity = router.assess_complexity(query)
        assert complexity == "complex", f"Query '{query}' should be complex, got {complexity}"


def test_routing_explanation(router):
    """Test that routing explanations are generated."""
    query = "What is 2+2?"
    complexity = router.assess_complexity(query)
    explanation = router.explain_routing(query, complexity)

    assert isinstance(explanation, str)
    assert len(explanation) > 0
    assert complexity in explanation.lower()
