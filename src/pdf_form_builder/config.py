"""Configuration management for pdf-form-builder."""

from __future__ import annotations

from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Config(BaseSettings):
    """Application configuration from environment variables."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )

    # Service Configuration
    service_name: str = "pdf_form_builder"
    service_version: str = "0.1.0"
    environment: Literal["local", "dev", "prod"] = "dev"

    # Logging Configuration
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = "INFO"

    # AWS Configuration
    aws_region: str = "eu-west-2"
    aws_account_id: str = "981625497676"

    # API Configuration
    api_timeout: int = Field(default=30, gt=0)


def get_config() -> Config:
    """Get application configuration."""
    return Config()
