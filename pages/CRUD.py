import streamlit as st
import pandas as pd
from database.connection import get_connection

st.title("📝 CRUD Operations")

conn = get_connection()
cursor = conn.cursor()

# ---------------- ADD MATCH ----------------
st.header("➕ Add New Match")

with st.form("add_match"):
    match_id = st.number_input("Match ID", min_value=1, step=1)
    series_name = st.text_input("Series Name")
    match_desc = st.text_input("Match Description")
    team1 = st.text_input("Team 1")
    team2 = st.text_input("Team 2")
    venue = st.text_input("Venue")
    city = st.text_input("City")
    status = st.text_input("Status")

    submit = st.form_submit_button("Add Match")

    if submit:
        cursor.execute("SELECT COUNT(*) FROM live_matches WHERE match_id=%s", (match_id,))
        exists = cursor.fetchone()[0]

        if exists:
            st.error("❌ Match already exists.")
        else:
            cursor.execute("""
            INSERT INTO live_matches
            (match_id, series_name, match_desc, team1, team2, venue, city, status)
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
            """, (
                match_id,
                series_name,
                match_desc,
                team1,
                team2,
                venue,
                city,
                status
            ))

            conn.commit()
            st.success("✅ Match Added Successfully")

# ---------------- UPDATE ----------------
st.header("✏️ Update Match Status")

update_id = st.number_input("Match ID to Update", min_value=1, key="update")
new_status = st.text_input("New Status")

if st.button("Update Status"):
    cursor.execute("""
        UPDATE live_matches
        SET status=%s
        WHERE match_id=%s
    """, (new_status, update_id))

    conn.commit()

    if cursor.rowcount > 0:
        st.success("✅ Status Updated")
    else:
        st.warning("No match found with that Match ID.")

# ---------------- DELETE ----------------
st.header("🗑️ Delete Match")

delete_id = st.number_input("Match ID to Delete", min_value=1, key="delete")

if st.button("Delete Match"):
    cursor.execute("""
        DELETE FROM live_matches
        WHERE match_id=%s
    """, (delete_id,))

    conn.commit()

    if cursor.rowcount > 0:
        st.success("✅ Match Deleted")
    else:
        st.warning("No match found with that Match ID.")

# ---------------- DISPLAY ----------------
st.header("📋 All Matches")

df = pd.read_sql("SELECT * FROM live_matches", conn)

st.dataframe(df, use_container_width=True)

cursor.close()
conn.close()