# Contributing to langchain-anakin

Thank you for your interest in contributing to langchain-anakin! This document provides guidelines and instructions for contributing.

## Development Setup

1. Fork the repository
2. Clone your fork:
   ```bash
   git clone https://github.com/YOUR_USERNAME/langchain-anakin.git
   cd langchain-anakin
   ```

3. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

4. Install dependencies:
   ```bash
   pip install -r requirements-dev.txt
   pip install -e .
   ```

## Code Standards

### Style Guide

We follow PEP 8 style guidelines with the following tools:

- **Black**: For code formatting
- **Ruff**: For linting
- **MyPy**: For type checking

Run these before committing:

```bash
# Format code
black langchain_anakin/

# Lint code
ruff check langchain_anakin/

# Type check
mypy langchain_anakin/
```

### Type Hints

All functions should have type hints:

```python
def my_function(param1: str, param2: int) -> bool:
    """Function with proper type hints."""
    return True
```

### Docstrings

Use Google-style docstrings:

```python
def example_function(param1: str, param2: int) -> str:
    """Brief description of function.

    Longer description if needed.

    Args:
        param1: Description of param1
        param2: Description of param2

    Returns:
        Description of return value

    Raises:
        ValueError: Description of when this is raised
    """
    return f"{param1}-{param2}"
```

## Testing

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=langchain_anakin

# Run specific test file
pytest tests/test_scrape.py
```

### Writing Tests

Create test files in the `tests/` directory:

```python
import pytest
from langchain_anakin import AnakinScrapeTool

def test_scrape_tool_initialization():
    """Test that the scrape tool initializes correctly."""
    tool = AnakinScrapeTool(api_key="test-key")
    assert tool.api_key == "test-key"
    assert tool.name == "anakin_scrape_url"
```

## Pull Request Process

1. **Create a branch** for your feature:
   ```bash
   git checkout -b feature/my-new-feature
   ```

2. **Make your changes** following the code standards

3. **Test your changes**:
   ```bash
   pytest
   black langchain_anakin/
   ruff check langchain_anakin/
   ```

4. **Commit your changes**:
   ```bash
   git add .
   git commit -m "Add feature: description of feature"
   ```

5. **Push to your fork**:
   ```bash
   git push origin feature/my-new-feature
   ```

6. **Create a Pull Request** on GitHub

### PR Guidelines

- Provide a clear description of the changes
- Reference any related issues
- Include tests for new functionality
- Update documentation as needed
- Ensure all CI checks pass

## Adding New Tools

To add a new Anakin tool:

1. Create a new file in `langchain_anakin/tools/`:
   ```python
   # langchain_anakin/tools/my_tool.py
   from typing import Optional, Type
   from pydantic import BaseModel, Field
   from langchain_core.tools import BaseTool
   from langchain_anakin.client import AnakinAPIClient

   class MyToolInput(BaseModel):
       """Input schema for my tool."""
       param: str = Field(description="Description")

   class MyTool(BaseTool):
       """My new tool."""
       name: str = "my_tool"
       description: str = "Tool description"
       args_schema: Type[BaseModel] = MyToolInput
       api_key: str = Field(description="Anakin API key")

       def _run(self, param: str, **kwargs) -> str:
           # Implementation
           pass
   ```

2. Add to `__init__.py`:
   ```python
   from langchain_anakin.tools.my_tool import MyTool
   __all__ = [..., "MyTool"]
   ```

3. Add tests
4. Update documentation

## Updating Client Methods

To add new API endpoints in the client:

1. Add method to `langchain_anakin/client.py`:
   ```python
   def my_method(self, param: str) -> Dict[str, Any]:
       """Description of the method."""
       response = self._make_request(
           "POST",
           "/v1/my-endpoint",
           {"param": param}
       )
       return response
   ```

2. Add tests
3. Create a tool that uses the method

## Documentation

### Updating README

When adding features, update:
- Feature list
- Examples
- API reference
- Installation instructions (if needed)

### Adding Examples

Create example scripts in `examples/`:
1. Follow the naming convention: `feature_name.py`
2. Include docstrings
3. Add to `examples/README.md`

## Release Process

Maintainers will handle releases, but for reference:

1. Update version in `pyproject.toml` and `__init__.py`
2. Update CHANGELOG.md
3. Create a git tag: `git tag -a v0.1.0 -m "Release v0.1.0"`
4. Push tag: `git push origin v0.1.0`
5. Build and publish to PyPI:
   ```bash
   python -m build
   python -m twine upload dist/*
   ```

## Questions?

- Open an issue for bugs or feature requests
- Start a discussion for questions
- Email: anakin@anakininc.com

## Code of Conduct

Be respectful and constructive. We're all here to build great tools together!

Thank you for contributing! 🎉
