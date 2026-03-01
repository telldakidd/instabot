import anthropic

from app.providers.base import LLMProvider
from app.config import settings


class AnthropicProvider(LLMProvider):
    """Uses the Anthropic Claude API for text generation."""

    def __init__(self):
        self.client = anthropic.Anthropic(api_key=settings.ANTHROPIC_API_KEY)

    async def generate_text(
        self,
        prompt: str,
        system: str = "",
        model: str = "",
        temperature: float = 0.7,
    ) -> str:
        model = model or settings.LLM_MODEL
        message = self.client.messages.create(
            model=model,
            max_tokens=4096,
            temperature=temperature,
            system=system or "You are a professional AI consultancy assistant. Generate clear, professional business documents.",
            messages=[{"role": "user", "content": prompt}],
        )
        return message.content[0].text
