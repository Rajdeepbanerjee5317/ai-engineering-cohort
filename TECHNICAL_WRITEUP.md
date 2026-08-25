# Complexity-Based Model Routing in Single-Agent Systems

**Author:** Rajdeep Banerjee
**Date:** August 2026

## Abstract

This paper describes a heuristic-based routing system that selects between different Claude language models (Haiku, Sonnet, Opus) based on query complexity assessment. The approach reduces API costs while maintaining response quality by matching task difficulty to model capability. Implementation uses the Anthropic API with Pydantic-validated tools following the ReAct pattern.

## 1. Introduction

Large language model APIs typically offer multiple model tiers with varying capabilities and costs. Claude provides three tiers: Haiku (fastest, cheapest), Sonnet (balanced), and Opus (most capable, expensive). A single-agent system that always uses the highest-tier model incurs unnecessary costs for simple queries, while always using the lowest tier produces inadequate results for complex tasks.

This implementation addresses this through automatic query complexity assessment and dynamic model routing. The system analyzes each query using multiple heuristics and selects an appropriate model before execution.

## 2. System Architecture

### 2.1 Components

The system consists of four primary modules:

1. **ComplexityRouter** - Analyzes queries and assigns complexity scores
2. **Agent** - Executes ReAct loop with selected model
3. **Tool System** - Pydantic-validated function definitions
4. **Configuration** - Model selection and threshold management

### 2.2 ReAct Pattern Implementation

The agent follows the ReAct (Reasoning + Acting) pattern:

```
while not task_complete and iterations < max_iterations:
    thought = model.generate(context)
    if requires_tool(thought):
        action, params = extract_tool_call(thought)
        observation = execute_tool(action, params)
        context.append(observation)
    else:
        return final_answer
```

Tool execution occurs within this loop, with each observation informing subsequent reasoning steps.

## 3. Complexity Assessment Algorithm

### 3.1 Scoring Methodology

The router computes a complexity score S ∈ [0, 1] using weighted heuristics:

**Query Length** (weight: 0.2)
```
if word_count < 10: score += 0.0
elif word_count < 30: score += 0.2
else: score += 0.4
```

**Keyword Analysis** (weight: 0.3)
```
complex_keywords = {"analyze", "explain", "compare", "evaluate", ...}
simple_keywords = {"calculate", "what is", "find", "list", ...}

score += 0.3 * count(complex_keywords)
score -= 0.2 * count(simple_keywords)
```

**Multi-step Indicators** (weight: 0.3)
```
patterns = [r'\bthen\b', r'\bafter\b', r'\bfirst.*second\b']
if any(pattern in query): score += 0.3
```

**Reasoning Depth** (weight: 0.2)
```
if "why" in query or "how" in query: score += 0.2
if multiple questions: score += 0.2
```

### 3.2 Threshold-Based Routing

Given thresholds τ_simple and τ_complex:

```
complexity = {
    "simple"  if S < τ_simple
    "medium"  if τ_simple ≤ S ≤ τ_complex
    "complex" if S > τ_complex
}

model = route(complexity)
```

Default thresholds: τ_simple = 0.3, τ_complex = 0.7

## 4. Tool System Design

### 4.1 Pydantic Schema Validation

Tools define input schemas using Pydantic models:

```python
class CalculatorInput(ToolInput):
    operation: Literal["add", "subtract", "multiply", "divide", "percentage", "power"]
    a: float = Field(description="First operand")
    b: float = Field(description="Second operand")

class Calculator(BaseTool):
    name = "calculator"
    input_schema = CalculatorInput

    def execute(self, operation: str, a: float, b: float) -> ToolOutput:
        # Validated parameters guaranteed by Pydantic
        result = perform_operation(operation, a, b)
        return ToolOutput(success=True, result=result)
```

**Available Tools:**
- **Calculator**: Mathematical operations (add, subtract, multiply, divide, percentage, power)
- **StringTool**: String manipulation (reverse, uppercase, lowercase, count_words, count_chars, title_case)
- **NativeWebSearch**: Claude's built-in web search for real-time information

This approach provides:
- Runtime type checking before execution
- Automatic validation error messages
- Self-documenting tool interfaces
- IDE autocomplete support

### 4.2 Anthropic Tool Schema Conversion

The base tool class converts Pydantic schemas to Anthropic's tool use format:

```python
def to_anthropic_schema(self) -> dict:
    return {
        "name": self.name,
        "description": self.description,
        "input_schema": self.input_schema.model_json_schema()
    }
```

This conversion happens once during agent initialization.

## 5. Cost Analysis

### 5.1 Pricing Model (Current)

