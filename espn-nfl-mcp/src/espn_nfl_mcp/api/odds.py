"""ESPN odds API client."""

from typing import Optional, Dict, Any, List
from espn_nfl_mcp.api.base import ESPNAPIClient
from espn_nfl_mcp.utils import validate_event_id, build_url


class OddsAPI:
    """ESPN odds API client."""
    
    def __init__(self, api_client: ESPNAPIClient):
        """
        Initialize odds API client.
        
        Args:
            api_client: ESPN API client instance
        """
        self.api_client = api_client
    
    async def list_providers(self, event_id: str) -> List[str]:
        """
        List available odds providers for a specific event.
        
        Args:
            event_id: ESPN event ID
        
        Returns:
            List of provider IDs
        
        Raises:
            ESPNAPIError: If API request fails
            ValueError: If event_id format is invalid
        """
        # Validate event ID
        if not validate_event_id(event_id):
            raise ValueError(f"Invalid event_id format: {event_id}")
        
        # Build URL
        url = build_url(
            "sports_core",
            f"/v2/sports/football/leagues/nfl/events/{event_id}/competitions/{event_id}/odds"
        )
        
        # Make API request
        response = await self.api_client.get(url)
        
        # Extract provider IDs from $ref URLs
        providers = []
        items = response.get("items", [])
        
        for item in items:
            ref_url = item.get("$ref", "")
            # Extract provider ID from URL: .../odds/{provider_id}?...
            if "/odds/" in ref_url:
                parts = ref_url.split("/odds/")
                if len(parts) > 1:
                    provider_part = parts[1].split("?")[0]
                    if provider_part.isdigit():
                        providers.append(provider_part)
        
        return providers
    
    async def get_odds(
        self, event_id: str, provider_id: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Get NFL game odds for a specific event.
        
        Args:
            event_id: ESPN event ID
            provider_id: Betting provider ID (optional, defaults to first available)
        
        Returns:
            Odds response dictionary
        
        Raises:
            ESPNAPIError: If API request fails
            ValueError: If event_id format is invalid
        """
        # Validate event ID
        if not validate_event_id(event_id):
            raise ValueError(f"Invalid event_id format: {event_id}")
        
        # If no provider_id specified, get first available provider
        if not provider_id:
            providers = await self.list_providers(event_id)
            if not providers:
                raise ValueError(f"No odds providers available for event {event_id}")
            provider_id = providers[0]
        
        # Build URL
        url = build_url(
            "sports_core",
            f"/v2/sports/football/leagues/nfl/events/{event_id}/competitions/{event_id}/odds/{provider_id}"
        )
        
        # Make API request with query parameters
        params = {"lang": "en", "region": "us"}
        return await self.api_client.get(url, params=params)
    
    def extract_odds(self, response: Dict[str, Any], event_id: str) -> Dict[str, Any]:
        """
        Extract odds from API response.
        
        Args:
            response: Raw API response
            event_id: ESPN event ID
        
        Returns:
            Odds data dictionary
        """
        provider = response.get("provider", {})
        provider_id = provider.get("id", "")
        provider_name = provider.get("name", "")
        
        # Extract spread and over/under
        spread = response.get("spread")
        over_under = response.get("overUnder")
        details = response.get("details", "")
        
        # Extract away team odds
        away_odds = response.get("awayTeamOdds", {})
        away_team_id = away_odds.get("teamId", "")
        
        # Extract home team odds
        home_odds = response.get("homeTeamOdds", {})
        home_team_id = home_odds.get("teamId", "")
        
        # Extract current odds (ensure dict)
        away_current = away_odds.get("current", {}) if isinstance(away_odds.get("current"), dict) else {}
        home_current = home_odds.get("current", {}) if isinstance(home_odds.get("current"), dict) else {}
        
        # Extract opening odds (ensure dict)
        away_open = away_odds.get("open", {}) if isinstance(away_odds.get("open"), dict) else {}
        home_open = home_odds.get("open", {}) if isinstance(home_odds.get("open"), dict) else {}
        
        # Extract closing odds (if available) (ensure dict)
        away_close = away_odds.get("close", {}) if isinstance(away_odds.get("close"), dict) else {}
        home_close = home_odds.get("close", {}) if isinstance(home_odds.get("close"), dict) else {}
        
        # Helper function to safely get moneyline
        def safe_get_moneyline(odds_dict: Dict[str, Any]) -> Optional[int]:
            """Safely extract moneyline from odds dict."""
            moneyline = odds_dict.get("moneyLine")
            if moneyline is None:
                return None
            try:
                return int(float(str(moneyline)))
            except (ValueError, TypeError):
                return None
        
        # Helper function to safely get float value
        def safe_get_float(odds_dict: Dict[str, Any], key: str) -> Optional[float]:
            """Safely extract float value from odds dict."""
            value = odds_dict.get(key)
            if value is None:
                return None
            try:
                return float(str(value))
            except (ValueError, TypeError):
                return None
        
        # Helper function to safely get int value
        def safe_get_int(odds_dict: Dict[str, Any], key: str) -> Optional[int]:
            """Safely extract int value from odds dict."""
            value = odds_dict.get(key)
            if value is None:
                return None
            try:
                return int(float(str(value)))
            except (ValueError, TypeError):
                return None
        
        # Build odds data with safe extraction
        odds_data = {
            "event_id": event_id,
            "provider": {
                "id": provider_id or "",
                "name": provider_name or "",
            },
            "details": details or "",
            "spread": safe_get_float({"spread": spread}, "spread") if spread is not None else None,
            "over_under": safe_get_float({"over_under": over_under}, "over_under") if over_under is not None else None,
            "away_team": {
                "team_id": away_team_id or "",
                "is_favorite": away_odds.get("favorite", False) if isinstance(away_odds, dict) else False,
                "is_underdog": away_odds.get("underdog", False) if isinstance(away_odds, dict) else False,
                "current": {
                    "moneyline": safe_get_moneyline(away_current),
                    "spread": safe_get_float(away_current, "spread"),
                    "spread_odds": safe_get_int(away_current, "spreadOdds"),
                    "over_under_odds": safe_get_int(away_current, "overUnderOdds"),
                },
                "opening": {
                    "moneyline": safe_get_moneyline(away_open),
                    "spread": safe_get_float(away_open, "spread"),
                    "spread_odds": safe_get_int(away_open, "spreadOdds"),
                    "over_under_odds": safe_get_int(away_open, "overUnderOdds"),
                },
            },
            "home_team": {
                "team_id": home_team_id or "",
                "is_favorite": home_odds.get("favorite", False) if isinstance(home_odds, dict) else False,
                "is_underdog": home_odds.get("underdog", False) if isinstance(home_odds, dict) else False,
                "current": {
                    "moneyline": safe_get_moneyline(home_current),
                    "spread": safe_get_float(home_current, "spread"),
                    "spread_odds": safe_get_int(home_current, "spreadOdds"),
                    "over_under_odds": safe_get_int(home_current, "overUnderOdds"),
                },
                "opening": {
                    "moneyline": safe_get_moneyline(home_open),
                    "spread": safe_get_float(home_open, "spread"),
                    "spread_odds": safe_get_int(home_open, "spreadOdds"),
                    "over_under_odds": safe_get_int(home_open, "overUnderOdds"),
                },
            },
        }
        
        # Add closing odds if available
        if away_close and home_close:
            odds_data["away_team"]["closing"] = {
                "moneyline": safe_get_moneyline(away_close),
                "spread": safe_get_float(away_close, "spread"),
                "spread_odds": safe_get_int(away_close, "spreadOdds"),
                "over_under_odds": safe_get_int(away_close, "overUnderOdds"),
            }
            odds_data["home_team"]["closing"] = {
                "moneyline": safe_get_moneyline(home_close),
                "spread": safe_get_float(home_close, "spread"),
                "spread_odds": safe_get_int(home_close, "spreadOdds"),
                "over_under_odds": safe_get_int(home_close, "overUnderOdds"),
            }
        
        # Calculate implied probabilities from moneyline
        away_moneyline = odds_data["away_team"]["current"]["moneyline"]
        home_moneyline = odds_data["home_team"]["current"]["moneyline"]
        
        if away_moneyline is not None:
            odds_data["away_team"]["implied_probability"] = self._calculate_implied_probability(away_moneyline)
        
        if home_moneyline is not None:
            odds_data["home_team"]["implied_probability"] = self._calculate_implied_probability(home_moneyline)
        
        return odds_data
    
    @staticmethod
    def _calculate_implied_probability(moneyline: int) -> float:
        """
        Calculate implied probability from American odds.
        
        Args:
            moneyline: American odds (positive or negative)
        
        Returns:
            Implied probability (0-1)
        """
        if moneyline is None:
            return 0.0
        
        try:
            moneyline_int = int(float(str(moneyline)))
        except (ValueError, TypeError):
            return 0.0
        
        if moneyline_int > 0:
            # Positive odds: probability = 100 / (odds + 100)
            return 100 / (moneyline_int + 100)
        else:
            # Negative odds: probability = |odds| / (|odds| + 100)
            return abs(moneyline_int) / (abs(moneyline_int) + 100)
    
    @staticmethod
    def american_to_decimal(american_odds: int) -> float:
        """
        Convert American odds to decimal odds.
        
        Args:
            american_odds: American odds (positive or negative)
        
        Returns:
            Decimal odds
        """
        if american_odds is None:
            return 1.0
        
        try:
            odds_int = int(float(str(american_odds)))
        except (ValueError, TypeError):
            return 1.0
        
        if odds_int > 0:
            # Positive: (odds/100) + 1
            return (odds_int / 100) + 1
        else:
            # Negative: (100/|odds|) + 1
            return (100 / abs(odds_int)) + 1
    
    @staticmethod
    def decimal_to_american(decimal_odds: float) -> int:
        """
        Convert decimal odds to American odds.
        
        Args:
            decimal_odds: Decimal odds
        
        Returns:
            American odds
        """
        if decimal_odds >= 2.0:
            # Underdog: (decimal - 1) * 100
            return int((decimal_odds - 1) * 100)
        else:
            # Favorite: -100 / (decimal - 1)
            return int(-100 / (decimal_odds - 1))

