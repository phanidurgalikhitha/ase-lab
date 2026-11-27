# Python Calculator with GitHub Actions CI

A beginner-friendly calculator project with unit tests and automated code checks.

## Features

- Addition, subtraction, multiplication, and division
- Handles division by zero
- Unit tests using Python's built-in `unittest`
- Ruff lint checks
- GitHub Actions runs linting and tests on every push and pull request

## Run locally

Make sure Python 3.10 or newer is installed.

```bash
python main.py
```

## Run the unit tests

```bash
python -m unittest discover -v
```

## Run lint checks

Install the development tool:

```bash
python -m pip install -r requirements-dev.txt
```

Then run:

```bash
ruff check .
```

## GitHub Actions setup

The workflow is already included at:

`.github/workflows/python-ci.yml`

Push this project to a GitHub repository. GitHub Actions will automatically run
Ruff lint checks and the unit tests on every push and pull request.

## Project structure

```text
python_ci_project/
├── .github/
│   └── workflows/
│       └── python-ci.yml
├── main.py
├── test_main.py
├── requirements-dev.txt
├── ruff.toml
├── .gitignore
└── README.md
```
