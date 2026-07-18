from api.client import get


def get_team(match_id):
    return get(f"matches/get-team?matchId={match_id}")