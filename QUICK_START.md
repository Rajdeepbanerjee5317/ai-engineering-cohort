# Quick Start

## Setup

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Install package in editable mode
pip install -e .

# Configure API key
cp .env.example .env
# Edit .env and add ANTHROPIC_API_KEY
```

## Run Examples

```bash
# Calculator and StringTool with routing
python3 examples/simple_query.py

# Native web search with routing
python3 examples/web_search_with_routing.py

# Run all tests
pytest tests/ -v
```

## Core Concepts

### ReAct Pattern
```
Thought → Action → Observation → Repeat until complete
```

The agent reasons about what to do, executes a tool, observes the result, and continues until the task is solved.

### Model Routing
Queries are analyzed and routed to appropriate models:
- Simple queries (calculations, lookups) → Haiku
- Medium complexity (multi-step, research) → Sonnet
- Complex analysis (deep reasoning, ambiguity) → Opus

Routing is configurable via `ComplexityRouter` thresholds.

### Type-Safe Tools

Tools use Pydantic for validation:

```python
class CalculatorInput(ToolInput):
    operation: Literal["add", "subtract", "multiply", "divide"]
    a: float
    b: float

class Calculator(BaseTool):
    name = "calculator"
    description = "Performs mathematical operations"
    input_schema = CalculatorInput

    def execute(self, operation: str, a: float, b: float) -> ToolOutput:
        # Implementation
        pass
```

## Adding Custom Tools

```python
# src/tools/example.py
from pydantic import Field
from src.models import ToolInput, ToolOutput
from src.tools.base import BaseTool

class ExampleInput(ToolInput):
    text: str = Field(description="Input text")

class ExampleTool(BaseTool):
    name = "example"
    description = "Example tool description"
    input_schema = ExampleInput

    def execute(self, text: str) -> ToolOutput:
        result = text.upper()
        return ToolOutput(success=True, result=result)
```

## Configuration

### Adjust Routing Thresholds

```python
router = ComplexityRouter(
    simple_threshold=0.3,   # Below this → Haiku
    complex_threshold=0.7   # Above this → Opus
)

agent = Agent(tools=[...], router=router)
```

### Disable Routing

```python
# In .env
ENABLE_ROUTING=false
DEFAULT_MODEL=claude-sonnet-5
```

## Available Tools

**Calculator**
- Operations: add, subtract, multiply, divide, percentage, power
- Use: Mathematical calculations

**StringTool**
- Operations: reverse, uppercase, lowercase, count_words, count_chars, title_case
- Use: String manipulation tasks

**NativeWebSearch**
- Claude's built-in web search
- Use: Real-time information retrieval
- Note: Requires API access to native tools

## Cost Estimates

Current pricing:

| Model | Model ID | Input/MTok | Output/MTok |
|-------|----------|------------|-------------|
| Haiku | claude-haiku-4-5-20251001 | $1.00 | $5.00 |
| Sonnet | claude-sonnet-5 | $2.00 | $10.00 |
| Opus | claude-opus-5 | $5.00 | $25.00 |

**Example:** 100 queries, 500 input + 300 output tokens each

Without routing (all Opus):
```
Cost = 100 × (500×$5 + 300×$25) / 1M = $1.00
```

With routing (50% Haiku, 40% Sonnet, 10% Opus):
```
Haiku:  50 × (500×$1 + 300×$5) / 1M = $0.10
Sonnet: 40 × (500×$2 + 300×$10) / 1M = $0.16
Opus:   10 × (500×$5 + 300×$25) / 1M = $0.10
Total: $0.36
```

**Routing saves 64%** by using cheaper models for simpler queries.

## Implementation Notes

### Why Direct API vs Framework
- Transparent control over model selection
- No framework abstraction overhead
- Direct access to Claude features
- Simpler to understand and modify

### Architecture Choices
- Tools as classes with Pydantic schemas (validation)
- Separate router module (testable complexity logic)
- Config-driven model selection (easy to adjust)
- Rich console output (debugging visibility)
