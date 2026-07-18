import streamlit as st
import pandas as pd
import plotly.express as px
from database.connection import get_connection

st.title("📊 SQL Analytics")

conn = get_connection()

df = pd.read_sql("""
SELECT series_name, COUNT(*) AS Matches
FROM live_matches
GROUP BY series_name
""", conn)

fig = px.bar(
    df,
    x="series_name",
    y="Matches",
    title="Matches by Series"
)

st.plotly_chart(fig, use_container_width=True)

df2 = pd.read_sql("""
SELECT city, COUNT(*) AS Matches
FROM live_matches
GROUP BY city
""", conn)

fig2 = px.pie(
    df2,
    names="city",
    values="Matches",
    title="Matches by City"
)

st.plotly_chart(fig2, use_container_width=True)
st.subheader("Matches per Series")

series_df = pd.read_sql("""
SELECT series_name, COUNT(*) matches
FROM live_matches
GROUP BY series_name
""", conn)

st.bar_chart(series_df.set_index("series_name"))

st.subheader("Matches per City")

city_df = pd.read_sql("""
SELECT city, COUNT(*) matches
FROM live_matches
GROUP BY city
""", conn)

st.bar_chart(city_df.set_index("city"))

conn.close()