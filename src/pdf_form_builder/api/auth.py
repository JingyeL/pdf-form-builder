"""Authentication utilities for pdf-form-builder API."""

import json
from collections.abc import Awaitable, Callable
from typing import Any

import boto3
from fastapi import Depends, HTTPException, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from starlette.responses import JSONResponse


class AuthService:
    """Service for handling authentication with AWS Secrets Manager."""

    def __init__(self, secret_name: str = "pdf_form_builder-api-auth-secret"):
        self.secret_name = secret_name
        self._valid_tokens: list[str] = []
        self._initialized = False

    async def initialize(self) -> None:
        """Initialize the auth service by loading tokens from AWS Secrets Manager."""
        if self._initialized:
            return

        try:
            # Create a Secrets Manager client
            client = boto3.client("secretsmanager")

            # Retrieve the secret
            response = client.get_secret_value(SecretId=self.secret_name)
            secret_string = response["SecretString"]

            # Parse the secret
            secret_data = json.loads(secret_string)

            # Extract bearer tokens
            self._valid_tokens = secret_data.get("bearer_token", [])
            self._initialized = True

        except Exception as e:
            # If we can't load from Secrets Manager, log error but don't fail
            # This allows the app to start even without AWS credentials for local development
            import logging

            logger = logging.getLogger(__name__)
            logger.warning(f"Failed to load authentication tokens from Secrets Manager: {e}")
            self._valid_tokens = []
            self._initialized = True

    def validate_token(self, token: str) -> bool:
        """Validate if a bearer token is valid."""
        return token in self._valid_tokens

    @property
    def valid_tokens(self) -> list[str]:
        """Get the list of valid tokens."""
        return self._valid_tokens.copy()


# Global auth service instance
auth_service = AuthService()

# FastAPI security scheme
security = HTTPBearer()
default_credentials = Depends(security)


async def get_current_token(credentials: HTTPAuthorizationCredentials = default_credentials) -> str:
    """Dependency to get and validate the current bearer token."""
    await auth_service.initialize()

    token = credentials.credentials

    if not auth_service.validate_token(token):
        raise HTTPException(
            status_code=401,
            detail="Invalid authentication token",
            headers={"WWW-Authenticate": "Bearer"},
        )

    return token


async def auth_middleware(request: Request, call_next: Callable[[Request], Awaitable[Any]]) -> Any:
    """Middleware to handle authentication for protected routes."""
    # Skip authentication for health check and root endpoint
    if request.url.path in ["/health", "/"]:
        return await call_next(request)

    # For other routes, check for Authorization header
    authorization = request.headers.get("Authorization")

    if not authorization:
        return JSONResponse(
            status_code=401,
            content={"detail": "Authorization header missing"},
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Check if it's a Bearer token
    if not authorization.startswith("Bearer "):
        return JSONResponse(
            status_code=401,
            content={"detail": "Invalid authorization scheme. Use Bearer token"},
            headers={"WWW-Authenticate": "Bearer"},
        )

    token = authorization[7:]  # Remove "Bearer " prefix

    # Validate token
    await auth_service.initialize()
    if not auth_service.validate_token(token):
        return JSONResponse(
            status_code=401,
            content={"detail": "Invalid authentication token"},
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Continue with the request
    return await call_next(request)
