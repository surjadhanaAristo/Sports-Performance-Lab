"""Dashboard shell. Layout and navigation only: each page is yours to fill with charts."""

from pathlib import Path

import duckdb
import streamlit as st

DB_PATH = Path("data/warehouse.duckdb")

st.set_page_config(page_title="Cross-Sport Performance Lab", layout="wide")


@st.cache_resource
def get_con():
    """One read-only connection, reused across reruns."""
    return duckdb.connect(str(DB_PATH), read_only=True)


def home():
    st.title("Cross-Sport Performance Lab")
    st.write("One question per sport. Pick a module in the sidebar.")
    if not DB_PATH.exists():
        st.warning("No warehouse yet. Run `make ingest` first.")
        return
    tables = get_con().execute("SHOW TABLES").df()
    st.subheader("Tables in the warehouse")
    st.dataframe(tables, hide_index=True)


def nfl():
    st.title("NFL: 4th-down aggressiveness")
    st.sidebar.multiselect("Season", options=[], key="nfl_seasons")  # TODO: fill from your table
    st.sidebar.multiselect("Team", options=[], key="nfl_teams")  # TODO: fill from your table
    st.info("Question, method, result and limitations go here.")


def soccer():
    st.title("Soccer: xG over/under-performance")
    st.info("Coming after the NFL module.")


pages = [
    st.Page(home, title="Home", default=True),
    st.Page(nfl, title="NFL", url_path="nfl"),
    st.Page(soccer, title="Soccer", url_path="soccer"),
]
st.navigation(pages).run()
