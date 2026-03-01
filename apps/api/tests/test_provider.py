import pytest
from app.providers.mock import MockProvider


@pytest.mark.asyncio
async def test_mock_provider_proposal():
    provider = MockProvider()
    result = await provider.generate_text("Generate a proposal for client X")
    assert "Proposal" in result
    assert "mock-generated" in result.lower()


@pytest.mark.asyncio
async def test_mock_provider_sow():
    provider = MockProvider()
    result = await provider.generate_text("Create a sow document")
    assert "Statement of Work" in result


@pytest.mark.asyncio
async def test_mock_provider_contract():
    provider = MockProvider()
    result = await provider.generate_text("Generate contract terms")
    assert "Service Agreement" in result


@pytest.mark.asyncio
async def test_mock_provider_fallback():
    provider = MockProvider()
    result = await provider.generate_text("Generate something random")
    assert "mock-generated" in result.lower()


def test_provider_factory_returns_mock():
    """Without ANTHROPIC_API_KEY, factory should return MockProvider."""
    from app.providers.factory import get_provider
    provider = get_provider()
    assert isinstance(provider, MockProvider)
