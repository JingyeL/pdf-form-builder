# pdf-form-builder

A cloud-native FastAPI microservice

## Quick Start

### Prerequisites
- Python 3.12+
- Poetry
- Docker
- AWS CLI configured with credentials

### Local Development

1. **Install dependencies:**
   ```sh
   make install-dev
   ```

2. **Run the API locally:**
   ```sh
   make run
   ```
   The API will be available at `http://localhost:8000`

3. **Run tests:**
   ```sh
   make test
   ```

4. **Run with Docker:**
   ```sh
   make dev
   ```

## Project Structure

```
pdf_form_builder/
├── src/
│   └── pdf_form_builder/
│       ├── api/
│       │   ├── app.py          # FastAPI application
│       │   ├── auth.py         # Authentication logic
│       │   ├── models.py       # Pydantic models
│       │   └── lambda_handler.py  # AWS Lambda handler
│       ├── config.py           # Configuration management
│       ├── logger.py           # Secure logging
│       └── __init__.py
├── tests/                       # Test suite
├── infra/                       # Infrastructure as Code (Terragrunt)
│   └── aws/
│       ├── root.hcl            # Root configuration
│       ├── dev/                # Development environment
│       └── prod/               # Production environment
├── Dockerfile                  # Container image definition
├── docker-compose.yml          # Local development stack
├── Makefile                    # Development commands
├── pyproject.toml              # Poetry configuration
└── README.md                   # This file
```

## Configuration

Configuration is managed via environment variables. See `src/pdf_form_builder/config.py` for available options.

### Local Development (.env)
```
LOG_LEVEL=DEBUG
ENVIRONMENT=dev
AWS_REGION=eu-west-2
AWS_ACCOUNT_ID=981625497676
```

## Authentication

The API uses Bearer token authentication via AWS Secrets Manager.

### Local Testing
For local development without AWS credentials, set a test token in `conftest.py`:
```python
@pytest.fixture
def auth_headers() -> dict[str, str]:
    return {"Authorization": "Bearer test-token-12345678901234567890"}
```

### Production
Store tokens in AWS Secrets Manager with the secret name: `pdf_form_builder-api-auth-secret`

## Endpoints

- `GET /health` - Health check (no auth required)
- `GET /` - Service info (no auth required)
- `POST /process` - Process request (requires Bearer token)

## Infrastructure

The application is deployed on AWS using Lambda + API Gateway.

### Architecture
- **API Gateway**: HTTP API for routing requests
- **Lambda**: Serverless compute running the FastAPI application
- **ECR**: Container image registry
- **Secrets Manager**: Secure token storage

### Deployment

Using Terragrunt for Infrastructure as Code:

```sh
# Plan infrastructure changes
cd infra/aws/dev/eu-west-2
terragrunt plan-all

# Apply changes
terragrunt apply-all
```

## Development Commands

```sh
make help           # Show all available commands
make install-dev    # Install dev dependencies
make test          # Run tests
make lint          # Run linting and type checking
make format        # Format code
make dev           # Start local Docker container
make run           # Run API locally
make pre-commit    # Run pre-commit hooks
make clean         # Clean up artifacts
```

## CI/CD

GitHub Actions workflows automate:
- Testing on every push
- Building and pushing Docker images to ECR
- Deploying infrastructure via Terragrunt
- Running security checks

See `.github/workflows/deploy.yml` for the full pipeline.

## Contributing

1. Create a feature branch: `git checkout -b feature/my-feature`
2. Make changes and run tests: `make test`
3. Run pre-commit checks: `make pre-commit`
4. Create a pull request

## Security

- All logs are sanitized to mask sensitive data (API keys, tokens, emails)
- Secrets are stored in AWS Secrets Manager
- Pre-commit hooks detect secrets before they're committed
- SOPS can be used for additional encryption

## License

MIT
