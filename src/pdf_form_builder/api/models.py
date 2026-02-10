"""API models for FastAPI endpoints."""

from __future__ import annotations

from typing import Any, Literal

from pydantic import BaseModel, Field


class ProcessingRequest(BaseModel):
    """Request model for processing."""

    request_id: str = Field(description="Unique request identifier")
    data: dict[str, Any] = Field(default_factory=dict, description="Request payload")
    metadata: dict[str, str] | None = Field(None, description="Request metadata")


class ErrorResponse(BaseModel):
    """Standardized error response."""

    error_code: str = Field(description="Error code identifier")
    message: str = Field(description="Human-readable error message")
    details: dict[str, str] | None = Field(None, description="Additional error details")


class HealthResponse(BaseModel):
    """Health check response."""

    status: Literal["healthy", "unhealthy"] = Field(description="Service health status")
    version: str = Field(description="Application version")
    timestamp: float = Field(description="Current timestamp as Unix timestamp")
