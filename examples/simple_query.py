"""Simple example of using the agent."""

from src.agent import Agent
from src.tools import Calculator, StringTool


def main():
    """Run a simple agent query."""

    # Example 1: Simple calculation
    print("\n" + "="*60)
    print("Example 1: Simple Calculation")
    print("="*60)

    agent = Agent(tools=[Calculator()], verbose=True)
    result = agent.run("What is 15% of 2847?")
    print(f"\nAnswer: {result.answer}")
    print(f"Iterations: {result.iterations}")

    # Example 2: String manipulation
    print("\n" + "="*60)
    print("Example 2: String Manipulation")
    print("="*60)

    agent = Agent(tools=[StringTool()], verbose=True)
    result = agent.run("Reverse the text 'Hello World' and count how many characters it has")
    print(f"\nAnswer: {result.answer}")
    print(f"Iterations: {result.iterations}")

    # Example 3: Multi-step task
    print("\n" + "="*60)
    print("Example 3: Multi-step Task")
    print("="*60)

    agent = Agent(tools=[Calculator(), StringTool()], verbose=True)
    result = agent.run(
        "Calculate 25% of 1500, then convert the result to uppercase text"
    )
    print(f"\nAnswer: {result.answer}")
    print(f"Iterations: {result.iterations}")
    print(f"Steps taken: {len(result.steps)}")


if __name__ == "__main__":
    main()
