import streamlit as st

st.set_page_config(
    page_title="Cricbuzz LiveStats",
    page_icon="🏏",
    layout="wide"
)

st.title("🏏 Cricbuzz LiveStats Dashboard")

st.sidebar.title("🏏 Cricbuzz LiveStats")

st.sidebar.success("Navigation")

st.sidebar.markdown("""
- 🏠 Home
- 🏏 Live Matches
- 📝 CRUD
- 📊 SQL Analytics
- 👤 Top Players
""")

st.write("""
Welcome to the Cricbuzz LiveStats Dashboard.

Use the sidebar to navigate through the project.
""")