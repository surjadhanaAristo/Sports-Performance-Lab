# Cross-Sport Performance Lab

Stack: Python 3.11+, pandas, DuckDB (`data/warehouse.duckdb`), pytest for data-quality tests,
Streamlit (`app/`), Plotly/Altair. Raw files in `data/raw/` (gitignored). Reusable code in `src/`,
analysis in `notebooks/`. Makefile: `make ingest`, `make test`, `make app`, `make lint`.

Raw tables are prefixed `raw_` and are loaded untouched by `src/ingest_*.py`.

The owner is learning analysis on this project. Claude handles plumbing (scaffolding, downloads,
CI, dashboard layout, environment errors). The owner writes the transformations, data-quality
tests, methods and interpretation; give hints and flag pitfalls there, not finished code.
Never invent statistics: give the code and wait for the owner's output.
