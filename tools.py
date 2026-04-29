import pandas as pdb
from nba_data import load_player_logs

def fantasy_points(row):
    return (
        row['PTS'] * 1.0 +
        row['REB'] * 1.2 +
        row['AST'] * 1.5 +
        row['STL'] * 2.0 +
        row['BLK'] * 3.0 +
        row['TOV'] * -1.0
    )

def get_player_recent_summary(player_name, refresh=False):
    df = load_player_logs(refresh)

    player_df = df[df['PLAYER_NAME'] == player_name].copy()

    if player_df.empty:
        return f"Player {player_name} not found."

    player_df['FS'] = player_df.apply(fantasy_points, axis=1)

    summary = {
        "player": player_name,
        "team": player_df["TEAM"].iloc[0] if "TEAM" in player_df.columns else "N/A",
        "games_used": len(player_df),
        "avg_minutes": round(player_df["MIN"].mean(), 1),
        "avg_points": round(player_df["PTS"].mean(), 1),
        "avg_rebounds": round(player_df["REB"].mean(), 1),
        "avg_assists": round(player_df["AST"].mean(), 1),
        "avg_steals": round(player_df["STL"].mean(), 1),
        "avg_blocks": round(player_df["BLK"].mean(), 1),
        "avg_turnovers": round(player_df["TOV"].mean(), 1),
        "avg_fantasy_score": round(player_df["FS"].mean(), 1)
    }

    return summary

def compare_players(player_names, refresh=False):
    summaries = []
    missing_players = []

    for name in player_names:
        summary = get_player_recent_summary(name, refresh)

        if isinstance(summary, dict):
            summaries.append(summary)
        else:
            missing_players.append(name)
            print(f"⚠️ {summary}")

    if not summaries:
        return {"error": f"Could not find player logs for any of {', '.join(missing_players)}"}

    ranked_players = sorted(summaries, key=lambda x: x["avg_fantasy_score"], reverse=True)
    
    return {
        "recommended_player": ranked_players[0],
        "ranked_players": ranked_players,
        "missing_players": missing_players
    }
    
