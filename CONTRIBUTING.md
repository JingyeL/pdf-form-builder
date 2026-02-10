# Contributing to pdf-form-builder

Thank you for your interest in contributing! Please follow these guidelines:

## Development Setup

1. **Install dependencies:**
   ```sh
   make install-dev
   ```

2. **Create a feature branch:**
   ```sh
   git checkout -b feature/my-feature
   ```

## Code Quality

Before committing code:

1. **Run tests:**
   ```sh
   make test
   ```

2. **Run linting:**
   ```sh
   make lint
   ```

3. **Format code:**
   ```sh
   make format
   ```

4. **Run pre-commit hooks:**
   ```sh
   make pre-commit
   ```

## Commit Messages

Use clear, descriptive commit messages:
- ✨ `feat:` for new features
- 🐛 `fix:` for bug fixes
- 📚 `docs:` for documentation
- ♻️ `refactor:` for refactoring
- ✅ `test:` for tests
- 🎨 `style:` for code style changes

Example: `feat: add process endpoint for async requests`

## Pull Request Process

1. Make sure all tests pass
2. Update documentation if needed
3. Create a descriptive PR title and description
4. Request review from maintainers
5. Address review feedback

## Testing Guidelines

- Write tests for new features and bug fixes
- Aim for >80% code coverage
- Use fixtures for common test data
- Mark slow tests with `@pytest.mark.slow`

## Infrastructure Changes

When modifying Terraform/Terragrunt:

1. Run `terragrunt plan` to review changes
2. Document your changes in the PR
3. Ensure no secrets are committed
4. Wait for approval before applying

## Questions?

Open an issue or contact the maintainers for clarification.
