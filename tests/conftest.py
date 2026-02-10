"""Pytest configuration and fixtures."""

from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from pdf_form_builder.api.app import app
from pdf_form_builder.config import Config


@pytest.fixture
def client() -> TestClient:
    """Create a test client for the FastAPI app."""
    return TestClient(app)


@pytest.fixture
def config() -> Config:
    """Create a test config."""
    return Config(environment="test", log_level="ERROR")


@pytest.fixture
def auth_headers() -> dict[str, str]:
    """Create valid auth headers for testing."""
    return {"Authorization": "Bearer test-token-12345678901234567890"}
