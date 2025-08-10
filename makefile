.PHONY: install test lint format build publish clean

VENV := .venv
PORT = 8000

ifeq ($(OS),Windows_NT)
	PYTHON := $(VENV)/Scripts/python
	PIP := $(VENV)/Scripts/pip
else
	PYTHON := $(VENV)/bin/python
	PIP := $(VENV)/bin/pip
endif

install:
	@echo "➡️ Installing dependencies..."
	python3 -m venv $(VENV)
	@poetry install

test:
	@echo "🧪 Running tests..."
	@poetry run pytest

run-example:
	@echo "🚀 Running example..."
	@poetry run python run_example.py

build:
	@echo "📦 Building package..."
	@poetry build

publish: build
	@echo "🚀 Publishing package..."
	@poetry publish

clean:
	@echo "🧹 Cleaning up build artifacts..."
	@rm -rf dist/ build/