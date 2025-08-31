# Contributing to Energy Consumption Analysis

We love your input! We want to make contributing to this project as easy and transparent as possible, whether it's:

- Reporting a bug
- Discussing the current state of the code
- Submitting a fix
- Proposing new features
- Becoming a maintainer

## Development Process

We use GitHub to host code, to track issues and feature requests, as well as accept pull requests.

## Pull Request Process

1. Fork the repo and create your branch from `main`.
2. If you've added code that should be tested, add tests.
3. If you've changed APIs, update the documentation.
4. Ensure the test suite passes.
5. Make sure your code lints.
6. Issue that pull request!

## Any contributions you make will be under the MIT Software License

In short, when you submit code changes, your submissions are understood to be under the same [MIT License](LICENSE) that covers the project.

## Report bugs using Github's [issue tracker](https://github.com/Memyer/energi-konsumsi-indonesia/issues)

We use GitHub issues to track public bugs. Report a bug by [opening a new issue](https://github.com/Memyer/energi-konsumsi-indonesia/issues/new).

**Great Bug Reports** tend to have:

- A quick summary and/or background
- Steps to reproduce
  - Be specific!
  - Give sample code if you can
- What you expected would happen
- What actually happens
- Notes (possibly including why you think this might be happening, or stuff you tried that didn't work)

## Development Setup

```bash
git clone https://github.com/Memyer/energi-konsumsi-indonesia.git
cd energi-konsumsi-indonesia
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Running Tests

```bash
pytest tests/ -v
```

## Code Style

- We use Python 3.10+ features
- Follow PEP 8 guidelines
- Add docstrings to all functions
- Use type hints where appropriate
- Keep functions focused and modular

## License

By contributing, you agree that your contributions will be licensed under its MIT License.
