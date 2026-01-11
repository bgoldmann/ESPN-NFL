"""ESPN transactions API client."""

from typing import Optional, Dict, Any, List
from espn_nfl_mcp.api.base import ESPNAPIClient
from espn_nfl_mcp.utils import validate_team_id, build_url


class TransactionsAPI:
    """ESPN transactions API client."""
    
    def __init__(self, api_client: ESPNAPIClient):
        """
        Initialize transactions API client.
        
        Args:
            api_client: ESPN API client instance
        """
        self.api_client = api_client
        self.base_url = build_url("site", "/apis/site/v2/sports/football/nfl/transactions")
    
    async def get_transactions(
        self, team_id: Optional[str] = None, limit: Optional[int] = None
    ) -> Dict[str, Any]:
        """
        Get NFL player transactions.
        
        Args:
            team_id: ESPN team ID (optional, filters by team)
            limit: Number of transactions to return (default: API default, usually 50)
        
        Returns:
            Transactions response dictionary
        
        Raises:
            ESPNAPIError: If API request fails
            ValueError: If team_id format is invalid
        """
        # Build query parameters
        params: Dict[str, Any] = {}
        
        if team_id:
            if not validate_team_id(team_id):
                raise ValueError(f"Invalid team_id format: {team_id}")
            params["team"] = team_id
        
        if limit is not None:
            if limit < 1 or limit > 200:
                raise ValueError("Limit must be between 1 and 200")
            params["limit"] = limit
        
        # Make API request
        return await self.api_client.get(self.base_url, params=params)
    
    def extract_transactions(self, response: Dict[str, Any]) -> Dict[str, Any]:
        """
        Extract transactions from API response.
        
        Args:
            response: Raw API response
        
        Returns:
            Transactions data dictionary
        """
        transactions_list = []
        
        # Extract transactions from response
        items = response.get("transactions", response.get("items", []))
        
        for item in items:
            # Extract transaction information
            transaction_id = item.get("id", item.get("transactionId", ""))
            transaction_type = item.get("type", item.get("transactionType", ""))
            date = item.get("date", item.get("transactionDate", ""))
            description = item.get("description", item.get("text", ""))
            
            # Extract player information
            player = item.get("player", item.get("athlete", {}))
            player_id = player.get("id", "")
            player_name = player.get("displayName", "")
            position = player.get("position", {}).get("abbreviation", "")
            
            # Extract teams involved
            from_team = item.get("fromTeam", {})
            to_team = item.get("toTeam", {})
            
            from_team_id = from_team.get("id", "")
            from_team_name = from_team.get("displayName", "")
            to_team_id = to_team.get("id", "")
            to_team_name = to_team.get("displayName", "")
            
            transactions_list.append({
                "transaction_id": transaction_id,
                "type": transaction_type,
                "date": date,
                "description": description,
                "player_id": player_id,
                "player_name": player_name,
                "position": position,
                "from_team_id": from_team_id,
                "from_team_name": from_team_name,
                "to_team_id": to_team_id,
                "to_team_name": to_team_name,
            })
        
        return {
            "count": len(transactions_list),
            "transactions": transactions_list,
        }