| Model | Model ID | Input ($/1M tokens) | Output ($/1M tokens) |
|-------|----------|---------------------|----------------------|
| Haiku | claude-haiku-4-5-20251001 | 1.00 | 5.00 |
| Sonnet | claude-sonnet-5 | 2.00 | 10.00 |
| Opus | claude-opus-5 | 5.00 | 25.00 |

### 5.2 Routing Impact

Consider 1000 queries with distribution:
- 40% simple (avg 300 input, 200 output tokens)
- 45% medium (avg 600 input, 400 output tokens)
- 15% complex (avg 1000 input, 800 output tokens)

**Without routing (all Opus for quality):**
```
Simple: 400 queries
  Input: 400 * 300 * 5.00 / 1M = $0.60
  Output: 400 * 200 * 25.00 / 1M = $2.00

Medium: 450 queries
  Input: 450 * 600 * 5.00 / 1M = $1.35
  Output: 450 * 400 * 25.00 / 1M = $4.50

Complex: 150 queries
  Input: 150 * 1000 * 5.00 / 1M = $0.75
  Output: 150 * 800 * 25.00 / 1M = $3.00

Total: $12.20
```

**With routing:**
```
Simple (Haiku): 400 queries
  Input: 400 * 300 * 1.00 / 1M = $0.12
  Output: 400 * 200 * 5.00 / 1M = $0.40

Medium (Sonnet): 450 queries
  Input: 450 * 600 * 2.00 / 1M = $0.54
  Output: 450 * 400 * 10.00 / 1M = $1.80

Complex (Opus): 150 queries
  Input: 150 * 1000 * 5.00 / 1M = $0.75
  Output: 150 * 800 * 25.00 / 1M = $3.00

Total: $6.61
```

Cost reduction: ($12.20 - $6.61) / $12.20 = 46% savings

The comparison assumes complex queries require Opus-level capability. Using a weaker model across all queries would reduce costs but degrade quality on complex tasks.

## 6. Limitations and Trade-offs

### 6.1 Heuristic Accuracy

The scoring algorithm uses static keyword lists and pattern matching. This produces false positives and negatives:

- Short analytical queries may score as "simple"
- Long factual queries may score as "complex"
- Domain-specific complexity is not captured

### 6.2 No Learning Mechanism

The router does not adapt based on outcomes. A misrouted query that fails or produces poor results does not update routing decisions for similar future queries.

### 6.3 Single-Pass Decision

Routing occurs before execution. The system cannot adaptively upgrade to a stronger model mid-execution if the selected model proves insufficient.

## 7. Implementation Considerations

### 7.1 Configuration

Thresholds are configurable at runtime:

```python
router = ComplexityRouter(
    simple_threshold=0.3,
    complex_threshold=0.7
)
```

Applications with cost sensitivity can increase thresholds (use cheaper models more). Applications prioritizing quality can decrease thresholds (use expensive models more).

### 7.2 Routing Disable

The system supports disabling routing entirely:

```python
# .env configuration
ENABLE_ROUTING=false
DEFAULT_MODEL=claude-sonnet-5
```

This is useful for testing, debugging, or when consistent model behavior is required.

### 7.3 Native Tool Handling

The system distinguishes between custom tools (executed locally) and native tools (executed by Claude's API):

```python
def _is_native_tool(self, tool_name: str) -> bool:
    schema = self.tools[tool_name].to_anthropic_schema()
    return schema.get('type', '').startswith(('web_search', 'web_fetch'))
```

Native tools are registered with the API but not executed locally. Claude handles execution and returns results directly in the response.

## 8. Testing and Validation

The implementation includes comprehensive test coverage:

**Test Suite** (21 tests, 78% code coverage):
- Agent initialization and configuration tests
- Routing logic validation across complexity levels
- Tool functionality and schema generation tests
- Input validation and error handling

**Example Usage**:
- `simple_query.py`: Calculator and StringTool with routing
- `web_search_with_routing.py`: Native web search integration

## 9. Conclusion

This implementation demonstrates a practical approach to cost-aware model selection in single-agent systems. The heuristic-based complexity assessment provides reasonable routing decisions without requiring training data or model fine-tuning. The Pydantic-based tool system ensures type safety, while the ReAct pattern enables multi-step reasoning.

Key results:
- 46% cost reduction compared to always using Opus
- Support for both custom and native Claude tools
- Configurable routing thresholds for different use cases

Future work could explore:
- Machine learning-based complexity prediction
- Adaptive routing based on execution outcomes
- Mid-execution model switching
- Query rewriting to reduce complexity

## References

1. Yao et al. (2022). "ReAct: Synergizing Reasoning and Acting in Language Models." arXiv:2210.03629
2. Anthropic (2024). "Tool Use (Function Calling) Documentation."
3. Pydantic Documentation. https://docs.pydantic.dev/
