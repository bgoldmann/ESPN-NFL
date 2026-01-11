"""Tests for scoreboard tool."""

import json
import pytest
from unittest.mock import AsyncMock, MagicMock

from espn_nfl_mcp.api.scoreboard import ScoreboardAPI
from espn_nfl_mcp.tools.scoreboard import ScoreboardTool
from espn_nfl_mcp.cache import CacheManager


@pytest.fixture
def mock_api_client():
    """Fixture for mocked API client."""
    return AsyncMock()


@pytest.fixture
def scoreboard_api(mock_api_client):
    """Fixture for scoreboard API."""
    return ScoreboardAPI(mock_api_client)


@pytest.fixture
def cache_manager():
    """Fixture for cache manager."""
    return CacheManager(max_size=100)


@pytest.fixture
def scoreboard_tool(scoreboard_api, cache_manager):
    """Fixture for scoreboard tool."""
    return ScoreboardTool(scoreboard_api, cache_manager)


@pytest.mark.asyncio
async def test_get_scoreboard_today(scoreboard_api, mock_api_client):
    """Test getting scoreboard for today."""
    # Mock API response
    mock_response = {
        "events": [
            {
                "id": "401220339",
                "name": "Kansas City Chiefs at Baltimore Ravens",
                "shortName": "KC @ BAL",
                "competitions": [{
                    "id": "401220339",
                    "date": "2025-09-07T17:00:00Z",
                    "competitors": [
                        {
                            "id": "12",
                            "homeAway": "away",
                            "score": "17",
                            "team": {
                                "id": "12",
                                "displayName": "Kansas City Chiefs",
                                "abbreviation": "KC"
                            }
                        },
                        {
                            "id": "33",
                            "homeAway": "home",
                            "score": "21",
                            "team": {
                                "id": "33",
                                "displayName": "Baltimore Ravens",
                                "abbreviation": "BAL"
                            }
                        }
                    ],
                    "status": {
                        "type": {
                            "name": "STATUS_FINAL",
                            "detail": "Final"
                        },
                        "clock": 0,
                        "period": 4
                    }
                }],
                "week": {"number": 1},
                "season": {"year": 2025, "type": 2}
            }
        ]
    }
    
    mock_api_client.get.return_value = mock_response
    
    # Test
    result = await scoreboard_api.get_scoreboard(date="today")
    
    assert result == mock_response
    mock_api_client.get.assert_called_once()


@pytest.mark.asyncio
async def test_extract_games(scoreboard_api):
    """Test extracting games from scoreboard response."""
    mock_response = {
        "events": [
            {
                "id": "401220339",
                "name": "Kansas City Chiefs at Baltimore Ravens",
                "shortName": "KC @ BAL",
                "competitions": [{
                    "id": "401220339",
                    "date": "2025-09-07T17:00:00Z",
                    "competitors": [
                        {
                            "id": "12",
                            "homeAway": "away",
                            "score": "17",
                            "team": {
                                "id": "12",
                                "displayName": "Kansas City Chiefs",
                                "abbreviation": "KC"
                            }
                        },
                        {
                            "id": "33",
                            "homeAway": "home",
                            "score": "21",
                            "team": {
                                "id": "33",
                                "displayName": "Baltimore Ravens",
                                "abbreviation": "BAL"
                            }
                        }
                    ],
                    "status": {
                        "type": {
                            "name": "STATUS_FINAL",
                            "detail": "Final"
                        },
                        "clock": 0,
                        "period": 4
                    }
                }],
                "week": {"number": 1},
                "season": {"year": 2025, "type": 2}
            }
        ]
    }
    
    games = scoreboard_api.extract_games(mock_response)
    
    assert len(games) == 1
    assert games[0]["event_id"] == "401220339"
    assert games[0]["home_team"]["name"] == "Baltimore Ravens"
    assert games[0]["away_team"]["name"] == "Kansas City Chiefs"
    assert games[0]["home_team"]["score"] == 21
    assert games[0]["away_team"]["score"] == 17


@pytest.mark.asyncio
async def test_scoreboard_tool_handle(scoreboard_tool, scoreboard_api, mock_api_client):
    """Test scoreboard tool handle method."""
    # Mock API response
    mock_response = {
        "events": [
            {
                "id": "401220339",
                "name": "Kansas City Chiefs at Baltimore Ravens",
                "competitions": [{
                    "competitors": [
                        {
                            "id": "12",
                            "homeAway": "away",
                            "score": "17",
                            "team": {"id": "12", "displayName": "KC", "abbreviation": "KC"}
                        },
                        {
                            "id": "33",
                            "homeAway": "home",
                            "score": "21",
                            "team": {"id": "33", "displayName": "BAL", "abbreviation": "BAL"}
                        }
                    ],
                    "status": {"type": {"name": "STATUS_FINAL", "detail": "Final"}}
                }]
            }
        ]
    }
    
    mock_api_client.get.return_value = mock_response
    
    # Test
    arguments = {"date": "today"}
    result = await scoreboard_tool.handle(arguments)
    
    assert len(result) == 1
    assert result[0].type == "text"
    
    # Parse JSON response
    response_data = json.loads(result[0].text)
    assert "date" in response_data
    assert "games" in response_data


def test_scoreboard_tool_definition(scoreboard_tool):
    """Test scoreboard tool definition."""
    tool_def = scoreboard_tool.get_tool_definition()
    
    assert tool_def.name == "espn_scoreboard"
    assert tool_def.description is not None
    assert tool_def.inputSchema is not None

