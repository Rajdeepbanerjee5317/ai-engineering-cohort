"""Configuration management for the agent system."""

import os
from typing import Literal
from pydantic_settings import BaseSettings
from dotenv import load_dotenv

load_dotenv()


class Config(BaseSettings):
    """Application configuration with validation."""

    # API Configuration
    anthropic_api_key: str
    default_model: str = "claude-sonnet-5"

    # Model options for routing
    haiku_model: str = "claude-haiku-4-5-20251001"
    sonnet_model: str = "claude-sonnet-5"
    opus_model: str = "claude-opus-5"

    # Agent Configuration
    enable_routing: bool = True
    max_iterations: int = 10
    verbose: bool = False

    # Routing Thresholds
    simple_threshold: float = 0.3
    complex_threshold: float = 0.7

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        extra = "ignore"


# Global config instance
config = Config(
    anthropic_api_key=os.getenv("ANTHROPIC_API_KEY", ""),
    enable_routing=os.getenv("ENABLE_ROUTING", "true").lower() == "true",
    verbose=os.getenv("VERBOSE", "false").lower() == "true",
)


# Model complexity levels
ModelComplexity = Literal["simple", "medium", "complex"]


def get_model_for_complexity(complexity: ModelComplexity) -> str:
    """Get the appropriate Claude model based on task complexity."""
    if not config.enable_routing:
        return config.default_model

    complexity_map = {
        "simple": config.haiku_model,
        "medium": config.sonnet_model,
        "complex": config.opus_model,
    }
    return complexity_map[complexity]
