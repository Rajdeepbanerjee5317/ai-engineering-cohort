# Single-Agent System with Claude

Implementation of ReAct pattern with complexity-based model routing.

## Overview

This agent system routes tasks to different Claude models based on assessed complexity:
- Haiku for simple queries and calculations
- Sonnet for multi-step reasoning
- Opus for complex analysis

Tools use Pydantic schemas for type validation. The agent follows the ReAct (Reasoning + Acting) pattern with explicit thought-action-observation cycles.

## Architecture

The system implements:
- Complexity assessment heuristics for model selection
- Pydantic-based tool definitions with automatic validation
- ReAct loop: iterative reasoning and tool execution
- Configurable routing thresholds

## Project Structure

```
.
├── src/
│   ├── agent/
│   │   ├── __init__.py
│   │   ├── core.py              # Main agent loop with ReAct pattern
│   │   └── router.py            # Complexity-based model routing
│   ├── tools/
│   │   ├── __init__.py
│   │   ├── base.py              # Base tool class with Pydantic
│   │   ├── calculator.py        # Mathematical operations
│   │   ├── string_tool.py       # String manipulation
│   │   └── native_web_search.py # Claude's native web search
│   ├── models/
│   │   ├── __init__.py
│   │   └── schemas.py           # Pydantic models for I/O
│   └── config.py                # Configuration management
├── examples/
│   ├── simple_query.py          # Calculator + StringTool
│   └── web_search_with_routing.py # Native web search + routing
├── tests/
│   ├── test_agent.py            # Agent initialization tests
│   ├── test_router.py           # Routing logic tests
│   └── test_tools.py            # Tool functionality tests
├── .env.example
├── requirements.txt
├── pyproject.toml
└── README.md
```

## Installation

```bash
# Clone the repository
git clone <your-repo>
cd AI-Engineering-Cohort

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Install package in editable mode
pip install -e .

# Set up environment variables
cp .env.example .env
# Add your ANTHROPIC_API_KEY to .env
```

## Running Examples

```bash
# Basic example with Calculator and StringTool
python3 examples/simple_query.py

# Web search with routing
python3 examples/web_search_with_routing.py
```

## Usage

### Basic Example

```python
from src.agent import Agent
from src.tools import Calculator, StringTool

# Agent with Calculator and StringTool
agent = Agent(
    tools=[Calculator(), StringTool()],
    verbose=True
)

result = agent.run("What is 15% of 2847?")
print(result.answer)
```

### Web Search Example

```python
from src.agent import Agent
from src.tools import NativeWebSearch, Calculator

# Agent with Claude's native web search
agent = Agent(
    tools=[NativeWebSearch(), Calculator()],
    verbose=True
)

result = agent.run("Search for recent AI developments and summarize the top 3")
print(result.answer)
```

### Custom Complexity Routing

```python
from src.agent import Agent, ComplexityRouter

router = ComplexityRouter(
    simple_threshold=0.3,  # Below this → Haiku
    complex_threshold=0.7  # Above this → Opus
)

agent = Agent(
    tools=[Calculator()],
    router=router
)
```

## Configuration

Set environment variables in `.env`:

```
ANTHROPIC_API_KEY=your_key_here
DEFAULT_MODEL=claude-sonnet-5
ENABLE_ROUTING=true
MAX_ITERATIONS=10
VERBOSE=true
```

## Available Tools

- **Calculator**: Mathematical operations (add, subtract, multiply, divide, percentage, power)
- **StringTool**: String manipulation (reverse, uppercase, lowercase, count words/chars)
- **NativeWebSearch**: Claude's built-in web search (requires API access)

## Design Decisions

### Direct API Usage
Uses Anthropic SDK directly rather than frameworks like LangGraph. This provides full control over model selection and routing logic while keeping the implementation transparent.

### Pydantic for Tool Definitions
Tool inputs and outputs use Pydantic models for runtime validation and type checking. This catches invalid inputs before execution.

### Routing Strategy
Complexity assessment uses multiple heuristics:
- Query length and structure
- Keyword analysis (analytical vs factual queries)
- Question complexity patterns (single vs multi-step)

Thresholds are configurable via ComplexityRouter initialization.

## Model Costs

| Model | Model ID | Input (per 1M tokens) | Output (per 1M tokens) |
|-------|----------|----------------------|------------------------|
| Haiku | claude-haiku-4-5-20251001 | $1.00 | $5.00 |
| Sonnet | claude-sonnet-5 | $2.00 | $10.00 |
| Opus | claude-opus-5 | $5.00 | $25.00 |

**Example cost comparison** (1000 queries, 500 input + 300 output tokens each):

Without routing (all Opus):
- Cost: 1000 × (500×$5 + 300×$25) / 1M = $10.00

With routing (50% Haiku, 40% Sonnet, 10% Opus):
- Haiku: 500 × (500×$1 + 300×$5) / 1M = $1.00
- Sonnet: 400 × (500×$2 + 300×$10) / 1M = $1.60
- Opus: 100 × (500×$5 + 300×$25) / 1M = $1.00
- Total: $3.60

**Routing saves 64%** on API costs in this scenario.

## Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src tests/

# Run specific test
pytest tests/test_agent.py -v
```

## License

MIT
