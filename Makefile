.PHONY: help install install-dev build test lint format dev run encrypt decrypt

help: ## Show this help message
	@echo "pdf-form-builder - Development Commands"
	@echo ""
	@echo "Usage: make [target]"
	@echo ""
	@echo "Targets:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "  %-20s %s\n", $$1, $$2}'

install: ## Install dependencies
	@echo "📦 Installing dependencies..."
	poetry install

install-dev: ## Install development dependencies
	@echo "📦 Installing dev dependencies..."
	poetry install --with dev

build: ## Build release packages
	@echo "📦 Building release packages..."
	poetry build

test: ## Run tests
	@echo "🧪 Running tests..."
	poetry run pytest tests/

test-cov: ## Run tests with coverage
	@echo "🧪 Running tests with coverage..."
	poetry run pytest tests/ --cov=pdf_form_builder --cov-report=html

lint: ## Run linting and type checking
	@echo "🔍 Running linting..."
	poetry run ruff check . && poetry run mypy src/pdf_form_builder/

format: ## Format code
	@echo "✨ Formatting code..."
	poetry run ruff format . && poetry run isort .

dev: ## Start local development container
	@echo "🐳 Starting local development container..."
	docker-compose up --build

run: ## Start API locally without Docker
	@echo "🚀 Starting API locally..."
	poetry run uvicorn pdf_form_builder.api.app:app --reload

clean: ## Clean up build artifacts
	@echo "🧹 Cleaning up..."
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".pytest_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".mypy_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name "*.egg-info" -exec rm -rf {} + 2>/dev/null || true
	rm -rf build/ dist/ .coverage htmlcov/
	@echo "✅ Cleanup complete"

pre-commit: ## Run pre-commit hooks
	@echo "🔐 Running pre-commit hooks..."
	poetry run pre-commit run --all-files
