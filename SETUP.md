# Setup Guide

## Prerequisites

- Python 3.9 or higher
- pip
- Anthropic API key from https://console.anthropic.com/

## Installation

```bash
# Navigate to project directory
cd AI-Engineering-Cohort

# Create virtual environment
python -m venv venv

# Activate virtual environment
source venv/bin/activate  # macOS/Linux
# venv\Scripts\activate   # Windows

# Install dependencies
pip install -r requirements.txt
```

## Configuration

```bash
# Copy environment template
cp .env.example .env

# Edit .env file
nano .env  # or vim, code, etc.
```

Required environment variable:
```
ANTHROPIC_API_KEY=your_api_key_here
```

Optional settings:
```
ENABLE_ROUTING=true
VERBOSE=true
MAX_ITERATIONS=10
DEFAULT_MODEL=claude-sonnet-4-5-20250929
```

## Verification

Run tests to verify installation:

```bash
pytest tests/ -v
```

Expected output: All tests passing.

## Running Examples

### Basic Usage
```bash
python examples/simple_query.py
```

### Complex Research
```bash
python examples/complex_research.py
```

## Usage Pattern

```python
from src.agent import Agent
from src.tools import Calculator, WebSearch

agent = Agent(
    tools=[Calculator(), WebSearch()],
    verbose=True
)

result = agent.run("Your query here")
print(result.answer)
```

## Troubleshooting

### Import Errors
Ensure you're in the project root and virtual environment is activated:
```bash
pwd  # Should show AI-Engineering-Cohort directory
which python  # Should show venv/bin/python
```

### API Key Issues
- Verify `.env` file is in project root
- Check API key is valid in Anthropic console
- Ensure no extra spaces around the key in `.env`

### Dependency Conflicts
```bash
pip install --upgrade pip
pip install -r requirements.txt --force-reinstall
```

## Cost Management

### Disable Routing
To use only one model (useful for testing):
```
ENABLE_ROUTING=false
DEFAULT_MODEL=claude-3-5-haiku-20241022
```

### Limit Iterations
Prevent runaway loops:
```
MAX_ITERATIONS=5
```

### Monitor Usage
Check token usage in Anthropic console or add logging in agent code.

## Project Structure

```
src/
├── agent/          # Agent implementation and routing
├── tools/          # Tool definitions
├── models/         # Pydantic schemas
└── config.py       # Configuration

examples/           # Usage examples
tests/             # Test suite
```

## Next Steps

1. Review README.md for architecture details
2. Examine code in src/ directory
3. Add custom tools in src/tools/
4. Modify routing thresholds in src/agent/router.py
