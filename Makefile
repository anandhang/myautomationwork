install:
	pip install poetry
	poetry install
	poetry run playwright install

test:
	poetry run pytest

test-ui:
	poetry run pytest -m ui

test-api:
	poetry run pytest -m api

lint:
	poetry run ruff check .
	poetry run black --check .

format:
	poetry run black .

clean:
	rm -rf reports/*
