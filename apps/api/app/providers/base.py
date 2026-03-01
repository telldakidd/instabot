from abc import ABC, abstractmethod


class LLMProvider(ABC):
    @abstractmethod
    async def generate_text(
        self,
        prompt: str,
        system: str = "",
        model: str = "",
        temperature: float = 0.7,
    ) -> str:
        """Generate text from the LLM."""
        ...
