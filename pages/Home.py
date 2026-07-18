import streamlit as st
import pandas as pd
from database.connection import get_connection

st.set_page_config(page_title="Cricbuzz LiveStats", page_icon="🏏", layout="wide")

st.title("🏏 Cricbuzz LiveStats Dashboard")
st.caption("Real-Time Cricket Analytics using Cricbuzz API and MySQL")

conn = get_connection()

total_matches = pd.read_sql(
    "SELECT COUNT(*) total FROM live_matches", conn
).iloc[0]["total"]

total_series = pd.read_sql(
    "SELECT COUNT(DISTINCT series_name) total FROM live_matches", conn
).iloc[0]["total"]

total_cities = pd.read_sql(
    "SELECT COUNT(DISTINCT city) total FROM live_matches", conn
).iloc[0]["total"]

live_matches = pd.read_sql(
    "SELECT COUNT(*) total FROM live_matches WHERE status NOT LIKE '%Complete%'",
    conn
).iloc[0]["total"]

conn.close()

col1, col2, col3, col4 = st.columns(4)

col1.metric("🏏 Matches", total_matches)
col2.metric("🏆 Series", total_series)
col3.metric("🌍 Cities", total_cities)
col4.metric("🔴 Live", live_matches)

st.divider()

st.success("Data is fetched from Cricbuzz API and stored in MySQL.")