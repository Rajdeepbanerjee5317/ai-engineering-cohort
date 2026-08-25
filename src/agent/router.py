"""Complexity-based model routing logic."""

from typing import Literal
import re


class ComplexityRouter:
    """Routes queries to appropriate Claude models based on complexity."""

    def __init__(
        self,
        simple_threshold: float = 0.3,
        complex_threshold: float = 0.7
    ):
        """Initialize the router with thresholds.

        Args:
            simple_threshold: Score below this uses Haiku
            complex_threshold: Score above this uses Opus
            Between thresholds uses Sonnet
        """
        self.simple_threshold = simple_threshold
        self.complex_threshold = complex_threshold

        # Keywords that indicate complexity
        self.complex_keywords = [
            "analyze", "explain", "compare", "evaluate", "design",
            "strategy", "creative", "nuanced", "complex", "deep",
            "philosophical", "ambiguous", "multiple perspectives"
        ]

        self.simple_keywords = [
            "calculate", "what is", "when", "who", "where",
            "list", "find", "lookup", "search", "get"
        ]

    def assess_complexity(
        self,
        query: str,
        conversation_history: list = None,
        tools_available: list = None
    ) -> Literal["simple", "medium", "complex"]:
        """Assess query complexity and return appropriate level.

        Args:
            query: The user's query
            conversation_history: Previous conversation context
            tools_available: List of available tools

        Returns:
            Complexity level: "simple", "medium", or "complex"
        """
        score = 0.0

        # 1. Query length (longer = potentially more complex)
        word_count = len(query.split())
        if word_count < 10:
            score += 0.0
        elif word_count < 30:
            score += 0.2
        else:
            score += 0.4

        # 2. Keyword analysis
        query_lower = query.lower()

        complex_count = sum(1 for kw in self.complex_keywords if kw in query_lower)
        simple_count = sum(1 for kw in self.simple_keywords if kw in query_lower)

        if complex_count > 0:
            score += 0.3 * complex_count
        if simple_count > 0:
            score -= 0.2 * simple_count

        # 3. Question structure
        if "?" in query:
            # Multiple questions indicate complexity
            question_count = query.count("?")
            if question_count > 1:
                score += 0.2

        # 4. Requires reasoning chains (indicated by "why", "how")
        if re.search(r'\b(why|how)\b', query_lower):
            score += 0.2

        # 5. Multi-step indicators
        multi_step_patterns = [
            r'\bthen\b', r'\bafter\b', r'\bfirst.*second\b',
            r'\band then\b', r'\bstep\b'
        ]
        if any(re.search(pattern, query_lower) for pattern in multi_step_patterns):
            score += 0.3

        # 6. Context from conversation
        if conversation_history and len(conversation_history) > 3:
            score += 0.1  # Longer conversations may need more context

        # Normalize score to 0-1 range
        score = max(0.0, min(1.0, score))

        # Map to complexity levels
        if score < self.simple_threshold:
            return "simple"
        elif score > self.complex_threshold:
            return "complex"
        else:
            return "medium"

    def explain_routing(self, query: str, complexity: str) -> str:
        """Explain why a particular routing decision was made."""
        explanations = {
            "simple": "Query is straightforward with clear factual answer or simple calculation.",
            "medium": "Query requires moderate reasoning or multiple steps.",
            "complex": "Query requires deep analysis, creative thinking, or complex reasoning chains."
        }

        return f"Routed to {complexity.upper()} tier: {explanations[complexity]}"
