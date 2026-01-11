"""ESPN schedule API client."""

from typing import Optional, Dict, Any
from espn_nfl_mcp.api.base import ESPNAPIClient
from espn_nfl_mcp.utils import validate_team_id, build_url


class ScheduleAPI:
    """ESPN schedule API client."""
    
    def __init__(self, api_client: ESPNAPIClient):
        """
        Initialize schedule API client.
        
        Args:
            api_client: ESPN API client instance
        """
        self.api_client = api_client
    
    async def get_schedule(
        self,
        team_id: Optional[str] = None,
        season: Optional[int] = None,
        season_type: Optional[int] = None,
    ) -> Dict[str, Any]:
        """
        Get NFL team schedule or league-wide schedule.
        
        Args:
            team_id: ESPN team ID (optional, if not provided returns all teams)
            season: NFL season year (default: current year)
            season_type: Season type (2=regular, 3=playoffs, default: 2)
        
        Returns:
            Schedule response dictionary
        
        Raises:
            ESPNAPIError: If API request fails
            ValueError: If parameters are invalid
        """
        # Build query parameters
        params: Dict[str, Any] = {}
        
        if season is not None:
            params["season"] = season
        
        if season_type is not None:
            if season_type not in [2, 3]:
                raise ValueError("Season type must be 2 (regular) or 3 (playoffs)")
            params["seasontype"] = season_type
        
        # Build URL
        if team_id:
            if not validate_team_id(team_id):
                raise ValueError(f"Invalid team_id format: {team_id}")
            url = build_url("site", f"/apis/site/v2/sports/football/nfl/teams/{team_id}/schedule")
        else:
            # League-wide schedule - use scoreboard endpoint for all weeks
            # This is a simplification; full league schedule might require aggregation
            url = build_url("site", "/apis/site/v2/sports/football/nfl/scoreboard")
            # Add season params if provided
            if season:
                params["dates"] = f"{season}0901"  # Start of season
        
        # Make API request
        return await self.api_client.get(url, params=params)
    
    def extract_schedule(
        self, response: Dict[str, Any], team_id: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Extract schedule from API response.
        
        Args:
            response: Raw API response
            team_id: ESPN team ID (optional)
        
        Returns:
            Schedule data dictionary
        """
        schedule_data = {
            "team_id": team_id,
            "team_name": None,
            "season": None,
            "season_type": None,
            "schedule": [],
        }
        
        # Extract team info if available
        team_info = response.get("team", {})
        if team_info:
            schedule_data["team_name"] = team_info.get("displayName", "")
        
        # Extract events (games)
        events = response.get("events", [])
        
        # If no events, try alternate structure
        if not events:
            # Try schedule-specific structure
            events = response.get("schedule", [])
        
        for event in events:
            competition = event.get("competitions", [{}])[0]
            competitors = competition.get("competitors", [])
            
            if len(competitors) < 2:
                continue
            
            # Extract teams
            home_team = None
            away_team = None
            opponent_id = None
            opponent_name = None
            home_away = None
            
            for competitor in competitors:
                competitor_team = competitor.get("team", {})
                comp_team_id = competitor_team.get("id")
                comp_home_away = competitor.get("homeAway")
                
                if comp_home_away == "home":
                    home_team = competitor_team.get("displayName", "")
                elif comp_home_away == "away":
                    away_team = competitor_team.get("displayName", "")
                
                # Determine opponent if team_id is provided
                if team_id and comp_team_id != team_id:
                    opponent_id = comp_team_id
                    opponent_name = competitor_team.get("displayName", "")
                    home_away = "away" if comp_home_away == "home" else "home"
                elif not team_id:
                    # Track home/away for reference
                    if comp_home_away == "home":
                        home_team = competitor_team.get("displayName", "")
                    else:
                        away_team = competitor_team.get("displayName", "")
            
            # Extract status
            status = competition.get("status", {})
            status_type = status.get("type", {})
            status_name = status_type.get("name", "") if status_type else ""
            
            # Extract scores
            home_score = None
            away_score = None
            result = None
            
            for competitor in competitors:
                score = competitor.get("score")
                try:
                    if score is not None:
                        # Handle both string and numeric scores
                        score_int = int(float(str(score))) if score else None
                    else:
                        score_int = None
                except (ValueError, TypeError):
                    score_int = None
                
                if competitor.get("homeAway") == "home":
                    home_score = score_int
                elif competitor.get("homeAway") == "away":
                    away_score = score_int
            
            # Determine result (W/L/T) if game is complete and team_id is provided
            if team_id and status_name == "STATUS_FINAL" and home_score is not None and away_score is not None:
                if home_away == "home":
                    if home_score > away_score:
                        result = "W"
                    elif away_score > home_score:
                        result = "L"
                    else:
                        result = "T"
                else:  # away
                    if away_score > home_score:
                        result = "W"
                    elif home_score > away_score:
                        result = "L"
                    else:
                        result = "T"
            
            # Format score
            score_str = None
            if home_score is not None and away_score is not None:
                score_str = f"{away_score}-{home_score}"  # Away-Home format
            
            # Extract week
            week = event.get("week", {}).get("number") if isinstance(event.get("week"), dict) else event.get("week")
            
            game_data = {
                "event_id": event.get("id", ""),
                "date": competition.get("date", ""),
                "week": week,
                "opponent": opponent_name or (away_team if not team_id else None),
                "opponent_id": opponent_id,
                "home_away": home_away,
                "home_team": home_team,
                "away_team": away_team,
                "status": status_name,
                "result": result,
                "score": score_str,
            }
            
            schedule_data["schedule"].append(game_data)
        
        # Extract season info
        if events:
            first_event = events[0]
            if "season" in first_event:
                schedule_data["season"] = first_event["season"].get("year")
                schedule_data["season_type"] = first_event["season"].get("type")
        
        return schedule_data

