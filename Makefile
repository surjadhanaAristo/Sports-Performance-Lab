# Usage: make install, then make ingest / make test / make app
PYTHON ?= python
SEASONS ?= 2024 2025

.PHONY: install ingest test lint format app

install:
	$(PYTHON) -m pip install -r requirements.txt

ingest:
	$(PYTHON) -m src.ingest_nfl --seasons $(SEASONS)

test:
	$(PYTHON) -m pytest -v

lint:
	$(PYTHON) -m ruff check .

format:
	$(PYTHON) -m ruff format .
	$(PYTHON) -m ruff check --fix .

app:
	$(PYTHON) -m streamlit run app/streamlit_app.py
