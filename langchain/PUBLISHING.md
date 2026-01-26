# Publishing langchain-anakin to PyPI

This guide explains how to publish the `langchain-anakin` package to PyPI.

## Prerequisites

1. **PyPI Account**: Create accounts on:
   - [PyPI](https://pypi.org/account/register/) (production)
   - [TestPyPI](https://test.pypi.org/account/register/) (testing)

2. **Install Build Tools**:
   ```bash
   pip install build twine
   ```

3. **API Tokens**: Generate API tokens from:
   - PyPI: https://pypi.org/manage/account/token/
   - TestPyPI: https://test.pypi.org/manage/account/token/

## Pre-Publishing Checklist

- [ ] All tests pass: `pytest`
- [ ] Code is formatted: `black langchain_anakin/`
- [ ] Linting passes: `ruff check langchain_anakin/`
- [ ] Type checking passes: `mypy langchain_anakin/`
- [ ] Version updated in `pyproject.toml` and `langchain_anakin/__init__.py`
- [ ] CHANGELOG.md updated
- [ ] README.md is complete
- [ ] All examples work
- [ ] LICENSE file is present

## Step 1: Clean Previous Builds

```bash
# Remove old build artifacts
rm -rf dist/ build/ *.egg-info
```

## Step 2: Build the Package

```bash
# Build source distribution and wheel
python -m build
```

This creates:
- `dist/langchain-anakin-X.Y.Z.tar.gz` (source distribution)
- `dist/langchain_anakin-X.Y.Z-py3-none-any.whl` (wheel)

## Step 3: Test on TestPyPI (Recommended)

### Upload to TestPyPI

```bash
python -m twine upload --repository testpypi dist/*
```

Enter your TestPyPI credentials or token when prompted.

### Test Installation

```bash
# Create a test environment
python -m venv test_env
source test_env/bin/activate  # On Windows: test_env\Scripts\activate

# Install from TestPyPI
pip install --index-url https://test.pypi.org/simple/ --extra-index-url https://pypi.org/simple/ langchain-anakin

# Test the package
python -c "from langchain_anakin import AnakinScrapeTool; print('Success!')"
```

## Step 4: Publish to PyPI

Once testing is successful:

```bash
python -m twine upload dist/*
```

Enter your PyPI credentials or token when prompted.

## Step 5: Verify Installation

```bash
# Create a fresh environment
python -m venv verify_env
source verify_env/bin/activate

# Install from PyPI
pip install langchain-anakin

# Verify
python -c "from langchain_anakin import AnakinScrapeTool, AnakinSearchTool, AnakinAgenticSearchTool; print('All tools imported successfully!')"
```

## Step 6: Create GitHub Release

1. Go to your GitHub repository
2. Click "Releases" → "Create a new release"
3. Tag version: `v0.1.0`
4. Release title: `v0.1.0 - Initial Release`
5. Description: Copy from CHANGELOG.md
6. Attach the built distributions from `dist/`
7. Publish release

## Using API Tokens (Recommended)

Instead of entering credentials each time, use API tokens:

### Configure .pypirc

Create `~/.pypirc`:

```ini
[distutils]
index-servers =
    pypi
    testpypi

[pypi]
username = __token__
password = pypi-YOUR-API-TOKEN-HERE

[testpypi]
username = __token__
password = pypi-YOUR-TESTPYPI-TOKEN-HERE
```

Set permissions:
```bash
chmod 600 ~/.pypirc
```

Now you can upload without entering credentials:
```bash
python -m twine upload --repository testpypi dist/*
python -m twine upload dist/*
```

## Automated Publishing with GitHub Actions

Create `.github/workflows/publish.yml`:

```yaml
name: Publish to PyPI

on:
  release:
    types: [published]

jobs:
  publish:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      
      - name: Install dependencies
        run: |
          pip install build twine
      
      - name: Build package
        run: python -m build
      
      - name: Publish to PyPI
        env:
          TWINE_USERNAME: __token__
          TWINE_PASSWORD: ${{ secrets.PYPI_API_TOKEN }}
        run: twine upload dist/*
```

Add your PyPI API token as a GitHub secret named `PYPI_API_TOKEN`.

## Version Numbering

Follow [Semantic Versioning](https://semver.org/):

- **MAJOR** (1.0.0): Breaking changes
- **MINOR** (0.1.0): New features, backward compatible
- **PATCH** (0.0.1): Bug fixes

Update version in:
1. `pyproject.toml`: `version = "0.1.0"`
2. `langchain_anakin/__init__.py`: `__version__ = "0.1.0"`

## Post-Publishing

1. **Verify on PyPI**: https://pypi.org/project/langchain-anakin/
2. **Update documentation** with installation instructions
3. **Announce** on:
   - Twitter/X
   - LinkedIn
   - Reddit (r/Python, r/LangChain)
   - LangChain Discord
   - Anakin community
4. **Monitor** issues and feedback

## Troubleshooting

### "File already exists"
- You can't re-upload the same version
- Increment version number and rebuild

### "Invalid distribution"
- Check `pyproject.toml` syntax
- Ensure all required files are included
- Verify MANIFEST.in

### "Authentication failed"
- Verify API token is correct
- Check token has upload permissions
- Ensure .pypirc format is correct

### "Missing dependencies"
- Verify all dependencies in `pyproject.toml`
- Test in a clean environment

## Updating the Package

For updates:

1. Make changes to code
2. Update version number
3. Update CHANGELOG.md
4. Run tests
5. Build and publish
6. Create GitHub release

## Resources

- [Python Packaging Guide](https://packaging.python.org/)
- [PyPI Help](https://pypi.org/help/)
- [Twine Documentation](https://twine.readthedocs.io/)
- [Semantic Versioning](https://semver.org/)

## Support

Questions about publishing? Contact anakin@anakininc.com
