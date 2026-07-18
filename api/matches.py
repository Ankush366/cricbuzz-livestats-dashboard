from api.client import get


def get_live_matches():
    return get("matches/v1/live")


def get_upcoming_matches():
    return get("matches/v1/upcoming")


def get_recent_matches():
    return get("matches/v1/recent")


def get_match_info(match_id):
    return get(f"matches/get-info?matchId={match_id}")


def get_scorecard(match_id):
    return get(f"matches/get-scorecard-v2?matchId={match_id}")