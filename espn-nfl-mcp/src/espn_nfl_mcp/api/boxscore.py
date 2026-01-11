"""ESPN boxscore API client."""

from typing import Dict, Any
from espn_nfl_mcp.api.base import ESPNAPIClient
from espn_nfl_mcp.api.summary import SummaryAPI
from espn_nfl_mcp.utils import validate_event_id


class BoxscoreAPI:
    """ESPN boxscore API client."""
    
    def __init__(self, api_client: ESPNAPIClient):
        """
        Initialize boxscore API client.
        
        Args:
            api_client: ESPN API client instance
        """
        self.api_client = api_client
        self.summary_api = SummaryAPI(api_client)  # Boxscore is extracted from summary
    
    async def get_boxscore(self, event_id: str) -> Dict[str, Any]:
        """
        Get NFL boxscore for a specific event.
        
        Args:
            event_id: ESPN event ID
        
        Returns:
            Boxscore response dictionary
        
        Raises:
            ESPNAPIError: If API request fails
            ValueError: If event_id format is invalid
        """
        # Boxscore data is part of the summary endpoint
        # Get summary and extract boxscore data
        summary_response = await self.summary_api.get_summary(event_id)
        return summary_response
    
    def extract_boxscore(self, response: Dict[str, Any], event_id: str) -> Dict[str, Any]:
        """
        Extract boxscore from summary response.
        
        Args:
            response: Raw API response (from summary endpoint)
            event_id: ESPN event ID
        
        Returns:
            Boxscore data dictionary
        """
        boxscore_data = {
            "event_id": event_id,
            "teams": [],
        }
        
        # Extract boxscore from response
        boxscore = response.get("boxscore", {})
        teams = boxscore.get("teams", [])
        
        # Extract header for team info
        header = response.get("header", {})
        competitions = header.get("competitions", [{}])
        competition = competitions[0] if competitions else {}
        competitors = competition.get("competitors", [])
        
        for team in teams:
            team_info = team.get("team", {})
            team_id = team_info.get("id")
            
            # Get team name from competitors
            team_name = team_info.get("displayName", "")
            team_abbr = team_info.get("abbreviation", "")
            
            # Determine home/away from competition
            home_away = None
            for competitor in competitors:
                if competitor.get("id") == team_id:
                    home_away = competitor.get("homeAway")
                    break
            
            # Extract team statistics
            team_statistics = team.get("statistics", [])
            team_stats = {}
            
            for stat in team_statistics:
                if not isinstance(stat, dict):
                    continue
                stat_name = stat.get("name", "")
                stat_value = stat.get("value", 0)
                
                # Map ESPN stat names to our format
                stat_mapping = {
                    "totalYards": "total_yds",
                    "rushingYards": "rushing_yds",
                    "passingYards": "passing_yds",
                    "firstDowns": "first_downs",
                    "turnovers": "turnovers",
                    "penalties": "penalties",
                    "penaltyYards": "penalty_yds",
                    "timeOfPossession": "time_of_possession",
                }
                
                mapped_name = stat_mapping.get(stat_name, stat_name)
                # Ensure stat_value is numeric or None - handle "-" and empty values
                try:
                    if stat_value is not None:
                        if isinstance(stat_value, str):
                            # Handle "-", empty, or "N/A" values
                            stat_value_clean = stat_value.strip()
                            if stat_value_clean in ["-", "", "N/A", "—", "n/a"]:
                                stat_value = 0
                            elif stat_value_clean.replace(".", "").replace("-", "").isdigit():
                                stat_value = float(stat_value) if "." in stat_value else int(stat_value)
                            else:
                                stat_value = 0
                        else:
                            stat_value = float(stat_value) if isinstance(stat_value, float) else int(stat_value)
                    else:
                        stat_value = 0
                    team_stats[mapped_name] = stat_value
                except (ValueError, TypeError):
                    # Default to 0 for any parsing errors
                    team_stats[mapped_name] = 0
            
            # Extract player statistics
            players = boxscore.get("players", [])
            team_players = []
            
            for player_group in players:
                player_group_team = player_group.get("team", {})
                if player_group_team.get("id") != team_id:
                    continue
                
                player_statistics = player_group.get("statistics", [])
                
                for player_stat in player_statistics:
                    athlete = player_stat.get("athlete", {})
                    stats_list = player_stat.get("stats", [])
                    
                    # Extract player info
                    player_name = athlete.get("displayName", "")
                    position = athlete.get("position", {}).get("abbreviation", "")
                    jersey = athlete.get("jersey", "")
                    
                    # Extract stats - handle "-" and empty values
                    player_stats = {}
                    for stat in stats_list:
                        if not isinstance(stat, dict):
                            continue
                        stat_name = stat.get("name", "")
                        stat_value = stat.get("value", 0)
                        
                        # Handle "-", empty, or non-numeric values
                        if isinstance(stat_value, str):
                            stat_value_clean = stat_value.strip()
                            if stat_value_clean in ["-", "", "N/A", "—", "n/a"]:
                                stat_value = 0
                            else:
                                try:
                                    # Try to parse as number
                                    stat_value = float(stat_value) if "." in stat_value else int(stat_value)
                                except (ValueError, TypeError):
                                    stat_value = 0
                        elif stat_value is None:
                            stat_value = 0
                        
                        player_stats[stat_name] = stat_value
                    
                    if player_name:
                        team_players.append({
                            "name": player_name,
                            "position": position,
                            "jersey": jersey,
                            "stats": player_stats,
                        })
            
            # Ensure all required fields have defaults
            boxscore_data["teams"].append({
                "team_id": team_id or "",
                "name": team_name or "",
                "abbreviation": team_abbr or "",
                "home_away": home_away,
                "team_stats": team_stats or {},
                "players": team_players,
            })
        
        return boxscore_data

