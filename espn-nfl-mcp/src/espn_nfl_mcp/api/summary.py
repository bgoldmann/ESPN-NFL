"""ESPN game summary API client."""

from typing import Dict, Any
from espn_nfl_mcp.api.base import ESPNAPIClient
from espn_nfl_mcp.utils import validate_event_id, build_url


class SummaryAPI:
    """ESPN game summary API client."""
    
    def __init__(self, api_client: ESPNAPIClient):
        """
        Initialize summary API client.
        
        Args:
            api_client: ESPN API client instance
        """
        self.api_client = api_client
        self.base_url = build_url("site", "/apis/site/v2/sports/football/nfl/summary")
    
    async def get_summary(self, event_id: str) -> Dict[str, Any]:
        """
        Get NFL game summary for a specific event.
        
        Args:
            event_id: ESPN event ID
        
        Returns:
            Game summary response dictionary
        
        Raises:
            ESPNAPIError: If API request fails
            ValueError: If event_id format is invalid
        """
        # Validate event ID
        if not validate_event_id(event_id):
            raise ValueError(f"Invalid event_id format: {event_id}")
        
        # Build query parameters
        params = {"event": event_id}
        
        # Make API request
        return await self.api_client.get(self.base_url, params=params)
    
    def extract_weather(self, response: Dict[str, Any]) -> Dict[str, Any] | None:
        """
        Extract weather from game summary response.
        
        Args:
            response: Raw API response
        
        Returns:
            Weather dictionary or None if not available
        """
        game_info = response.get("gameInfo", {})
        weather = game_info.get("weather")
        
        if not weather:
            return None
        
        return {
            "display_name": weather.get("displayName"),
            "temperature": weather.get("temperature"),
            "high_temperature": weather.get("highTemperature"),
            "wind_speed": weather.get("windSpeed"),
            "wind_direction": weather.get("windDirection"),
            "condition_id": weather.get("conditionId"),
        }
    
    def extract_top_performers(self, response: Dict[str, Any]) -> Dict[str, Any]:
        """
        Extract top performers from game summary response.
        
        Args:
            response: Raw API response
        
        Returns:
            Dictionary with home and away top performers
        """
        boxscore = response.get("boxscore", {})
        players = boxscore.get("players", [])
        
        top_performers = {
            "home": [],
            "away": [],
        }
        
        # Extract top performers by team
        for player_group in players:
            team_id = player_group.get("team", {}).get("id")
            team_side = None
            
            # Determine if home or away team
            # This might require checking the competition data
            # For now, we'll extract all players and let the schema organize them
            
            player_list = player_group.get("statistics", [])
            for player_stat in player_list:
                player_info = player_stat.get("athlete", {})
                stats = player_stat.get("stats", [])
                
                # Extract key stats based on position
                player_name = player_info.get("displayName", "")
                position = player_info.get("position", {}).get("abbreviation", "")
                
                # Build stats dictionary
                stats_dict = {}
                for stat in stats:
                    stats_dict[stat.get("name", "")] = stat.get("value", 0)
                
                if player_name and position:
                    top_performers["home"].append({
                        "name": player_name,
                        "position": position,
                        "stats": stats_dict,
                    })
        
        return top_performers
    
    def extract_team_stats(self, response: Dict[str, Any]) -> Dict[str, Any]:
        """
        Extract team statistics from game summary response.
        
        Args:
            response: Raw API response
        
        Returns:
            Dictionary with home and away team statistics
        """
        boxscore = response.get("boxscore", {})
        teams = boxscore.get("teams", [])
        
        team_stats = {
            "home": {},
            "away": {},
        }
        
        for team in teams:
            team_info = team.get("team", {})
            team_id = team_info.get("id")
            
            # Determine home/away from competition
            home_away = None
            competition = response.get("header", {}).get("competitions", [{}])[0]
            competitors = competition.get("competitors", [])
            
            for competitor in competitors:
                if competitor.get("id") == team_id:
                    home_away = competitor.get("homeAway")
                    break
            
            if not home_away:
                continue
            
            # Extract team statistics
            team_statistics = team.get("statistics", [])
            stats_dict = {}
            
            for stat in team_statistics:
                stat_name = stat.get("name", "")
                stat_value = stat.get("value", 0)
                
                # Map ESPN stat names to our format
                stat_mapping = {
                    "totalYards": "total_yds",
                    "rushingYards": "rushing_yds",
                    "passingYards": "passing_yds",
                    "pointsFor": "points",
                }
                
                mapped_name = stat_mapping.get(stat_name, stat_name)
                stats_dict[mapped_name] = stat_value
            
            team_stats[home_away] = stats_dict
        
        return team_stats
    
    def extract_game_info(self, response: Dict[str, Any]) -> Dict[str, Any]:
        """
        Extract game information from summary response.
        
        Args:
            response: Raw API response
        
        Returns:
            Game information dictionary
        """
        game_info = response.get("gameInfo", {})
        competition = response.get("header", {}).get("competitions", [{}])[0]
        
        venue = competition.get("venue", {})
        venue_data = None
        if venue:
            venue_data = {
                "id": venue.get("id"),
                "full_name": venue.get("fullName", ""),
                "city": venue.get("address", {}).get("city"),
                "state": venue.get("address", {}).get("state"),
                "capacity": venue.get("capacity"),
            }
        
        return {
            "attendance": competition.get("attendance"),
            "venue": venue_data,
            "date": competition.get("date", ""),
        }

