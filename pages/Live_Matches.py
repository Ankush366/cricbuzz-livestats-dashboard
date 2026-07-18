import streamlit as st
import pandas as pd
from database.connection import get_connection

st.title("🏏 Live Cricket Matches")

conn = get_connection()

df = pd.read_sql("""
SELECT
match_id,
series_name,
team1,
team2,
venue,
city,
status
FROM live_matches
""", conn)

search = st.text_input("🔍 Search Team")

if search:
    df = df[
        df["team1"].str.contains(search, case=False)
        | df["team2"].str.contains(search, case=False)
    ]

st.dataframe(df, use_container_width=True)
if st.button("🔄 Refresh Live Data"):
    st.rerun()
conn.close()