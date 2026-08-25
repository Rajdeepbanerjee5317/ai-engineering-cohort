"""Core agent implementation with ReAct pattern."""

from typing import Optional
import anthropic
from rich.console import Console
from rich.panel import Panel

from src.config import config, get_model_for_complexity
from src.models import AgentStep, AgentResult
from src.tools.base import BaseTool
from src.agent.router import ComplexityRouter


console = Console()


class Agent:
    """Single-agent system with ReAct pattern and model routing."""

    def __init__(
        self,
        tools: list[BaseTool],
        router: Optional[ComplexityRouter] = None,
        max_iterations: Optional[int] = None,
        verbose: bool = None
    ):
        """Initialize the agent.

        Args:
            tools: List of tools available to the agent
            router: Complexity router (creates default if None)
            max_iterations: Maximum reasoning steps
            verbose: Enable detailed logging
        """
        self.client = anthropic.Anthropic(api_key=config.anthropic_api_key)
        self.tools = {tool.name: tool for tool in tools}
        self.router = router or ComplexityRouter()
        self.max_iterations = max_iterations or config.max_iterations
        self.verbose = verbose if verbose is not None else config.verbose

        # Convert tools to Anthropic schema
        self.tool_schemas = [tool.to_anthropic_schema() for tool in tools]

    def _log(self, message: str, style: str = ""):
        """Log message if verbose mode is enabled."""
        if self.verbose:
            console.print(message, style=style)

    def _is_native_tool(self, tool_name: str) -> bool:
        """Check if a tool is a Claude native tool."""
        if tool_name not in self.tools:
            return False
        schema = self.tools[tool_name].to_anthropic_schema()
        # Native tools have 'type' field that starts with specific prefixes
        return isinstance(schema.get('type'), str) and schema['type'].startswith(('web_search', 'web_fetch', 'code_execution'))

    def run(self, query: str) -> AgentResult:
        """Execute the agent with ReAct pattern.

        Args:
            query: User's query/task

        Returns:
            AgentResult with answer and execution trace
        """
        # Assess complexity and route to appropriate model
        complexity = self.router.assess_complexity(
            query=query,
            tools_available=list(self.tools.keys())
        )
        model = get_model_for_complexity(complexity)

        self._log(
            Panel(
                f"[bold]Query:[/bold] {query}\n"
                f"[bold]Complexity:[/bold] {complexity}\n"
                f"[bold]Model:[/bold] {model}",
                title="Agent Started",
                border_style="green"
            )
        )

        # Initialize conversation
        messages = [
            {
                "role": "user",
                "content": query
            }
        ]

        steps = []
        iterations = 0

        # ReAct loop
        while iterations < self.max_iterations:
            iterations += 1
            self._log(f"\n[bold cyan]Iteration {iterations}[/bold cyan]")

            # Call Claude with tools
            response = self.client.messages.create(
                model=model,
                max_tokens=4096,
                tools=self.tool_schemas,
                messages=messages
            )

            # Check if we're done
            if response.stop_reason == "end_turn":
                # Extract final answer - concatenate all text blocks
                text_blocks = [block.text for block in response.content if hasattr(block, "text")]
                answer = "\n".join(text_blocks) if text_blocks else "No answer generated"

                self._log(
                    Panel(answer, title="Final Answer", border_style="green")
                )

                return AgentResult(
                    answer=answer,
                    steps=steps,
                    iterations=iterations
                )

            # Process tool use
            if response.stop_reason == "tool_use":
                # Add assistant response to conversation
                messages.append({
                    "role": "assistant",
                    "content": response.content
                })

                # Execute each tool call
                tool_results = []

                for block in response.content:
                    if block.type == "tool_use":
                        tool_name = block.name
                        tool_input = block.input

                        self._log(
                            f"[bold yellow]Tool:[/bold yellow] {tool_name}\n"
                            f"[bold yellow]Input:[/bold yellow] {tool_input}"
                        )

                        # Execute tool (skip native tools - Claude handles them)
                        if tool_name in self.tools and not self._is_native_tool(tool_name):
                            result = self.tools[tool_name].run(**tool_input)

                            self._log(
                                f"[bold green]Result:[/bold green] {result.result}"
                            )

                            # Record step
                            steps.append(
                                AgentStep(
                                    thought="Using tool to gather information",
                                    action=tool_name,
                                    action_input=tool_input,
                                    observation=str(result.result),
                                    complexity=complexity,
                                    model_used=model
                                )
                            )

                            tool_results.append({
                                "type": "tool_result",
                                "tool_use_id": block.id,
                                "content": str(result.result) if result.success else f"Error: {result.error}"
                            })
                        else:
                            tool_results.append({
                                "type": "tool_result",
                                "tool_use_id": block.id,
                                "content": f"Error: Unknown tool {tool_name}"
                            })

                # Add tool results to conversation
                messages.append({
                    "role": "user",
                    "content": tool_results
                })

        # Max iterations reached
        return AgentResult(
            answer="Maximum iterations reached without finding a complete answer.",
            steps=steps,
            iterations=iterations
        )
