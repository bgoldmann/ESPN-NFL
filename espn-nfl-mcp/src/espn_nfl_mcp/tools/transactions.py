"""ESPN transactions MCP tool."""

import json
from typing import Any, Dict, Optional
from mcp.types import Tool, TextContent

from espn_nfl_mcp.api.transactions import TransactionsAPI
from espn_nfl_mcp.schemas.transactions import TransactionsResponse
from espn_nfl_mcp.cache import CacheManager
from espn_nfl_mcp.utils import validate_team_id


class TransactionsTool:
    """ESPN transactions MCP tool."""
    
    def __init__(
        self, transactions_api: TransactionsAPI, cache_manager: CacheManager
    ):
        """
        Initialize transactions tool.
        
        Args:
            transactions_api: Transactions API client instance
            cache_manager: Cache manager instance
        """
        self.transactions_api = transactions_api
        self.cache_manager = cache_manager
    
    def get_tool_definition(self) -> Tool:
        """
        Get MCP tool definition.
        
        Returns:
            Tool definition
        """
        return Tool(
            name="espn_transactions",
            description="Get NFL player transactions (trades, signings, releases, waivers)",
            inputSchema={
                "type": "object",
                "properties": {
                    "team_id": {
                        "type": "string",
                        "description": "ESPN team ID (optional, if not provided returns all teams)",
                    },
                    "limit": {
                        "type": "integer",
                        "description": "Number of transactions to return",
                        "default": 50,
                        "minimum": 1,
                        "maximum": 200,
                    },
                },
            },
        )
    
    async def handle(self, arguments: Dict[str, Any]) -> list[TextContent]:
        """
        Handle tool call.
        
        Args:
            arguments: Tool arguments
        
        Returns:
            Tool response content
        """
        # Extract parameters
        team_id = arguments.get("team_id")
        limit = arguments.get("limit", 50)
        
        # Validate team_id if provided
        if team_id and not validate_team_id(team_id):
            error_response = {"error": f"Invalid team_id format: {team_id}"}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
        
        # Build cache key
        cache_key_parts = ["transactions"]
        if team_id:
            cache_key_parts.append(team_id)
        cache_key_parts.append(str(limit))
        cache_key = ":".join(cache_key_parts)
        
        # Use live cache (transactions update frequently)
        cache_type = "live"
        
        # Check cache first
        cached_response = self.cache_manager.get(cache_key, cache_type=cache_type)
        if cached_response:
            return [TextContent(type="text", text=json.dumps(cached_response, indent=2))]
        
        try:
            # Get transactions from API
            raw_response = await self.transactions_api.get_transactions(
                team_id=team_id, limit=limit
            )
            
            # Extract transactions
            transactions_data = self.transactions_api.extract_transactions(raw_response)
            
            # Validate response with Pydantic
            transactions_response = TransactionsResponse(**transactions_data)
            
            # Convert to dict for JSON serialization
            response_dict = transactions_response.model_dump()
            
            # Cache response
            self.cache_manager.set(cache_key, response_dict, cache_type=cache_type)
            
            return [TextContent(type="text", text=json.dumps(response_dict, indent=2))]
        
        except Exception as e:
            # Return error response
            error_response = {
                "error": str(e),
                "team_id": team_id,
                "limit": limit,
                "transactions": [],
            }
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]

