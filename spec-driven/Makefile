.PHONY: setup run test lint

setup:
	pip install -e .

run:
	uvicorn app.main:app --reload

test:
	pytest tests/

lint:
	ruff check .
