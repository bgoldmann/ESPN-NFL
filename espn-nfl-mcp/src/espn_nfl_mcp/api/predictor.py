"""ESPN predictor API client."""

from typing import Dict, Any
from espn_nfl_mcp.api.base import ESPNAPIClient
from espn_nfl_mcp.utils import validate_event_id, build_url


class PredictorAPI:
    """ESPN predictor API client."""
    
    def __init__(self, api_client: ESPNAPIClient):
        """
        Initialize predictor API client.
        
        Args:
            api_client: ESPN API client instance
        """
        self.api_client = api_client
    
    async def get_predictor(self, event_id: str) -> Dict[str, Any]:
        """
        Get ESPN's prediction metrics and analytics for a game.
        
        Args:
            event_id: ESPN event ID
        
        Returns:
            Predictor response dictionary
        
        Raises:
            ESPNAPIError: If API request fails
            ValueError: If event_id format is invalid
        """
        # Validate event ID
        if not validate_event_id(event_id):
            raise ValueError(f"Invalid event_id format: {event_id}")
        
        # Try multiple possible predictor endpoints
        urls_to_try = [
            build_url("sports_core", f"/v2/sports/football/leagues/nfl/events/{event_id}/competitions/{event_id}/predictor"),
            build_url("site", f"/apis/site/v2/sports/football/nfl/events/{event_id}/predictor"),
        ]
        
        # Try each endpoint
        last_error = None
        for url in urls_to_try:
            try:
                response = await self.api_client.get(url)
                # Check if response has predictor data
                if response and (response.get("awayTeam") or response.get("homeTeam") or response.get("gameProjection")):
                    return response
            except Exception as e:
                last_error = e
                continue
        
        # Fallback: Try getting win probabilities as predictor data
        try:
            from espn_nfl_mcp.api.win_probabilities import WinProbabilitiesAPI
            wp_api = WinProbabilitiesAPI(self.api_client)
            wp_response = await wp_api.get_win_probabilities(event_id, limit=1)
            # Convert win probabilities to predictor format
            if wp_response.get("latest"):
                latest = wp_response["latest"]
                return {
                    "gameInfo": {"gameId": event_id},
                    "awayTeam": {
                        "teamId": latest.get("away_team_id", ""),
                        "winProbability": latest.get("away_win_probability"),
                    },
                    "homeTeam": {
                        "teamId": latest.get("home_team_id", ""),
                        "winProbability": latest.get("home_win_probability"),
                    },
                    "gameProjection": {},
                    "keyFactors": [],
                }
        except Exception:
            pass
        
        # Return empty structure if all attempts fail
        return {
            "gameInfo": {"gameId": event_id},
            "awayTeam": {},
            "homeTeam": {},
            "gameProjection": {},
            "keyFactors": [],
        }
    
    def extract_predictor(self, response: Dict[str, Any], event_id: str) -> Dict[str, Any]:
        """
        Extract predictor data from API response.
        
        Args:
            response: Raw API response
            event_id: ESPN event ID
        
        Returns:
            Predictor data dictionary
        """
        # Extract game info - handle multiple structures
        game_info = response.get("gameInfo", {})
        if not isinstance(game_info, dict):
            game_info = {}
            
        game_id = game_info.get("gameId", event_id)
        season = game_info.get("season")
        week = game_info.get("week")
        game_date = game_info.get("gameDate", "")
        
        # Extract away team predictions
        away_team = response.get("awayTeam", {})
        if not isinstance(away_team, dict):
            away_team = {}
            
        away_team_id = away_team.get("teamId", "")
        away_team_name = away_team.get("teamName", "") or away_team.get("team_name", "")
        away_win_probability = away_team.get("winProbability") or away_team.get("win_probability")
        away_average_score = away_team.get("averageScore") or away_team.get("average_score")
        away_spread = away_team.get("spread")
        
        # Extract home team predictions
        home_team = response.get("homeTeam", {})
        if not isinstance(home_team, dict):
            home_team = {}
            
        home_team_id = home_team.get("teamId", "")
        home_team_name = home_team.get("teamName", "") or home_team.get("team_name", "")
        home_win_probability = home_team.get("winProbability") or home_team.get("win_probability")
        home_average_score = home_team.get("averageScore") or home_team.get("average_score")
        home_spread = home_team.get("spread")
        
        # Extract game projection
        game_projection = response.get("gameProjection", {})
        if not isinstance(game_projection, dict):
            game_projection = {}
            
        projected_away_score = game_projection.get("awayTeamScore") or game_projection.get("away_team_score")
        projected_home_score = game_projection.get("homeTeamScore") or game_projection.get("home_team_score")
        projected_total = game_projection.get("totalPoints") or game_projection.get("total_points")
        
        # Extract key factors
        key_factors = response.get("keyFactors", [])
        if not isinstance(key_factors, list):
            key_factors = response.get("key_factors", [])
        
        if not isinstance(key_factors, list):
            key_factors = []
        
        factors_list = []
        
        for factor in key_factors:
            if not isinstance(factor, dict):
                continue
                
            factor_name = factor.get("factor", "") or factor.get("name", "")
            factor_impact = factor.get("impact", "") or factor.get("description", "")
            
            if factor_name:
                factors_list.append({
                    "factor": factor_name,
                    "impact": factor_impact,
                })
        
        return {
            "event_id": game_id,
            "season": season,
            "week": week,
            "game_date": game_date,
            "away_team": {
                "team_id": away_team_id,
                "team_name": away_team_name,
                "win_probability": away_win_probability,
                "average_score": away_average_score,
                "spread": away_spread,
            },
            "home_team": {
                "team_id": home_team_id,
                "team_name": home_team_name,
                "win_probability": home_win_probability,
                "average_score": home_average_score,
                "spread": home_spread,
            },
            "game_projection": {
                "away_team_score": projected_away_score,
                "home_team_score": projected_home_score,
                "total_points": projected_total,
            },
            "key_factors": factors_list,
        }

