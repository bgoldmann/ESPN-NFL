"""ESPN matchup history API client."""

from typing import Optional, Dict, Any, List
from espn_nfl_mcp.api.base import ESPNAPIClient
from espn_nfl_mcp.api.schedule import ScheduleAPI
from espn_nfl_mcp.utils import validate_team_id


class MatchupHistoryAPI:
    """ESPN matchup history API client."""
    
    def __init__(self, api_client: ESPNAPIClient):
        """
        Initialize matchup history API client.
        
        Args:
            api_client: ESPN API client instance
        """
        self.api_client = api_client
        self.schedule_api = ScheduleAPI(api_client)  # Matchup history from schedules
    
    async def get_matchup_history(
        self, team_id_1: str, team_id_2: str, limit: Optional[int] = None
    ) -> Dict[str, Any]:
        """
        Get historical matchup data between two NFL teams.
        
        Args:
            team_id_1: First team ID
            team_id_2: Second team ID
            limit: Number of recent matchups to return (default: 10)
        
        Returns:
            Matchup history response dictionary
        
        Raises:
            ESPNAPIError: If API request fails
            ValueError: If team_id formats are invalid
        """
        # Validate team IDs
        if not validate_team_id(team_id_1):
            raise ValueError(f"Invalid team_id_1 format: {team_id_1}")
        if not validate_team_id(team_id_2):
            raise ValueError(f"Invalid team_id_2 format: {team_id_2}")
        
        # Get schedules for both teams
        # Matchup history is extracted by comparing schedules
        schedule_1_response = await self.schedule_api.get_schedule(team_id=team_id_1)
        schedule_2_response = await self.schedule_api.get_schedule(team_id=team_id_2)
        
        return {
            "team_1_schedule": schedule_1_response,
            "team_2_schedule": schedule_2_response,
            "team_id_1": team_id_1,
            "team_id_2": team_id_2,
        }
    
    def extract_matchup_history(
        self, response: Dict[str, Any], team_id_1: str, team_id_2: str, limit: Optional[int] = None
    ) -> Dict[str, Any]:
        """
        Extract matchup history from schedule responses.
        
        Args:
            response: Raw API response (containing both team schedules)
            team_id_1: First team ID
            team_id_2: Second team ID
            limit: Number of recent matchups to return (default: 10)
        
        Returns:
            Matchup history data dictionary
        """
        if limit is None:
            limit = 10
        
        # Extract schedules
        schedule_1 = response.get("team_1_schedule", {})
        schedule_2 = response.get("team_2_schedule", {})
        
        # Extract events from both schedules
        events_1 = schedule_1.get("events", [])
        events_2 = schedule_2.get("events", [])
        
        # Find common games (matchups)
        matchups = []
        
        # Create set of event IDs from team 2's schedule
        team_2_event_ids = {event.get("id") for event in events_2 if event.get("id")}
        
        # Find common events in team 1's schedule
        for event_1 in events_1:
            event_id = event_1.get("id")
            if not event_id or event_id not in team_2_event_ids:
                continue
            
            # Found a matchup - extract game data
            competition = event_1.get("competitions", [{}])[0]
            competitors = competition.get("competitors", [])
            
            # Extract teams and scores
            home_team = None
            away_team = None
            home_score = None
            away_score = None
            
            for competitor in competitors:
                comp_team = competitor.get("team", {})
                comp_team_id = comp_team.get("id", "")
                
                if comp_team_id == team_id_1 or comp_team_id == team_id_2:
                    score = competitor.get("score")
                    if competitor.get("homeAway") == "home":
                        home_team = comp_team.get("displayName", "")
                        home_score = int(score) if score else None
                    else:
                        away_team = comp_team.get("displayName", "")
                        away_score = int(score) if score else None
            
            # Extract status
            status = competition.get("status", {})
            status_type = status.get("type", {})
            status_name = status_type.get("name", "") if status_type else ""
            
            # Determine winner
            winner = None
            if status_name == "STATUS_FINAL" and home_score is not None and away_score is not None:
                if home_score > away_score:
                    winner = home_team
                elif away_score > home_score:
                    winner = away_team
            
            matchups.append({
                "event_id": event_id,
                "date": competition.get("date", ""),
                "home_team": home_team,
                "away_team": away_team,
                "home_score": home_score,
                "away_score": away_score,
                "winner": winner,
                "status": status_name,
            })
        
        # Sort by date (most recent first) and limit
        matchups.sort(key=lambda x: x["date"], reverse=True)
        matchups = matchups[:limit]
        
        # Calculate head-to-head record
        team_1_wins = 0
        team_2_wins = 0
        ties = 0
        
        team_1_name = None
        team_2_name = None
        
        for matchup in matchups:
            if not matchup.get("winner"):
                continue
            
            winner = matchup["winner"]
            if not team_1_name:
                team_1_name = matchup["home_team"] if matchup["home_team"] else matchup["away_team"]
            if not team_2_name:
                team_2_name = matchup["away_team"] if matchup["away_team"] else matchup["home_team"]
            
            if winner == team_1_name:
                team_1_wins += 1
            elif winner == team_2_name:
                team_2_wins += 1
            else:
                ties += 1
        
        # Determine team names from matchups or schedules
        if not team_1_name:
            team_1_info = schedule_1.get("team", {})
            team_1_name = team_1_info.get("displayName", "")
        
        if not team_2_name:
            team_2_info = schedule_2.get("team", {})
            team_2_name = team_2_info.get("displayName", "")
        
        return {
            "team_id_1": team_id_1,
            "team_name_1": team_1_name,
            "team_id_2": team_id_2,
            "team_name_2": team_2_name,
            "head_to_head": {
                "team_1_wins": team_1_wins,
                "team_2_wins": team_2_wins,
                "ties": ties,
            },
            "total_games": len(matchups),
            "matchups": matchups,
        }

