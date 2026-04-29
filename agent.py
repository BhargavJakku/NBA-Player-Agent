import json 
from tools import get_player_recent_summary, compare_players
from llm_wrapper import LLMClient

#define client

llm = LLMClient()

def fantasy_agent(query, refresh=False):
    player_name = [name.strip() for name in query.split(",") if name.strip() ]
    
    if len(player_name) <2:
        return "Please provide at least two player names."

    results = compare_players(player_name, refresh)

    if "error" in results:
        return f"Error: {results['error']}"

    prompt = f"""
    You are a fantasy basketball analyst.
    Analyze the following player data and recommend the best player for a fantasy team.

    USE ONLY THIS DATA:
    {json.dumps(results, indent=2)}

    - Don't mention that you are using player logs or NBA API.
    - Don't mention the date or season.
    - Just provide the analysis and recommendation.

    IMPORTANT
    - Always recommend the player with the highest average fantasy score.
    -Explain why you are recommending this player.
    -Make the explanation clear and concise.

    Format:
    Recommended Start:
    Ranking:
    1.
    2.
    3.

    Why:
    -Reason 1
    -Reason 2
    -Reason 3

    Risk:
    Confidence: [high/medium/low]
    """
    
    return llm.generate(prompt)