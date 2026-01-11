"""ESPN news API client."""

from typing import Optional, Dict, Any, List
from espn_nfl_mcp.api.base import ESPNAPIClient
from espn_nfl_mcp.utils import build_url


class NewsAPI:
    """ESPN news API client."""
    
    def __init__(self, api_client: ESPNAPIClient):
        """
        Initialize news API client.
        
        Args:
            api_client: ESPN API client instance
        """
        self.api_client = api_client
        self.base_url = build_url("site", "/apis/site/v2/sports/football/nfl/news")
    
    async def get_news(
        self,
        limit: Optional[int] = None,
        team_id: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        Get NFL news articles.
        
        Args:
            limit: Number of articles to return (default: API default, usually 50)
            team_id: ESPN team ID (optional, filters news by team)
        
        Returns:
            News response dictionary
        
        Raises:
            ESPNAPIError: If API request fails
        """
        # Build query parameters
        params: Dict[str, Any] = {}
        
        if limit is not None:
            if limit < 1 or limit > 100:
                raise ValueError("Limit must be between 1 and 100")
            params["limit"] = limit
        
        if team_id:
            params["team"] = team_id
        
        # Make API request
        return await self.api_client.get(self.base_url, params=params)
    
    def extract_news(self, response: Dict[str, Any]) -> Dict[str, Any]:
        """
        Extract news from API response.
        
        Args:
            response: Raw API response
        
        Returns:
            News data dictionary
        """
        articles = []
        
        # Extract articles from response
        items = response.get("articles", response.get("items", []))
        
        for item in items:
            # Extract article information
            article_id = item.get("dataSourceIdentifier", item.get("id", ""))
            headline = item.get("headline", "")
            description = item.get("description", "")
            
            # Extract author
            byline = item.get("byline", "")
            author = byline if isinstance(byline, str) else byline.get("fullName", "")
            
            # Extract published date
            published = item.get("published", item.get("publishedDate", ""))
            
            # Extract images
            images = item.get("images", [])
            image_url = None
            if images:
                image_url = images[0].get("url")
            
            # Extract link
            links = item.get("links", {})
            web_link = links.get("web", {}).get("href", "")
            
            # Extract categories/tags
            categories = item.get("categories", [])
            tags = [cat.get("text", "") for cat in categories if cat.get("text")]
            
            # Extract teams if mentioned
            teams = item.get("relatedTeams", [])
            team_ids = []
            team_names = []
            
            for team_ref in teams:
                if isinstance(team_ref, dict):
                    team_id = team_ref.get("$ref", "").split("/")[-1] if "$ref" in team_ref else team_ref.get("id", "")
                    team_name = team_ref.get("displayName", "")
                else:
                    team_id = str(team_ref)
                    team_name = ""
                
                if team_id:
                    team_ids.append(team_id)
                if team_name:
                    team_names.append(team_name)
            
            articles.append({
                "article_id": article_id,
                "headline": headline,
                "description": description,
                "author": author,
                "published": published,
                "image_url": image_url,
                "link": web_link,
                "tags": tags,
                "team_ids": team_ids,
                "team_names": team_names,
            })
        
        return {
            "count": len(articles),
            "articles": articles,
        }

