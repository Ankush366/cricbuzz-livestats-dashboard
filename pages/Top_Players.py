import streamlit as st
import pandas as pd

st.title("🏏 Top Players")

data = {
    "Player": [
        "Virat Kohli",
        "Rohit Sharma",
        "Babar Azam",
        "Jos Buttler",
        "Kane Williamson"
    ],
    "Runs": [13250, 10850, 6200, 5400, 7300],
    "Average": [57.3, 48.9, 58.1, 41.8, 49.7]
}

df = pd.DataFrame(data)

st.dataframe(df, use_container_width=True)