from api.matches import get_live_matches
from database.connection import get_connection


def save_live_matches():
    data = get_live_matches()

    conn = get_connection()
    cursor = conn.cursor()

    for match_type in data.get("typeMatches", []):

        for series in match_type.get("seriesMatches", []):

            wrapper = series.get("seriesAdWrapper")

            if not wrapper:
                continue

            series_name = wrapper.get("seriesName")

            for match in wrapper.get("matches", []):

                info = match.get("matchInfo", {})
                venue = info.get("venueInfo", {})

                cursor.execute("""
                INSERT INTO live_matches
                (match_id, series_name, match_desc, team1, team2, venue, city, status)
                VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
                ON DUPLICATE KEY UPDATE
                status=VALUES(status)
                """, (
                    info.get("matchId"),
                    series_name,
                    info.get("matchDesc"),
                    info.get("team1", {}).get("teamName"),
                    info.get("team2", {}).get("teamName"),
                    venue.get("ground"),
                    venue.get("city"),
                    info.get("status")
                ))

    conn.commit()

    cursor.close()
    conn.close()

    print("✅ Live Matches Saved Successfully")