"""Tests for summary tool."""

import json
import pytest
from unittest.mock import AsyncMock

from espn_nfl_mcp.api.summary import SummaryAPI
from espn_nfl_mcp.tools.summary import SummaryTool
from espn_nfl_mcp.cache import CacheManager


@pytest.fixture
def mock_api_client():
    """Fixture for mocked API client."""
    return AsyncMock()


@pytest.fixture
def summary_api(mock_api_client):
    """Fixture for summary API."""
    return SummaryAPI(mock_api_client)


@pytest.fixture
def cache_manager():
    """Fixture for cache manager."""
    return CacheManager(max_size=100)


@pytest.fixture
def summary_tool(summary_api, cache_manager):
    """Fixture for summary tool."""
    return SummaryTool(summary_api, cache_manager)


@pytest.mark.asyncio
async def test_get_summary(summary_api, mock_api_client):
    """Test getting game summary."""
    # Mock API response
    mock_response = {
        "header": {
            "competitions": [{
                "id": "401220339",
                "date": "2025-09-07T17:00:00Z",
                "attendance": 71008,
                "venue": {
                    "id": "4246",
                    "fullName": "M&T Bank Stadium",
                    "address": {"city": "Baltimore", "state": "MD"},
                },
                "competitors": [
                    {
                        "id": "12",
                        "homeAway": "away",
                        "score": "17",
                        "team": {"id": "12", "displayName": "KC"},
                    },
                    {
                        "id": "33",
                        "homeAway": "home",
                        "score": "21",
                        "team": {"id": "33", "displayName": "BAL"},
                    },
                ],
            }],
        },
        "gameInfo": {
            "weather": {
                "displayName": "Sunny",
                "temperature": 78,
                "windSpeed": 5,
                "windDirection": "NE",
            },
        },
        "boxscore": {
            "teams": [],
            "players": [],
        },
    }
    
    mock_api_client.get.return_value = mock_response
    
    # Test
    result = await summary_api.get_summary("401220339")
    
    assert result == mock_response
    mock_api_client.get.assert_called_once()


@pytest.mark.asyncio
async def test_extract_weather(summary_api):
    """Test extracting weather from summary response."""
    mock_response = {
        "gameInfo": {
            "weather": {
                "displayName": "Sunny",
                "temperature": 78,
                "windSpeed": 5,
                "windDirection": "NE",
            },
        },
    }
    
    weather = summary_api.extract_weather(mock_response)
    
    assert weather is not None
    assert weather["display_name"] == "Sunny"
    assert weather["temperature"] == 78


@pytest.mark.asyncio
async def test_summary_tool_handle(summary_tool, summary_api, mock_api_client):
    """Test summary tool handle method."""
    # Mock API response
    mock_response = {
        "header": {
            "competitions": [{
                "competitors": [
                    {"id": "12", "homeAway": "away", "score": "17"},
                    {"id": "33", "homeAway": "home", "score": "21"},
                ],
            }],
        },
        "gameInfo": {},
        "boxscore": {"teams": [], "players": []},
    }
    
    mock_api_client.get.return_value = mock_response
    
    # Test
    arguments = {"event_id": "401220339"}
    result = await summary_tool.handle(arguments)
    
    assert len(result) == 1
    assert result[0].type == "text"
    
    # Parse JSON response
    response_data = json.loads(result[0].text)
    assert "event_id" in response_data


def test_summary_tool_definition(summary_tool):
    """Test summary tool definition."""
    tool_def = summary_tool.get_tool_definition()
    
    assert tool_def.name == "espn_summary"
    assert tool_def.description is not None
    assert tool_def.inputSchema is not None

