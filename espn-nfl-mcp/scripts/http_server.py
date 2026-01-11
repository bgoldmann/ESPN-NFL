#!/usr/bin/env python3
"""HTTP server for ESPN NFL MCP Server (alternative to stdio mode)."""

import asyncio
import sys
from pathlib import Path

# Add src to path
src_path = Path(__file__).parent.parent / "src"
sys.path.insert(0, str(src_path))

from espn_nfl_mcp.server import app
from mcp.server import Server
import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Dict, Any, List


# Create FastAPI wrapper
fastapi_app = FastAPI(
    title="ESPN NFL MCP Server",
    description="Model Context Protocol server for ESPN NFL data",
    version="2.0.0",
)


class ToolCallRequest(BaseModel):
    """Tool call request model."""
    name: str
    arguments: Dict[str, Any]


@fastapi_app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "espn-nfl-mcp"}


@fastapi_app.get("/tools")
async def list_tools():
    """List all available tools."""
    try:
        # Import tool instances directly from server
        from espn_nfl_mcp.server import (
            scoreboard_tool, summary_tool, standings_tool, team_tool,
            roster_tool, schedule_tool, boxscore_tool, odds_tool,
            weather_tool, news_tool, play_by_play_tool, injuries_tool,
            highlights_tool, player_stats_tool, team_stats_tool,
            depth_chart_tool, transactions_tool, player_search_tool,
            draft_tool, venue_tool, matchup_history_tool, game_summary_tool,
            win_probabilities_tool, predictor_tool, ats_record_tool,
            odds_history_tool, futures_tool, odds_records_tool,
            power_index_tool, head_to_head_odds_tool, team_odds_performance_tool,
        )
        
        # Get tool definitions
        tools = [
            scoreboard_tool.get_tool_definition(),
            summary_tool.get_tool_definition(),
            standings_tool.get_tool_definition(),
            team_tool.get_tool_definition(),
            roster_tool.get_tool_definition(),
            schedule_tool.get_tool_definition(),
            boxscore_tool.get_tool_definition(),
            odds_tool.get_tool_definition(),
            weather_tool.get_tool_definition(),
            news_tool.get_tool_definition(),
            play_by_play_tool.get_tool_definition(),
            injuries_tool.get_tool_definition(),
            highlights_tool.get_tool_definition(),
            player_stats_tool.get_tool_definition(),
            team_stats_tool.get_tool_definition(),
            depth_chart_tool.get_tool_definition(),
            transactions_tool.get_tool_definition(),
            player_search_tool.get_tool_definition(),
            draft_tool.get_tool_definition(),
            venue_tool.get_tool_definition(),
            matchup_history_tool.get_tool_definition(),
            game_summary_tool.get_tool_definition(),
            win_probabilities_tool.get_tool_definition(),
            predictor_tool.get_tool_definition(),
            ats_record_tool.get_tool_definition(),
            odds_history_tool.get_tool_definition(),
            futures_tool.get_tool_definition(),
            odds_records_tool.get_tool_definition(),
            power_index_tool.get_tool_definition(),
            head_to_head_odds_tool.get_tool_definition(),
            team_odds_performance_tool.get_tool_definition(),
        ]
        
        return {
            "count": len(tools),
            "tools": [
                {
                    "name": tool.name,
                    "description": tool.description,
                    "inputSchema": tool.inputSchema,
                }
                for tool in tools
            ]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@fastapi_app.post("/tools/call")
async def call_tool(request: ToolCallRequest):
    """Call a tool by name with arguments."""
    try:
        # Call the tool handler directly from server
        from espn_nfl_mcp.server import tool_handlers
        
        if request.name not in tool_handlers:
            raise HTTPException(status_code=404, detail=f"Tool not found: {request.name}")
        
        handler = tool_handlers[request.name]
        result = await handler(request.arguments)
        
        # Convert TextContent to dict
        response_data = []
        for content in result:
            if hasattr(content, "text"):
                response_data.append({
                    "type": content.type,
                    "text": content.text,
                })
        
        return {
            "tool": request.name,
            "arguments": request.arguments,
            "result": response_data,
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@fastapi_app.get("/")
async def root():
    """Root endpoint with server information."""
    return {
        "service": "ESPN NFL MCP Server",
        "version": "2.0.0",
        "tools": 31,
        "endpoints": {
            "health": "/health",
            "list_tools": "/tools",
            "call_tool": "/tools/call",
        },
        "documentation": "/docs",
    }


def main():
    """Run the HTTP server."""
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    host = sys.argv[2] if len(sys.argv) > 2 else "0.0.0.0"
    
    uvicorn.run(
        fastapi_app,
        host=host,
        port=port,
        log_level="info",
    )


if __name__ == "__main__":
    main()

