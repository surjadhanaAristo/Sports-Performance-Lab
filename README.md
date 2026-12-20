# Cross-Sport Performance Lab

One repo, one shared data pipeline, one analytical question per sport, and a Streamlit dashboard.

| Module | Question | Data | Status |
|---|---|---|---|
| NFL | Does 4th-down aggressiveness (go-for-it rate vs. what win probability suggests) differ by team and season? | [nflverse](https://github.com/nflverse/nflverse-data) play-by-play | In progress |
| Soccer | Which players over- or under-perform their xG, and is that signal or noise? | [StatsBomb Open Data](https://github.com/statsbomb/open-data) | Planned |

## Quickstart

Requires Python 3.11+.

```bash
python -m venv .venv && source .venv/bin/activate
make install   # dependencies
make ingest    # download NFL play-by-play into data/raw and load DuckDB
make test      # data-quality tests
make app       # launch the dashboard
```

Change seasons with `make ingest SEASONS="2023 2024 2025"`.

## Repo layout

```
data/raw/            downloaded source files (gitignored)
data/warehouse.duckdb local DuckDB warehouse (gitignored, rebuilt by make ingest)
src/                 reusable pipeline code (ingest, transforms)
notebooks/           exploration and analysis
tests/               pytest data-quality checks
app/                 Streamlit dashboard
```

## NFL: 4th-down aggressiveness

- **Question:** _TODO_
- **Method:** _TODO_
- **Result:** _TODO_
- **Limitations:** _TODO_

## Soccer: xG over/under-performance

- **Question:** _TODO_
- **Method:** _TODO_
- **Result:** _TODO_
- **Limitations:** _TODO_

## Data quality

_TODO: list the checks in tests/ and why each threshold was chosen._

## Data sources and credits

- NFL play-by-play: nflverse / nflfastR (CC-BY 4.0).
- Soccer event data: StatsBomb Open Data. See their license and attribution requirements before publishing.
