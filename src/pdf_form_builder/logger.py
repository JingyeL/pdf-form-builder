"""Logging configuration with SecureLogger."""

from __future__ import annotations

import logging
import sys
from typing import Any

from pdf_form_builder.config import Config


class SecureLogger:
    """Secure logger that prevents sensitive data from being logged."""

    _instance: SecureLogger | None = None
    _logger: logging.Logger | None = None

    def __new__(cls) -> SecureLogger:
        """Ensure singleton pattern."""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    @classmethod
    def setup(cls, config: Config) -> SecureLogger:
        """Initialize logger with configuration."""
        instance = cls()

        # Create logger
        logger = logging.getLogger("pdf_form_builder")
        logger.setLevel(getattr(logging, config.log_level))

        # Remove existing handlers
        logger.handlers.clear()

        # Create console handler
        handler = logging.StreamHandler(sys.stdout)
        handler.setLevel(getattr(logging, config.log_level))

        # Create formatter
        formatter = logging.Formatter(
            "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )
        handler.setFormatter(formatter)

        logger.addHandler(handler)
        cls._logger = logger

        return instance

    @classmethod
    def get_logger(cls) -> logging.Logger:
        """Get or create logger."""
        if cls._logger is None:
            config = Config()
            cls.setup(config)
        assert cls._logger is not None
        return cls._logger

    def _safe_log(self, level: int, message: str, *args: Any, **kwargs: Any) -> None:
        """Internal method to safely log with masking."""
        try:
            # Basic sensitive data masking for common patterns
            masked_message = self._mask_sensitive_data(message)
            masked_args = [self._mask_sensitive_data(str(arg)) for arg in args]
            masked_kwargs = {k: self._mask_sensitive_data(str(v)) for k, v in kwargs.items()}

            if masked_args or masked_kwargs:
                # Format the message with masked arguments
                try:
                    formatted_message = masked_message % tuple(masked_args)
                except (TypeError, ValueError):
                    formatted_message = masked_message
            else:
                formatted_message = masked_message

            if self._logger is not None:
                self._logger.log(level, formatted_message)

        except Exception as e:
            if self._logger is not None:
                self._logger.log(
                    level,
                    f"[LOGGING ERROR] {self._mask_sensitive_data(str(message))} (Error: {e})",
                )
            raise

    def _mask_sensitive_data(self, data: str) -> str:
        """Mask sensitive information in log data."""
        # Convert to string if not already
        if not isinstance(data, str):
            data = str(data)

        # Mask common sensitive patterns
        import re

        # API keys (OpenAI, AWS, etc.)
        data = re.sub(
            r'(?i)(api[_-]?key|apikey|aws[_-]?key)\s*[:=]\s*["\']?([a-zA-Z0-9_-]{20,})["\']?',
            r"\1: [MASKED]",
            data,
        )

        # Tokens
        data = re.sub(
            r'(?i)(token|bearer|auth)\s*[:=]\s*["\']?([a-zA-Z0-9_.-]{20,})["\']?',
            r"\1: [MASKED]",
            data,
        )

        # Passwords
        data = re.sub(
            r'(?i)(password|passwd|pwd)\s*[:=]\s*["\']?([^"\']{3,})["\']?', r"\1: [MASKED]", data
        )

        # Email addresses
        data = re.sub(
            r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b", "[EMAIL_MASKED]", data
        )

        # AWS credentials and account IDs
        data = re.sub(r"\b\d{12}\b", "[ACCOUNT_MASKED]", data)

        return data

    def debug(self, message: str, *args: Any, **kwargs: Any) -> None:
        """Log debug message with automatic token masking."""
        self._safe_log(logging.DEBUG, message, *args, **kwargs)

    def info(self, message: str, *args: Any, **kwargs: Any) -> None:
        """Log info message with automatic token masking."""
        self._safe_log(logging.INFO, message, *args, **kwargs)

    def warning(self, message: str, *args: Any, **kwargs: Any) -> None:
        """Log warning message with automatic token masking."""
        self._safe_log(logging.WARNING, message, *args, **kwargs)

    def warn(self, message: str, *args: Any, **kwargs: Any) -> None:
        """Alias for warning."""
        self._safe_log(logging.WARNING, message, *args, **kwargs)

    def error(self, message: str, *args: Any, **kwargs: Any) -> None:
        """Log error message with automatic token masking."""
        self._safe_log(logging.ERROR, message, *args, **kwargs)

    def critical(self, message: str, *args: Any, **kwargs: Any) -> None:
        """Log critical message with automatic token masking."""
        self._safe_log(logging.CRITICAL, message, *args, **kwargs)

    def exception(self, message: str, *args: Any, **kwargs: Any) -> None:
        """Log exception with automatic token masking."""
        self.error(message, *args, **kwargs)
        # Log the exception traceback
        if self._logger is not None:
            self._logger.exception("")


def get_logger() -> SecureLogger:
    """Get configured logger instance."""
    return SecureLogger()
