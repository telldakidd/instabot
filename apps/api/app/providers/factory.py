from app.config import settings
from app.providers.base import LLMProvider
from app.providers.mock import MockProvider
from app.providers.anthropic import AnthropicProvider


def get_provider() -> LLMProvider:
    """Return the appropriate LLM provider based on configuration."""
    if settings.ANTHROPIC_API_KEY:
        return AnthropicProvider()
    return MockProvider()
