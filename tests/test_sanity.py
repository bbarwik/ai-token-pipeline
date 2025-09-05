"""Basic tests to verify project setup."""

import pytest

from ai_token_pipeline import __version__


def test_version():
    """Test that version is defined."""
    assert __version__ == "0.1.0"


@pytest.mark.asyncio
async def test_async_works():
    """Test that async tests work."""
    assert True
