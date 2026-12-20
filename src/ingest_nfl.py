"""Download nflverse play-by-play and load it, untouched, into DuckDB.

This is plumbing only: no filtering, renaming or type fixes. All cleaning
belongs in a later step so the raw table always matches the source files.

Usage:
    python -m src.ingest_nfl --seasons 2024 2025
    python -m src.ingest_nfl --seasons 2024 --force   # re-download
"""

import argparse
import urllib.request
from pathlib import Path

import duckdb

PBP_URL = (
    "https://github.com/nflverse/nflverse-data/releases/download/pbp/play_by_play_{season}.parquet"
)
RAW_DIR = Path("data/raw/nfl")
DB_PATH = Path("data/warehouse.duckdb")
TABLE = "raw_nfl_pbp"


def download_season(season: int, force: bool = False) -> Path:
    """Fetch one season's parquet file into data/raw/nfl, skipping if already cached."""
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    path = RAW_DIR / f"play_by_play_{season}.parquet"
    if path.exists() and not force:
        print(f"[skip] {path} already downloaded")
        return path

    url = PBP_URL.format(season=season)
    print(f"[download] {url}")
    # Write to a temp name first so a half-finished download never looks complete
    tmp = path.with_suffix(".part")
    urllib.request.urlretrieve(url, tmp)
    tmp.rename(path)
    print(f"[saved] {path} ({path.stat().st_size / 1e6:.1f} MB)")
    return path


def load_raw(paths: list[Path]) -> None:
    """Replace the raw table with exactly what is in the parquet files."""
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    files = [str(p) for p in paths]
    with duckdb.connect(str(DB_PATH)) as con:
        # union_by_name: nflverse sometimes adds columns between seasons, so match columns by name
        con.execute(
            f"CREATE OR REPLACE TABLE {TABLE} AS "
            "SELECT * FROM read_parquet(?, union_by_name = true)",
            [files],
        )
        rows = con.execute(
            f"SELECT season, COUNT(*) AS n_rows FROM {TABLE} GROUP BY season ORDER BY season"
        ).fetchall()
        n_cols = len(con.execute(f"DESCRIBE {TABLE}").fetchall())

    print(f"[loaded] {TABLE} in {DB_PATH} with {n_cols} columns")
    for season, n in rows:
        print(f"  season {season}: {n:,} rows")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--seasons", type=int, nargs="+", required=True)
    parser.add_argument("--force", action="store_true", help="re-download even if cached")
    args = parser.parse_args()

    paths = [download_season(s, force=args.force) for s in args.seasons]
    load_raw(paths)


if __name__ == "__main__":
    main()
