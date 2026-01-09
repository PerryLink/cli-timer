# Contributing

Thank you for your interest in `cli-timer`.

This project is currently **personally led and maintained by PerryLink**, so contributions are welcome, but feature direction, roadmap priority, and release timing are still decided by the maintainer.

## Current Maintenance Status

- Active personal maintenance
- Community issues and pull requests are welcome
- Large feature proposals should be discussed in an issue before implementation
- Small fixes, tests, docs improvements, and DX improvements are especially welcome

## How to Report a Bug

When opening an issue, please include:

1. Your operating system and terminal environment
2. Python version
3. Exact command used
4. Expected behavior
5. Actual behavior
6. Error output or screenshot if available
7. Minimal reproduction steps

Recommended issue title format:

```text
[bug] short summary of the problem
```

## Local Development Setup

```bash
git clone https://github.com/PerryLink/cli-timer.git
cd cli-timer
python -m pip install -r requirements-dev.txt
python -m pip install -e .
python -m pytest tests -q
```

## Code Style

Please follow these rules:

- Follow PEP 8
- Keep changes focused and minimal
- Add or update tests for behavior changes
- Make sure the full test suite passes before opening a PR
- Prefer clear CLI behavior and readable terminal output over unnecessary abstraction

Recommended checks:

```bash
python -m pytest tests -q
black src tests
flake8 src tests
```

## Pull Request Process

1. Fork the repository
2. Create a feature branch
3. Make a focused change
4. Add or update tests
5. Run formatting and tests locally
6. Open a pull request with a clear summary
7. Explain why the change is needed and how it was tested

Recommended PR summary format:

```text
## Summary
- what changed
- why it changed

## Testing
- commands run
- environments checked
```

## Notes for Contributors

- Please avoid unrelated refactors in the same PR
- Please discuss major UX or architecture changes before implementation
- Documentation improvements are always appreciated

If you find this project helpful, please give it a ⭐️ Star!
