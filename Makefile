PY=python

.PHONY: format lint check

format:
	$(PY) -m ruff format .

lint:
	$(PY) -m ruff check .
	$(PY) -m flake8 .
	$(PY) -m mypy

check: lint
