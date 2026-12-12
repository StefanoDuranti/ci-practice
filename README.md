# ci-practice

![tests](https://github.com/StefanoDuranti/ci-practice/actions/workflows/tests.yml/badge.svg)

A small practice project for learning continuous integration with GitHub Actions.
The code (`ministats`, a few basic statistics functions) is deliberately simple; the point is the CI around it.

## What it covers

- Packaging with `pyproject.toml` and a `src/` layout
- Unit tests with pytest
- A GitHub Actions workflow that runs the tests on every push to `main` and every pull request
- A branch ruleset: `main` only accepts changes through pull requests whose tests pass
- Declaring dependencies so the clean CI machine installs them (`pandas`)

## Run the tests locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[test]"
pytest
```
