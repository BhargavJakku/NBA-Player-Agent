#NBA Player Agent

#Import Libraries
import os 
import time
import pandas as pd 
from nba_api.stats.static import players
from nba_api.stats.endpoints import playergamelogs

#Cache Directory
CACHE_DIR = "cache_data/players.csv"

def get_current_season():
    return "2025-26" 

def fetch_player_logs(season = None, last_n_games=10):
    if season is None:
        season = get_current_season() 

    logs = playergamelogs.PlayerGameLogs(
        season_nullable= season,
        season_type_nullable= 'Regular Season',
        last_n_games_nullable= last_n_games,
        timeout=60
    )

    df = logs.get_data_frames()[0]

    keep_cols = [col for col in [
        'PLAYER_ID',
        'PLAYER_NAME',
        'TEAM',
        'GAME_ID',
        'GAME_DATE',
        'MATCHUP',
        'WL',
        'MIN',
        'FGM',
        'FGA',
        'FG_PCT',
        'FG3M',
        'FG3A',
        'FG3_PCT',
        'FTM',
        'FTA',
        'FT_PCT',
        'OREB',
        'DREB',
        'REB',
        'AST',
        'STL',
        'BLK',
        'TOV',
        'PF',
        'PTS'
    ] if col in df.columns]
    df = df[keep_cols]

    os.makedirs(os.path.dirname(CACHE_DIR), exist_ok=True)

    df.to_csv(CACHE_DIR, index=False, encoding='utf-8')

    return df


def load_player_logs(refresh=False):
    """
    Load player logs from cache or refresh from NBA API
    """

    if not refresh and os.path.exists(CACHE_DIR):
        return pd.read_csv(CACHE_DIR)

    try:
        return fetch_player_logs()
    except Exception as e:
        if os.path.exists(CACHE_DIR):
            return pd.read_csv(CACHE_DIR)
        raise RuntimeError(f"Failed to load player logs: {e}")