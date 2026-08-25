"""Example demonstrating native web search with complexity routing."""

from src.agent import Agent
from src.tools import Calculator, NativeWebSearch, StringTool


def main():
    """Run examples with native web search and routing."""

    # Example 1: Simple web search
    print("\n" + "="*60)
    print("Example 1: Web Search with Routing")
    print("="*60)

    agent = Agent(
        tools=[NativeWebSearch(), Calculator()],
        verbose=True
    )

    result = agent.run("Search for recent AI developments and summarize the top 3")
    print(f"\nIterations: {result.iterations}")

    # Example 2: Complex multi-tool task
    print("\n" + "="*60)
    print("Example 2: Multi-Tool Task (Web + Calc)")
    print("="*60)

    result = agent.run(
        "Search for AI agent pricing information and calculate the average "
        "monthly cost across the top 3 results"
    )
    print(f"\nIterations: {result.iterations}")
    print(f"Steps: {len(result.steps)}")


if __name__ == "__main__":
    main()
