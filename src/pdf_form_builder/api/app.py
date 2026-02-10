"""FastAPI application for pdf-form-builder."""

from __future__ import annotations

import time
from contextlib import asynccontextmanager
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse

from pdf_form_builder.api.auth import auth_middleware, auth_service
from pdf_form_builder.api.models import ErrorResponse, HealthResponse, ProcessingRequest
from pdf_form_builder.config import get_config
from pdf_form_builder.logger import SecureLogger, get_logger


@asynccontextmanager
async def lifespan(app: FastAPI) -> Any:
    """Application lifespan manager."""
    # Startup
    config = get_config()
    logger = get_logger()
    logger.info("pdf-form-builder API starting up")

    # Initialize auth service
    await auth_service.initialize()
    logger.info(f"Loaded {len(auth_service.valid_tokens)} authentication tokens")

    # Store config and logger in app state
    app.state.config = config
    app.state.logger = logger

    yield

    # Shutdown
    logger.info("pdf-form-builder API shutting down")


app = FastAPI(
    title="pdf-form-builder API",
    description="A cloud-native FastAPI microservice",
    version="0.1.0",
    lifespan=lifespan,
)

# Add authentication middleware
app.middleware("http")(auth_middleware)


@app.get("/health", response_model=HealthResponse)
async def health_check() -> HealthResponse:
    """Health check endpoint."""
    return HealthResponse(
        status="healthy",
        version="0.1.0",
        timestamp=time.time(),
    )


@app.post("/process", response_model=dict)
async def process_request(request: ProcessingRequest) -> dict:
    """Process a request."""
    # Initialize state if not already done (for testing)
    if not hasattr(app.state, "logger"):
        config = get_config()
        SecureLogger.setup(config)
        app.state.config = config
        app.state.logger = get_logger()

    logger = get_logger()
    start_time = time.time()
    request_id = request.request_id

    try:
        logger.info(f"Processing request {request_id}")

        # TODO: Implement your business logic here
        result = {
            "status": "success",
            "data": {"message": "Processing complete"},
        }

        processing_time = (time.time() - start_time) * 1000
        logger.info(f"Request {request_id} completed in {processing_time:.0f}ms")

        return {
            "request_id": request_id,
            "status": "success",
            "result": result,
            "processing_time_ms": processing_time,
        }

    except Exception as e:
        processing_time = (time.time() - start_time) * 1000
        logger.error(f"Request {request_id} failed after {processing_time:.0f}ms: {e}")

        error_response = ErrorResponse(
            error_code="PROCESSING_FAILED",
            message=str(e),
            details={"request_id": request_id},
        )

        raise HTTPException(status_code=500, detail=error_response.model_dump()) from e


@app.get("/")
async def root() -> dict:
    """Root endpoint."""
    return {
        "service": "pdf-form-builder",
        "version": "0.1.0",
        "endpoints": ["/health", "/process", "/docs"],
    }
