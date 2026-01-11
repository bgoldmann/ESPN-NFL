# ESPN NFL MCP Server - Implementation Plan

**Project Title:** ESPN NFL Model Context Protocol (MCP) Server  
**Version:** 2.0  
**Author:** Goldmann LLC Development Team  
**Date:** January 2025  
**Status:** 📋 Planning & Research Complete - Ready for Implementation  
**Repository:** `espn-nfl-mcp`  

---

## Executive Summary

This document outlines the comprehensive implementation plan for building the ESPN NFL MCP Server v2.0. The server will provide structured access to ESPN's NFL data through the Model Context Protocol, enabling AI-powered analysis, betting intelligence, and real-time game data access.

**Key Deliverables:**
- **22 MCP tools** for NFL data access (expanded from original 14)
- Unified API layer with caching and rate limiting
- Schema validation and error handling
- Production-ready deployment
- Additional data points: player stats, team stats, depth charts, transactions, draft info

**New Tools Added (Based on Deep Research):**
- `espn_player_stats` - Individual player statistics (season/game stats)
- `espn_team_stats` - Team performance statistics and rankings
- `espn_depth_chart` - Team depth charts (starters/backups)
- `espn_transactions` - Player transactions (trades, signings, releases)
- `espn_player_search` - Search for players by name
- `espn_draft` - NFL draft information
- `espn_venue` - Stadium/venue information
- `espn_matchup_history` - Historical matchup data between teams

**Timeline:** Extended from 7 weeks to 9 weeks to accommodate additional tools

---

## 1. Technology Stack

### 1.1 Core Technologies

**Programming Language:** Python 3.10+
- ✅ Strong ecosystem for HTTP requests
- ✅ Excellent JSON handling
- ✅ MCP SDK support
- ✅ Rich data validation libraries

**MCP Framework:**
- **SDK:** `@modelcontextprotocol/sdk-python` or `mcp` package
- **Protocol:** JSON-RPC 2.0
- **Transport:** stdio or HTTP

**HTTP Client:**
- **Library:** `httpx` or `requests`
- **Async Support:** `httpx` for async/await
- **Connection Pooling:** Built-in

**Data Validation:**
- **Library:** `pydantic` v2
- **Schema Validation:** Zod-like validation with Python
- **Type Safety:** Type hints with mypy

**Caching:**
- **Library:** `cachetools` or `diskcache`
- **Strategy:** LRU cache with TTL
- **Storage:** In-memory (primary), disk (fallback)

**Error Handling:**
- **Retry Logic:** `tenacity` or `backoff`
- **Rate Limiting:** Custom implementation
- **Logging:** `structlog` or `loguru`

### 1.2 Project Dependencies

```toml
[project]
name = "espn-nfl-mcp"
version = "2.0.0"
description = "ESPN NFL Model Context Protocol Server"
requires-python = ">=3.10"

dependencies = [
    "mcp>=0.1.0",
    "httpx>=0.25.0",
    "pydantic>=2.5.0",
    "cachetools>=5.3.0",
    "tenacity>=8.2.0",
    "structlog>=23.2.0",
    "python-dateutil>=2.8.0",
]
```

---

## 2. Project Structure

### 2.1 Directory Layout

```
espn-nfl-mcp/
├── src/
│   ├── espn_nfl_mcp/
│   │   ├── __init__.py
│   │   ├── server.py              # Main MCP server
│   │   ├── client.py              # ESPN API client
│   │   ├── cache.py               # Caching layer
│   │   ├── rate_limiter.py        # Rate limiting
│   │   ├── errors.py              # Custom exceptions
│   │   ├── utils.py               # Helper functions
│   │   │
│   │   ├── api/                   # API modules
│   │   │   ├── __init__.py
│   │   │   ├── base.py            # Base API client
│   │   │   ├── scoreboard.py      # Scoreboard endpoint
│   │   │   ├── odds.py            # Odds endpoint
│   │   │   ├── team.py            # Team endpoints
│   │   │   ├── roster.py          # Roster endpoint
│   │   │   ├── schedule.py        # Schedule endpoint
│   │   │   ├── standings.py       # Standings endpoint
│   │   │   ├── summary.py         # Summary endpoint
│   │   │   ├── boxscore.py        # Boxscore endpoint
│   │   │   ├── news.py            # News endpoint
│   │   │   ├── injuries.py        # Injuries endpoint
│   │   │   ├── highlights.py      # Highlights endpoint
│   │   │   ├── weather.py         # Weather extraction
│   │   │   ├── player_stats.py    # Player statistics endpoint (NEW)
│   │   │   ├── team_stats.py      # Team statistics endpoint (NEW)
│   │   │   ├── depth_chart.py     # Depth chart endpoint (NEW)
│   │   │   ├── transactions.py    # Transactions endpoint (NEW)
│   │   │   ├── player_search.py   # Player search (NEW)
│   │   │   ├── draft.py           # Draft information (NEW)
│   │   │   ├── venue.py           # Venue/stadium info (NEW)
│   │   │   └── matchup_history.py # Matchup history (NEW)
│   │   │
│   │   ├── schemas/               # Pydantic schemas
│   │   │   ├── __init__.py
│   │   │   ├── scoreboard.py
│   │   │   ├── odds.py
│   │   │   ├── team.py
│   │   │   ├── roster.py
│   │   │   ├── schedule.py
│   │   │   ├── standings.py
│   │   │   ├── summary.py
│   │   │   ├── boxscore.py
│   │   │   ├── news.py
│   │   │   ├── injuries.py
│   │   │   ├── highlights.py
│   │   │   ├── weather.py
│   │   │   ├── player_stats.py    # Player statistics schemas (NEW)
│   │   │   ├── team_stats.py      # Team statistics schemas (NEW)
│   │   │   ├── depth_chart.py     # Depth chart schemas (NEW)
│   │   │   ├── transactions.py    # Transactions schemas (NEW)
│   │   │   ├── player_search.py   # Player search schemas (NEW)
│   │   │   ├── draft.py           # Draft schemas (NEW)
│   │   │   ├── venue.py           # Venue schemas (NEW)
│   │   │   └── matchup_history.py # Matchup history schemas (NEW)
│   │   │
│   │   └── tools/                 # MCP tools
│   │       ├── __init__.py
│   │       ├── scoreboard.py
│   │       ├── odds.py
│   │       ├── team.py
│   │       ├── roster.py
│   │       ├── schedule.py
│   │       ├── standings.py
│   │       ├── summary.py
│   │       ├── boxscore.py
│   │       ├── news.py
│   │       ├── injuries.py
│   │       ├── highlights.py
│   │       ├── weather.py
│   │       ├── game_summary.py
│   │       ├── player_stats.py    # Player statistics tool (NEW)
│   │       ├── team_stats.py      # Team statistics tool (NEW)
│   │       ├── depth_chart.py     # Depth chart tool (NEW)
│   │       ├── transactions.py    # Transactions tool (NEW)
│   │       ├── player_search.py   # Player search tool (NEW)
│   │       ├── draft.py           # Draft tool (NEW)
│   │       ├── venue.py           # Venue tool (NEW)
│   │       └── matchup_history.py # Matchup history tool (NEW)
│   │
│   └── scripts/
│       ├── dev_server.py          # Development server
│       └── test_endpoints.py      # Test ESPN endpoints
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py                # Pytest fixtures
│   ├── test_client.py
│   ├── test_cache.py
│   ├── test_rate_limiter.py
│   ├── test_api/
│   │   ├── test_scoreboard.py
│   │   ├── test_odds.py
│   │   └── ...
│   └── test_tools/
│       ├── test_scoreboard_tool.py
│       └── ...
│
├── docs/
│   ├── api.md                     # API documentation
│   ├── schemas.md                 # Schema documentation
│   └── deployment.md              # Deployment guide
│
├── pyproject.toml                 # Project configuration
├── README.md                      # Project README
├── CHANGELOG.md                   # Version history
├── .env.example                   # Environment variables template
├── .gitignore
└── LICENSE
```

---

## 3. Architecture Overview

### 3.1 System Architecture

```
┌─────────────────────────────────────────────────────────┐
│                  MCP Client (Claude, etc.)              │
└────────────────────┬────────────────────────────────────┘
                     │
                     │ JSON-RPC 2.0
                     │
┌────────────────────▼────────────────────────────────────┐
│              ESPN NFL MCP Server                        │
│  ┌──────────────────────────────────────────────────┐  │
│  │              MCP Tool Router                     │  │
│  │  (espn_scoreboard, espn_odds, etc.)             │  │
│  └──────────┬───────────────────────┬───────────────┘  │
│             │                       │                   │
│  ┌──────────▼──────────┐  ┌────────▼──────────┐       │
│  │   Schema Validation │  │   Rate Limiter    │       │
│  │   (Pydantic)        │  │   (1 req/sec)     │       │
│  └──────────┬──────────┘  └────────┬──────────┘       │
│             │                       │                   │
│  ┌──────────▼───────────────────────▼──────────┐      │
│  │              Cache Layer                     │      │
│  │  (LRU: 30s live, 5min static, 1hr historical)│      │
│  └──────────┬───────────────────────────────────┘      │
│             │                                           │
│  ┌──────────▼───────────────────────────────────┐      │
│  │          ESPN API Client                      │      │
│  │  (httpx with retry + exponential backoff)     │      │
│  └──────────┬───────────────────────────────────┘      │
└─────────────┼──────────────────────────────────────────┘
              │
              │ HTTP GET
              │
┌─────────────▼─────────────────────────────────────────┐
│            ESPN Public APIs                           │
│  - site.api.espn.com                                 │
│  - sports.core.api.espn.com                          │
│  - site.web.api.espn.com                             │
└──────────────────────────────────────────────────────┘
```

### 3.2 Data Flow

1. **Request:** MCP client sends tool call request
2. **Validation:** Validate parameters with Pydantic schemas
3. **Rate Limiting:** Check rate limits per endpoint
4. **Cache Check:** Check cache for existing data
5. **API Call:** Make HTTP request to ESPN API (if not cached)
6. **Response Processing:** Parse and validate ESPN response
7. **Cache Storage:** Store response in cache with TTL
8. **Return:** Return normalized data to MCP client

### 3.3 Error Handling Flow

```
Error Occurred
    │
    ├─ ESPN API Error (429/403)
    │   ├─ Exponential Backoff
    │   └─ Retry (max 3 attempts)
    │
    ├─ ESPN API Error (404)
    │   └─ Return None (resource not found)
    │
    ├─ Validation Error
    │   └─ Return validation error message
    │
    ├─ Cache Error
    │   └─ Fallback to API call
    │
    └─ Unknown Error
        └─ Log error + Return generic error message
```

---

## 4. Implementation Phases

### Phase 1: Foundation (Week 1)

**Goal:** Set up project structure and core infrastructure

**Tasks:**
- [ ] Initialize Python project with pyproject.toml
- [ ] Set up directory structure
- [ ] Install dependencies
- [ ] Implement base API client (`api/base.py`)
- [ ] Implement caching layer (`cache.py`)
- [ ] Implement rate limiter (`rate_limiter.py`)
- [ ] Set up error handling (`errors.py`)
- [ ] Create base schemas (common types)
- [ ] Write unit tests for infrastructure

**Deliverables:**
- ✅ Project structure
- ✅ Core infrastructure modules
- ✅ Basic test suite

---

### Phase 2: Core Tools (Week 2)

**Goal:** Implement core NFL data tools

**Tasks:**
- [ ] Implement `espn_scoreboard` tool
  - [ ] API endpoint implementation
  - [ ] Schema validation
  - [ ] MCP tool registration
  - [ ] Tests
- [ ] Implement `espn_summary` tool
  - [ ] API endpoint implementation
  - [ ] Schema validation
  - [ ] Weather extraction
  - [ ] MCP tool registration
  - [ ] Tests
- [ ] Implement `espn_standings` tool
  - [ ] API endpoint implementation
  - [ ] Schema validation
  - [ ] MCP tool registration
  - [ ] Tests
- [ ] Implement `espn_team` tool
  - [ ] API endpoint implementation
  - [ ] Schema validation
  - [ ] MCP tool registration
  - [ ] Tests

**Deliverables:**
- ✅ 4 core tools implemented and tested
- ✅ Basic NFL data access functional

---

### Phase 3: Player & Schedule Tools (Week 3)

**Goal:** Implement player and schedule-related tools

**Tasks:**
- [ ] Implement `espn_roster` tool
  - [ ] API endpoint implementation
  - [ ] Schema validation
  - [ ] MCP tool registration
  - [ ] Tests
- [ ] Implement `espn_schedule` tool
  - [ ] API endpoint implementation
  - [ ] Schema validation
  - [ ] MCP tool registration
  - [ ] Tests
- [ ] Implement `espn_boxscore` tool
  - [ ] API endpoint implementation
  - [ ] Schema validation
  - [ ] Player stats extraction
  - [ ] MCP tool registration
  - [ ] Tests

**Deliverables:**
- ✅ 3 player/schedule tools implemented
- ✅ Player and team schedule data access

---

### Phase 4: Odds & Betting Tools (Week 4)

**Goal:** Implement odds and betting-related tools

**Tasks:**
- [ ] Implement `espn_event_odds` tool
  - [ ] API endpoint implementation
  - [ ] Multi-provider support
  - [ ] Schema validation
  - [ ] Odds conversion utilities
  - [ ] MCP tool registration
  - [ ] Tests
- [ ] Research and test odds endpoints
  - [ ] Provider list endpoint
  - [ ] Provider-specific odds
  - [ ] Odds history (if available)

**Deliverables:**
- ✅ Odds tool implemented
- ✅ Betting data access functional

---

### Phase 5: Advanced Tools (Week 5)

**Goal:** Implement advanced and experimental tools

**Tasks:**
- [ ] Implement `espn_weather` tool
  - [ ] Weather extraction from scoreboard/summary
  - [ ] Schema validation
  - [ ] Indoor game handling
  - [ ] MCP tool registration
  - [ ] Tests
- [ ] Implement `espn_news` tool
  - [ ] API endpoint implementation
  - [ ] Schema validation
  - [ ] MCP tool registration
  - [ ] Tests
- [ ] Implement `espn_play_by_play` tool
  - [ ] API endpoint implementation
  - [ ] Schema validation
  - [ ] MCP tool registration
  - [ ] Tests
- [ ] Implement `espn_injuries` tool (experimental)
  - [ ] API endpoint implementation
  - [ ] Error handling (unstable endpoint)
  - [ ] Schema validation
  - [ ] MCP tool registration
  - [ ] Tests
- [ ] Implement `espn_highlights` tool (experimental)
  - [ ] API endpoint implementation
  - [ ] Error handling (unstable endpoint)
  - [ ] Schema validation
  - [ ] MCP tool registration
  - [ ] Tests

**Deliverables:**
- ✅ 5 advanced tools implemented
- ✅ Full feature set available

---

### Phase 6: Additional Data Tools (Week 6)

**Goal:** Implement additional NFL data tools discovered in research

**Tasks:**
- [ ] Implement `espn_player_stats` tool
  - [ ] API endpoint implementation
  - [ ] Schema validation (season/game stats)
  - [ ] MCP tool registration
  - [ ] Tests
- [ ] Implement `espn_team_stats` tool
  - [ ] API endpoint implementation
  - [ ] Team rankings extraction
  - [ ] Schema validation
  - [ ] MCP tool registration
  - [ ] Tests
- [ ] Implement `espn_depth_chart` tool
  - [ ] API endpoint implementation
  - [ ] Position organization
  - [ ] Schema validation
  - [ ] MCP tool registration
  - [ ] Tests
- [ ] Implement `espn_transactions` tool
  - [ ] API endpoint implementation
  - [ ] Transaction type parsing
  - [ ] Schema validation
  - [ ] MCP tool registration
  - [ ] Tests

**Deliverables:**
- ✅ 4 additional data tools implemented
- ✅ Enhanced NFL data access

---

### Phase 7: Search & Advanced Tools (Week 7)

**Goal:** Implement search and advanced NFL tools

**Tasks:**
- [ ] Implement `espn_player_search` tool
  - [ ] Search endpoint or roster filtering
  - [ ] Name matching logic
  - [ ] Schema validation
  - [ ] MCP tool registration
  - [ ] Tests
- [ ] Implement `espn_draft` tool
  - [ ] Draft endpoint implementation
  - [ ] Draft pick organization
  - [ ] Schema validation
  - [ ] MCP tool registration
  - [ ] Tests
- [ ] Implement `espn_venue` tool
  - [ ] Venue extraction from team data
  - [ ] Stadium information parsing
  - [ ] Schema validation
  - [ ] MCP tool registration
  - [ ] Tests
- [ ] Implement `espn_matchup_history` tool
  - [ ] Historical matchup aggregation
  - [ ] Head-to-head record calculation
  - [ ] Schema validation
  - [ ] MCP tool registration
  - [ ] Tests

**Deliverables:**
- ✅ 4 search/advanced tools implemented
- ✅ Complete feature set available

---

### Phase 8: Composite Tools & Integration (Week 8)

**Goal:** Implement composite tools and finalize integration

**Tasks:**
- [ ] Implement `espn_game_summary` tool
  - [ ] Aggregate data from multiple endpoints
  - [ ] Combine summary, odds, weather, stats
  - [ ] Schema validation
  - [ ] MCP tool registration
  - [ ] Tests
- [ ] MCP server integration
  - [ ] Register all 22 tools
  - [ ] Implement tool router
  - [ ] Error handling integration
  - [ ] Logging integration
- [ ] End-to-end testing
  - [ ] Test all tools with real ESPN API
  - [ ] Test caching behavior
  - [ ] Test rate limiting
  - [ ] Test error scenarios

**Deliverables:**
- ✅ All 22 tools implemented
- ✅ MCP server fully functional
- ✅ End-to-end tests passing

---

### Phase 9: Documentation & Deployment (Week 9)

**Goal:** Complete documentation and prepare for deployment

**Tasks:**
- [ ] Write API documentation (all 22 tools)
- [ ] Write schema documentation
- [ ] Create usage examples
- [ ] Write deployment guide
- [ ] Create README with examples
- [ ] Set up CI/CD pipeline
- [ ] Prepare Docker image (optional)
- [ ] Performance optimization
- [ ] Security review

**Deliverables:**
- ✅ Complete documentation
- ✅ Deployment-ready server
- ✅ CI/CD pipeline

---

## 5. Detailed Tool Specifications

### 5.1 Tool: `espn_scoreboard`

**MCP Tool Definition:**
```python
{
    "name": "espn_scoreboard",
    "description": "Get NFL scoreboard with games, scores, and statuses for a specific date",
    "inputSchema": {
        "type": "object",
        "properties": {
            "date": {
                "type": "string",
                "description": "Date in YYYYMMDD format or 'today' or 'tomorrow'",
                "default": "today"
            },
            "week": {
                "type": "integer",
                "description": "Week number (1-18 for regular season, optional)",
                "minimum": 1,
                "maximum": 22
            },
            "season_type": {
                "type": "integer",
                "description": "Season type: 2=regular, 3=playoffs (optional)",
                "enum": [2, 3]
            }
        }
    }
}
```

**Implementation:**
- **Endpoint:** `GET https://site.api.espn.com/apis/site/v2/sports/football/nfl/scoreboard`
- **Parameters:** `dates`, `week`, `seasontype`
- **Cache TTL:** 30 seconds (live games), 5 minutes (completed games)
- **Response Schema:** `ScoreboardResponse` (Pydantic)

**Key Features:**
- Normalize date input (today, tomorrow, YYYYMMDD)
- Extract weather from events
- Normalize game statuses
- Include week and season type in response

---

### 5.2 Tool: `espn_event_odds`

**MCP Tool Definition:**
```python
{
    "name": "espn_event_odds",
    "description": "Get NFL betting odds (moneyline, spread, over/under) for a specific game",
    "inputSchema": {
        "type": "object",
        "properties": {
            "event_id": {
                "type": "string",
                "description": "ESPN event ID for the game"
            },
            "provider_id": {
                "type": "string",
                "description": "Odds provider ID (8=ESPN BET, 38=Caesars, optional)",
                "default": "8"
            }
        },
        "required": ["event_id"]
    }
}
```

**Implementation:**
- **Endpoint:** `GET https://sports.core.api.espn.com/v2/sports/football/leagues/nfl/events/{event_id}/competitions/{event_id}/odds/{provider_id}`
- **Fallback:** List all providers if specific provider fails
- **Cache TTL:** 10 seconds (odds change frequently)
- **Response Schema:** `OddsResponse` (Pydantic)

**Key Features:**
- Support multiple providers (ESPN BET, Caesars, etc.)
- Include opening, current, and closing lines
- Convert American odds to implied probabilities
- Handle missing odds gracefully

---

### 5.3 Tool: `espn_summary`

**MCP Tool Definition:**
```python
{
    "name": "espn_summary",
    "description": "Get comprehensive NFL game summary with stats, leaders, and weather",
    "inputSchema": {
        "type": "object",
        "properties": {
            "event_id": {
                "type": "string",
                "description": "ESPN event ID for the game"
            }
        },
        "required": ["event_id"]
    }
}
```

**Implementation:**
- **Endpoint:** `GET https://site.api.espn.com/apis/site/v2/sports/football/nfl/summary?event={event_id}`
- **Cache TTL:** 5 minutes (completed games), 30 seconds (live games)
- **Response Schema:** `GameSummaryResponse` (Pydantic)

**Key Features:**
- Extract weather from `gameInfo.weather`
- Extract top performers from boxscore
- Extract team statistics
- Include game info (venue, attendance)

---

### 5.4 Tool: `espn_standings`

**MCP Tool Definition:**
```python
{
    "name": "espn_standings",
    "description": "Get NFL league standings by conference and division",
    "inputSchema": {
        "type": "object",
        "properties": {
            "season": {
                "type": "integer",
                "description": "NFL season year",
                "default": 2025
            },
            "season_type": {
                "type": "integer",
                "description": "Season type: 2=regular, 3=playoffs",
                "enum": [2, 3],
                "default": 2
            }
        }
    }
}
```

**Implementation:**
- **Endpoint:** `GET https://site.api.espn.com/apis/site/v2/sports/football/nfl/standings`
- **Parameters:** `season`, `seasontype`
- **Cache TTL:** 1 hour (standings change infrequently)
- **Response Schema:** `StandingsResponse` (Pydantic)

**Key Features:**
- Organize by conference (AFC/NFC) and division
- Include win-loss records, points for/against
- Include playoff standings if season_type=3

---

### 5.5 Tool: `espn_team`

**MCP Tool Definition:**
```python
{
    "name": "espn_team",
    "description": "Get NFL team metadata and information",
    "inputSchema": {
        "type": "object",
        "properties": {
            "team_id": {
                "type": "string",
                "description": "ESPN team ID (e.g., '12' for Kansas City Chiefs)"
            }
        },
        "required": ["team_id"]
    }
}
```

**Implementation:**
- **Endpoint:** `GET https://site.api.espn.com/apis/site/v2/sports/football/nfl/teams/{team_id}`
- **Cache TTL:** 1 hour (team info changes infrequently)
- **Response Schema:** `TeamResponse` (Pydantic)

**Key Features:**
- Team name, abbreviation, colors
- Venue information
- Team links and logos

---

### 5.6 Tool: `espn_roster`

**MCP Tool Definition:**
```python
{
    "name": "espn_roster",
    "description": "Get NFL team roster with player information",
    "inputSchema": {
        "type": "object",
        "properties": {
            "team_id": {
                "type": "string",
                "description": "ESPN team ID"
            }
        },
        "required": ["team_id"]
    }
}
```

**Implementation:**
- **Endpoint:** `GET https://site.api.espn.com/apis/site/v2/sports/football/nfl/teams/{team_id}/roster`
- **Cache TTL:** 1 hour (rosters change infrequently)
- **Response Schema:** `RosterResponse` (Pydantic)

**Key Features:**
- Player names, positions, jersey numbers
- Player heights, weights, ages
- Injury status
- Player experience

---

### 5.7 Tool: `espn_schedule`

**MCP Tool Definition:**
```python
{
    "name": "espn_schedule",
    "description": "Get NFL team schedule or league-wide schedule",
    "inputSchema": {
        "type": "object",
        "properties": {
            "team_id": {
                "type": "string",
                "description": "ESPN team ID (optional, if not provided returns all teams)"
            },
            "season": {
                "type": "integer",
                "description": "NFL season year",
                "default": 2025
            },
            "season_type": {
                "type": "integer",
                "description": "Season type: 2=regular, 3=playoffs",
                "enum": [2, 3],
                "default": 2
            }
        }
    }
}
```

**Implementation:**
- **Endpoint:** `GET https://site.api.espn.com/apis/site/v2/sports/football/nfl/teams/{team_id}/schedule`
- **Cache TTL:** 1 hour (schedules change infrequently)
- **Response Schema:** `ScheduleResponse` (Pydantic)

**Key Features:**
- Support team-specific or league-wide schedules
- Include week numbers
- Include game results for past games

---

### 5.8 Tool: `espn_boxscore`

**MCP Tool Definition:**
```python
{
    "name": "espn_boxscore",
    "description": "Get detailed NFL player and team statistics for a game",
    "inputSchema": {
        "type": "object",
        "properties": {
            "event_id": {
                "type": "string",
                "description": "ESPN event ID for the game"
            }
        },
        "required": ["event_id"]
    }
}
```

**Implementation:**
- **Endpoint:** Extract from summary endpoint or direct boxscore endpoint
- **Cache TTL:** 5 minutes (completed games)
- **Response Schema:** `BoxscoreResponse` (Pydantic)

**Key Features:**
- Player statistics (passing, rushing, receiving, defense)
- Team statistics (total yards, turnovers, penalties)
- Organized by team and position

---

### 5.9 Tool: `espn_news`

**MCP Tool Definition:**
```python
{
    "name": "espn_news",
    "description": "Get latest NFL news and articles",
    "inputSchema": {
        "type": "object",
        "properties": {
            "limit": {
                "type": "integer",
                "description": "Number of articles to return",
                "default": 10,
                "minimum": 1,
                "maximum": 50
            }
        }
    }
}
```

**Implementation:**
- **Endpoint:** `GET https://site.api.espn.com/apis/site/v2/sports/football/nfl/news`
- **Parameters:** `limit`
- **Cache TTL:** 5 minutes (news updates frequently)
- **Response Schema:** `NewsResponse` (Pydantic)

**Key Features:**
- Article titles, summaries, links
- Publication dates
- Categories/tags

---

### 5.10 Tool: `espn_weather`

**MCP Tool Definition:**
```python
{
    "name": "espn_weather",
    "description": "Get weather conditions for an NFL game",
    "inputSchema": {
        "type": "object",
        "properties": {
            "event_id": {
                "type": "string",
                "description": "ESPN event ID for the game"
            }
        },
        "required": ["event_id"]
    }
}
```

**Implementation:**
- **Endpoint:** Extract from scoreboard or summary endpoint
- **Cache TTL:** 30 minutes (weather changes slowly)
- **Response Schema:** `WeatherResponse` (Pydantic)

**Key Features:**
- Extract weather from game data
- Handle missing weather (indoor games)
- Temperature, wind speed, condition

---

### 5.11 Tool: `espn_play_by_play`

**MCP Tool Definition:**
```python
{
    "name": "espn_play_by_play",
    "description": "Get NFL play-by-play data for a game",
    "inputSchema": {
        "type": "object",
        "properties": {
            "event_id": {
                "type": "string",
                "description": "ESPN event ID for the game"
            }
        },
        "required": ["event_id"]
    }
}
```

**Implementation:**
- **Endpoint:** `GET https://site.web.api.espn.com/v2/sports/football/nfl/summary?event={event_id}`
- **Cache TTL:** 5 minutes (completed games)
- **Response Schema:** `PlayByPlayResponse` (Pydantic)

**Key Features:**
- Extract drives and plays from summary
- Include play details (down, distance, yard line)
- Include scoring plays

---

### 5.12 Tool: `espn_injuries` (Experimental)

**MCP Tool Definition:**
```python
{
    "name": "espn_injuries",
    "description": "Get NFL injury reports (experimental - endpoint may be unstable)",
    "inputSchema": {
        "type": "object",
        "properties": {
            "team_id": {
                "type": "string",
                "description": "ESPN team ID (optional)"
            }
        }
    }
}
```

**Implementation:**
- **Endpoint:** `GET https://site.api.espn.com/apis/site/v2/sports/football/nfl/injuries`
- **Cache TTL:** 1 hour (injuries update daily)
- **Response Schema:** `InjuriesResponse` (Pydantic)
- **Error Handling:** Graceful degradation if endpoint fails

**Key Features:**
- Handle unstable endpoint gracefully
- Player injuries with status
- Return None if endpoint unavailable

---

### 5.13 Tool: `espn_highlights` (Experimental)

**MCP Tool Definition:**
```python
{
    "name": "espn_highlights",
    "description": "Get NFL game video highlights (experimental - endpoint may be unstable)",
    "inputSchema": {
        "type": "object",
        "properties": {
            "event_id": {
                "type": "string",
                "description": "ESPN event ID for the game"
            }
        },
        "required": ["event_id"]
    }
}
```

**Implementation:**
- **Endpoint:** `GET https://site.api.espn.com/apis/site/v2/sports/football/nfl/events/{event_id}/videos`
- **Cache TTL:** 1 hour (highlights don't change)
- **Response Schema:** `HighlightsResponse` (Pydantic)
- **Error Handling:** Graceful degradation if endpoint fails

**Key Features:**
- Handle unstable endpoint gracefully
- Video titles, URLs, thumbnails
- Return None if endpoint unavailable

---

### 5.14 Tool: `espn_game_summary` (Composite)

**MCP Tool Definition:**
```python
{
    "name": "espn_game_summary",
    "description": "Get unified NFL game summary aggregating data from multiple endpoints",
    "inputSchema": {
        "type": "object",
        "properties": {
            "event_id": {
                "type": "string",
                "description": "ESPN event ID for the game"
            },
            "include_odds": {
                "type": "boolean",
                "description": "Include betting odds in summary",
                "default": true
            },
            "include_weather": {
                "type": "boolean",
                "description": "Include weather conditions in summary",
                "default": true
            }
        },
        "required": ["event_id"]
    }
}
```

**Implementation:**
- **Composite Tool:** Aggregates data from multiple endpoints
- **Endpoints Used:**
  - `espn_summary` (base data)
  - `espn_event_odds` (if include_odds=true)
  - Weather extraction (if include_weather=true)
- **Cache TTL:** 5 minutes (completed games), 30 seconds (live games)
- **Response Schema:** `GameSummaryAggregateResponse` (Pydantic)

**Key Features:**
- Aggregate data from multiple sources
- Normalize and combine responses
- Handle missing optional data gracefully

---

### 5.15 Tool: `espn_player_stats` (NEW)

**MCP Tool Definition:**
```python
{
    "name": "espn_player_stats",
    "description": "Get detailed NFL player statistics for a specific player",
    "inputSchema": {
        "type": "object",
        "properties": {
            "athlete_id": {
                "type": "string",
                "description": "ESPN athlete/player ID"
            },
            "season": {
                "type": "integer",
                "description": "NFL season year",
                "default": 2025
            },
            "week": {
                "type": "integer",
                "description": "Week number (optional, if provided returns game stats, otherwise season stats)",
                "minimum": 1,
                "maximum": 22
            }
        },
        "required": ["athlete_id"]
    }
}
```

**Implementation:**
- **Endpoint:** `GET https://sports.core.api.espn.com/v2/sports/football/leagues/nfl/seasons/{season}/athletes/{athlete_id}/statistics`
- **Alternative:** Extract from boxscore/summary for game-specific stats
- **Cache TTL:** 1 hour (season stats), 5 minutes (game stats)
- **Response Schema:** `PlayerStatsResponse` (Pydantic)

**Key Features:**
- Season totals or game-specific stats
- Passing, rushing, receiving, defensive stats based on position
- Career statistics if available
- Organized by category (offense, defense, special teams)

**Data Available:**
- Passing: completions, attempts, yards, TDs, INTs, rating
- Rushing: attempts, yards, TDs, fumbles
- Receiving: receptions, targets, yards, TDs
- Defense: tackles, sacks, INTs, passes defended
- Special Teams: returns, return yards

---

### 5.16 Tool: `espn_team_stats` (NEW)

**MCP Tool Definition:**
```python
{
    "name": "espn_team_stats",
    "description": "Get NFL team performance statistics and rankings",
    "inputSchema": {
        "type": "object",
        "properties": {
            "team_id": {
                "type": "string",
                "description": "ESPN team ID"
            },
            "season": {
                "type": "integer",
                "description": "NFL season year",
                "default": 2025
            },
            "season_type": {
                "type": "integer",
                "description": "Season type: 2=regular, 3=playoffs",
                "enum": [2, 3],
                "default": 2
            }
        },
        "required": ["team_id"]
    }
}
```

**Implementation:**
- **Endpoint:** `GET https://sports.core.api.espn.com/v2/sports/football/leagues/nfl/seasons/{season}/teams/{team_id}/statistics`
- **Alternative:** Extract team stats from summary/boxscore endpoints
- **Cache TTL:** 1 hour (stats change infrequently)
- **Response Schema:** `TeamStatsResponse` (Pydantic)

**Key Features:**
- Team offensive statistics (total yards, points scored, etc.)
- Team defensive statistics (yards allowed, points allowed, etc.)
- Team rankings (offensive rankings, defensive rankings)
- Special teams statistics
- Turnover differential
- Third-down conversion rates
- Red zone efficiency

**Data Available:**
- Offense: total yards, passing yards, rushing yards, points per game
- Defense: total yards allowed, passing yards allowed, rushing yards allowed, points allowed
- Rankings: offensive ranking, defensive ranking, special teams ranking
- Efficiency: third-down percentage, red zone percentage, turnover differential

---

### 5.17 Tool: `espn_depth_chart` (NEW)

**MCP Tool Definition:**
```python
{
    "name": "espn_depth_chart",
    "description": "Get NFL team depth chart showing starters and backups by position",
    "inputSchema": {
        "type": "object",
        "properties": {
            "team_id": {
                "type": "string",
                "description": "ESPN team ID"
            },
            "season": {
                "type": "integer",
                "description": "NFL season year",
                "default": 2025
            }
        },
        "required": ["team_id"]
    }
}
```

**Implementation:**
- **Endpoint:** `GET https://site.api.espn.com/apis/site/v2/sports/football/nfl/teams/{team_id}/depthchart`
- **Alternative:** Extract from roster endpoint if depth chart not available
- **Cache TTL:** 1 hour (depth charts change infrequently)
- **Response Schema:** `DepthChartResponse` (Pydantic)

**Key Features:**
- Organized by position groups (QB, RB, WR, TE, OL, DL, LB, DB, K, P)
- Starters and backups listed
- Player names and positions
- Depth order (1st string, 2nd string, 3rd string)

**Data Available:**
- Offense: QB, RB, WR, TE, OL positions
- Defense: DL, LB, DB positions
- Special Teams: K, P, LS positions
- Player names and jersey numbers
- Depth order indicators

---

### 5.18 Tool: `espn_transactions` (NEW)

**MCP Tool Definition:**
```python
{
    "name": "espn_transactions",
    "description": "Get NFL player transactions (trades, signings, releases, waivers)",
    "inputSchema": {
        "type": "object",
        "properties": {
            "team_id": {
                "type": "string",
                "description": "ESPN team ID (optional, if not provided returns all teams)"
            },
            "limit": {
                "type": "integer",
                "description": "Number of transactions to return",
                "default": 50,
                "minimum": 1,
                "maximum": 200
            }
        }
    }
}
```

**Implementation:**
- **Endpoint:** `GET https://site.api.espn.com/apis/site/v2/sports/football/nfl/transactions`
- **Parameters:** `team_id` (optional), `limit`
- **Cache TTL:** 30 minutes (transactions update frequently)
- **Response Schema:** `TransactionsResponse` (Pydantic)

**Key Features:**
- Recent player movements
- Transaction types (trade, signing, release, waiver, IR, etc.)
- Transaction dates
- Teams involved

**Data Available:**
- Transaction type: Trade, Signing, Release, Waiver, IR, etc.
- Player information
- From/To teams
- Transaction date
- Transaction details

---

### 5.19 Tool: `espn_player_search` (NEW)

**MCP Tool Definition:**
```python
{
    "name": "espn_player_search",
    "description": "Search for NFL players by name",
    "inputSchema": {
        "type": "object",
        "properties": {
            "query": {
                "type": "string",
                "description": "Player name to search for"
            },
            "team_id": {
                "type": "string",
                "description": "Filter by team ID (optional)"
            }
        },
        "required": ["query"]
    }
}
```

**Implementation:**
- **Endpoint:** `GET https://site.api.espn.com/apis/site/v2/sports/football/nfl/athletes?search={query}`
- **Alternative:** Search through roster data if search endpoint not available
- **Cache TTL:** 1 hour (player data changes infrequently)
- **Response Schema:** `PlayerSearchResponse` (Pydantic)

**Key Features:**
- Search players by name
- Return player IDs, names, teams, positions
- Support partial name matching
- Filter by team if provided

**Data Available:**
- Player ID
- Player name (first, last, full)
- Team information
- Position
- Jersey number

---

### 5.20 Tool: `espn_draft` (NEW)

**MCP Tool Definition:**
```python
{
    "name": "espn_draft",
    "description": "Get NFL draft information for a specific year",
    "inputSchema": {
        "type": "object",
        "properties": {
            "year": {
                "type": "integer",
                "description": "NFL draft year",
                "default": 2025
            },
            "team_id": {
                "type": "string",
                "description": "Filter by team ID (optional)"
            }
        }
    }
}
```

**Implementation:**
- **Endpoint:** `GET https://sports.core.api.espn.com/v2/sports/football/leagues/nfl/seasons/{year}/draft`
- **Parameters:** `year`, `team_id` (optional filter)
- **Cache TTL:** 1 day (draft data doesn't change after draft)
- **Response Schema:** `DraftResponse` (Pydantic)

**Key Features:**
- Draft picks by round and pick number
- Team selections
- Player information
- Draft trade information if available

**Data Available:**
- Draft round and pick number
- Team that made the pick
- Player selected
- Player position, college
- Trade information if applicable

---

### 5.21 Tool: `espn_venue` (NEW)

**MCP Tool Definition:**
```python
{
    "name": "espn_venue",
    "description": "Get NFL stadium/venue information",
    "inputSchema": {
        "type": "object",
        "properties": {
            "venue_id": {
                "type": "string",
                "description": "ESPN venue ID (optional, if not provided can extract from team info)"
            },
            "team_id": {
                "type": "string",
                "description": "Get venue for a specific team (alternative to venue_id)"
            }
        }
    }
}
```

**Implementation:**
- **Endpoint:** Extract from team endpoint or direct venue endpoint
- **Alternative:** `GET https://site.api.espn.com/apis/site/v2/sports/football/nfl/venues/{venue_id}`
- **Cache TTL:** 1 day (venue info rarely changes)
- **Response Schema:** `VenueResponse` (Pydantic)

**Key Features:**
- Stadium name and location
- Capacity information
- Surface type (grass, turf, etc.)
- Roof type (open, closed, retractable, dome)
- Address and coordinates if available

**Data Available:**
- Venue name
- City and state
- Capacity
- Surface type
- Roof type (important for weather considerations)

---

### 5.22 Tool: `espn_matchup_history` (NEW)

**MCP Tool Definition:**
```python
{
    "name": "espn_matchup_history",
    "description": "Get historical matchup data between two NFL teams",
    "inputSchema": {
        "type": "object",
        "properties": {
            "team_id_1": {
                "type": "string",
                "description": "First team ID"
            },
            "team_id_2": {
                "type": "string",
                "description": "Second team ID"
            },
            "limit": {
                "type": "integer",
                "description": "Number of recent matchups to return",
                "default": 10,
                "minimum": 1,
                "maximum": 50
            }
        },
        "required": ["team_id_1", "team_id_2"]
    }
}
```

**Implementation:**
- **Endpoint:** Extract from schedule endpoints or team history
- **Alternative:** Aggregate from team schedules to find common games
- **Cache TTL:** 1 hour (historical data doesn't change)
- **Response Schema:** `MatchupHistoryResponse` (Pydantic)

**Key Features:**
- Recent games between two teams
- Head-to-head record
- Scores and outcomes
- Game dates and locations

**Data Available:**
- Historical game results
- Head-to-head record (wins, losses, ties)
- Recent meetings (last 5-10 games)
- Average scores
- Home/away splits

---

## 6. Core Components Implementation

### 6.1 ESPN API Client (`api/base.py`)

```python
from typing import Optional, Dict, Any
import httpx
from tenacity import retry, stop_after_attempt, wait_exponential
from espn_nfl_mcp.errors import ESPNAPIError, ESPNRateLimitError
from espn_nfl_mcp.rate_limiter import RateLimiter

class ESPNAPIClient:
    """Base ESPN API client with retry logic and rate limiting."""
    
    def __init__(self, rate_limiter: RateLimiter):
        self.rate_limiter = rate_limiter
        self.base_urls = {
            "site": "https://site.api.espn.com",
            "sports_core": "https://sports.core.api.espn.com",
            "site_web": "https://site.web.api.espn.com"
        }
        self.client = httpx.AsyncClient(timeout=10.0)
    
    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=2, max=10),
        retry=retry_if_exception_type((httpx.HTTPStatusError, httpx.RequestError))
    )
    async def get(self, url: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Make GET request with rate limiting and retry logic."""
        await self.rate_limiter.wait(url)
        
        try:
            response = await self.client.get(url, params=params)
            response.raise_for_status()
            return response.json()
        except httpx.HTTPStatusError as e:
            if e.response.status_code == 429:
                raise ESPNRateLimitError("Rate limit exceeded")
            elif e.response.status_code == 403:
                raise ESPNAPIError("Access forbidden - possible IP ban")
            else:
                raise ESPNAPIError(f"API error: {e.response.status_code}")
```

### 6.2 Caching Layer (`cache.py`)

```python
from typing import Optional, Any
from datetime import datetime, timedelta
from cachetools import TTLCache

class CacheManager:
    """Cache manager with TTL-based caching."""
    
    def __init__(self, max_size: int = 500):
        # Live games: 30 seconds
        self.live_cache = TTLCache(maxsize=max_size, ttl=30)
        # Completed games: 5 minutes
        self.completed_cache = TTLCache(maxsize=max_size, ttl=300)
        # Static data: 1 hour
        self.static_cache = TTLCache(maxsize=max_size, ttl=3600)
    
    def get_cache_for_type(self, cache_type: str) -> TTLCache:
        """Get appropriate cache based on data type."""
        if cache_type == "live":
            return self.live_cache
        elif cache_type == "completed":
            return self.completed_cache
        else:
            return self.static_cache
    
    def get(self, key: str, cache_type: str = "static") -> Optional[Any]:
        """Get value from cache."""
        cache = self.get_cache_for_type(cache_type)
        return cache.get(key)
    
    def set(self, key: str, value: Any, cache_type: str = "static") -> None:
        """Set value in cache."""
        cache = self.get_cache_for_type(cache_type)
        cache[key] = value
```

### 6.3 Rate Limiter (`rate_limiter.py`)

```python
from collections import defaultdict
from datetime import datetime, timedelta
import asyncio

class RateLimiter:
    """Rate limiter enforcing 1 request per second per endpoint."""
    
    def __init__(self, requests_per_second: float = 1.0):
        self.requests_per_second = requests_per_second
        self.min_interval = 1.0 / requests_per_second
        self.last_request_time: Dict[str, datetime] = defaultdict(lambda: datetime.min)
        self.locks: Dict[str, asyncio.Lock] = defaultdict(asyncio.Lock)
    
    async def wait(self, endpoint: str) -> None:
        """Wait if necessary to respect rate limit."""
        async with self.locks[endpoint]:
            now = datetime.now()
            last_request = self.last_request_time[endpoint]
            time_since_last = (now - last_request).total_seconds()
            
            if time_since_last < self.min_interval:
                wait_time = self.min_interval - time_since_last
                await asyncio.sleep(wait_time)
            
            self.last_request_time[endpoint] = datetime.now()
```

---

## 7. Schema Definitions

### 7.1 Common Schemas

```python
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class Team(BaseModel):
    id: str
    name: str
    abbreviation: str
    display_name: str
    logo: Optional[str] = None

class GameStatus(BaseModel):
    type: str  # STATUS_FINAL, STATUS_IN_PROGRESS, STATUS_SCHEDULED
    detail: str
    clock: Optional[int] = None
    period: Optional[int] = None

class Weather(BaseModel):
    display_name: Optional[str] = None
    temperature: Optional[int] = None
    high_temperature: Optional[int] = None
    wind_speed: Optional[int] = None
    wind_direction: Optional[str] = None
    condition_id: Optional[str] = None
```

### 7.2 Tool Response Schemas

```python
class ScoreboardResponse(BaseModel):
    date: str
    games: list[Game]
    
class Game(BaseModel):
    event_id: str
    sport: str = "football"
    league: str = "nfl"
    name: str
    status: GameStatus
    home_team: Team
    away_team: Team
    week: Optional[int] = None
    season_type: Optional[str] = None
    weather: Optional[Weather] = None

class OddsResponse(BaseModel):
    event_id: str
    provider: str
    spread: Optional[float] = None
    over_under: Optional[float] = None
    home_team_odds: TeamOdds
    away_team_odds: TeamOdds

class TeamOdds(BaseModel):
    favorite: bool
    underdog: bool
    moneyline: int
    spread_odds: Optional[int] = None
    team_id: str
```

---

## 8. MCP Server Integration

### 8.1 Main Server (`server.py`)

```python
from mcp.server import Server
from mcp.types import Tool
from espn_nfl_mcp.tools import (
    espn_scoreboard,
    espn_event_odds,
    espn_summary,
    espn_standings,
    espn_team,
    espn_roster,
    espn_schedule,
    espn_boxscore,
    espn_news,
    espn_weather,
    espn_play_by_play,
    espn_injuries,
    espn_highlights,
    espn_game_summary,
    espn_player_stats,
    espn_team_stats,
    espn_depth_chart,
    espn_transactions,
    espn_player_search,
    espn_draft,
    espn_venue,
    espn_matchup_history
)

app = Server("espn-nfl-mcp")

# Register all tools
@app.list_tools()
async def list_tools() -> list[Tool]:
    return [
        espn_scoreboard.get_tool_definition(),
        espn_event_odds.get_tool_definition(),
        espn_summary.get_tool_definition(),
        espn_standings.get_tool_definition(),
        espn_team.get_tool_definition(),
        espn_roster.get_tool_definition(),
        espn_schedule.get_tool_definition(),
        espn_boxscore.get_tool_definition(),
        espn_news.get_tool_definition(),
        espn_weather.get_tool_definition(),
        espn_play_by_play.get_tool_definition(),
        espn_injuries.get_tool_definition(),
        espn_highlights.get_tool_definition(),
        espn_game_summary.get_tool_definition(),
        espn_player_stats.get_tool_definition(),
        espn_team_stats.get_tool_definition(),
        espn_depth_chart.get_tool_definition(),
        espn_transactions.get_tool_definition(),
        espn_player_search.get_tool_definition(),
        espn_draft.get_tool_definition(),
        espn_venue.get_tool_definition(),
        espn_matchup_history.get_tool_definition(),
    ]

@app.call_tool()
async def call_tool(name: str, arguments: dict) -> dict:
    """Route tool calls to appropriate handlers."""
    handlers = {
        "espn_scoreboard": espn_scoreboard.handle,
        "espn_event_odds": espn_event_odds.handle,
        "espn_summary": espn_summary.handle,
        "espn_standings": espn_standings.handle,
        "espn_team": espn_team.handle,
        "espn_roster": espn_roster.handle,
        "espn_schedule": espn_schedule.handle,
        "espn_boxscore": espn_boxscore.handle,
        "espn_news": espn_news.handle,
        "espn_weather": espn_weather.handle,
        "espn_play_by_play": espn_play_by_play.handle,
        "espn_injuries": espn_injuries.handle,
        "espn_highlights": espn_highlights.handle,
        "espn_game_summary": espn_game_summary.handle,
        "espn_player_stats": espn_player_stats.handle,
        "espn_team_stats": espn_team_stats.handle,
        "espn_depth_chart": espn_depth_chart.handle,
        "espn_transactions": espn_transactions.handle,
        "espn_player_search": espn_player_search.handle,
        "espn_draft": espn_draft.handle,
        "espn_venue": espn_venue.handle,
        "espn_matchup_history": espn_matchup_history.handle,
    }
    
    if name not in handlers:
        raise ValueError(f"Unknown tool: {name}")
    
    return await handlers[name](arguments)

if __name__ == "__main__":
    import asyncio
    from mcp.server.stdio import stdio_server
    
    async def main():
        async with stdio_server() as (read_stream, write_stream):
            await app.run(read_stream, write_stream)
    
    asyncio.run(main())
```

---

## 9. Testing Strategy

### 9.1 Unit Tests

**Coverage:**
- ✅ API client functions
- ✅ Cache operations
- ✅ Rate limiter
- ✅ Schema validation
- ✅ Error handling

**Test Tools:**
- `pytest` - Test framework
- `pytest-asyncio` - Async test support
- `pytest-mock` - Mocking
- `pytest-cov` - Coverage reporting

### 9.2 Integration Tests

**Coverage:**
- ✅ Real ESPN API calls (with rate limiting)
- ✅ Cache behavior
- ✅ Tool responses
- ✅ Error scenarios

### 9.3 End-to-End Tests

**Coverage:**
- ✅ MCP server startup
- ✅ Tool registration
- ✅ Tool calls via MCP protocol
- ✅ Response format validation

---

## 10. Deployment

### 10.1 Development Setup

```bash
# Clone repository
git clone https://github.com/goldmannllc/espn-nfl-mcp.git
cd espn-nfl-mcp

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -e .

# Run development server
python -m espn_nfl_mcp.server
```

### 10.2 Production Deployment

**Options:**
1. **Direct Execution:** Run MCP server as standalone process
2. **Docker Container:** Containerize for easy deployment
3. **Systemd Service:** Run as system service (Linux)

**Configuration:**
- Environment variables for configuration
- Logging configuration
- Cache size configuration

---

## 11. Configuration

### 11.1 Environment Variables

```env
# ESPN API Configuration
ESPN_RATE_LIMIT=1.0
ESPN_TIMEOUT=10.0
ESPN_MAX_RETRIES=3

# Cache Configuration
CACHE_MAX_SIZE=500
CACHE_LIVE_TTL=30
CACHE_COMPLETED_TTL=300
CACHE_STATIC_TTL=3600

# Logging
LOG_LEVEL=INFO
LOG_FORMAT=json
```

### 11.2 Configuration File

```yaml
# config.yaml
espn:
  rate_limit: 1.0
  timeout: 10.0
  max_retries: 3

cache:
  max_size: 500
  live_ttl: 30
  completed_ttl: 300
  static_ttl: 3600

logging:
  level: INFO
  format: json
```

---

## 12. Performance Considerations

### 12.1 Optimization Strategies

1. **Caching:** Aggressive caching for static/completed data
2. **Connection Pooling:** Reuse HTTP connections
3. **Async Operations:** Non-blocking I/O for API calls
4. **Batch Requests:** Combine multiple requests where possible
5. **Lazy Loading:** Load data only when needed

### 12.2 Monitoring

- **Metrics:** Request count, cache hit rate, error rate
- **Logging:** Structured logging for debugging
- **Alerts:** Rate limit warnings, error spikes

---

## 13. Security Considerations

### 13.1 Input Validation

- ✅ Validate all input parameters
- ✅ Sanitize event IDs and team IDs
- ✅ Validate date formats

### 13.2 Rate Limiting

- ✅ Enforce rate limits to prevent abuse
- ✅ Respect ESPN's rate limits
- ✅ Implement exponential backoff

### 13.3 Error Handling

- ✅ Don't expose internal errors to clients
- ✅ Log errors for debugging
- ✅ Graceful degradation

---

## 14. Future Enhancements

### 14.1 Potential Additions

- **WebSocket Support:** Real-time updates for live games
- **Historical Data:** Archive historical game data
- **Advanced Analytics:** Derived statistics and insights
- **Multi-Language Support:** Support for multiple languages
- **GraphQL API:** Alternative API interface

### 14.2 Scalability

- **Horizontal Scaling:** Multiple server instances
- **Database Integration:** Persistent storage for historical data
- **CDN Integration:** Cache responses at edge locations

---

## 15. Timeline Summary

| Phase | Duration | Key Deliverables |
|-------|----------|------------------|
| Phase 1: Foundation | Week 1 | Project structure, core infrastructure |
| Phase 2: Core Tools | Week 2 | 4 core tools (scoreboard, summary, standings, team) |
| Phase 3: Player & Schedule | Week 3 | 3 tools (roster, schedule, boxscore) |
| Phase 4: Odds & Betting | Week 4 | 1 tool (odds) |
| Phase 5: Advanced Tools | Week 5 | 5 tools (weather, news, play-by-play, injuries, highlights) |
| Phase 6: Additional Data Tools | Week 6 | 4 tools (player_stats, team_stats, depth_chart, transactions) |
| Phase 7: Search & Advanced | Week 7 | 4 tools (player_search, draft, venue, matchup_history) |
| Phase 8: Composite & Integration | Week 8 | 1 composite tool, full integration |
| Phase 9: Documentation & Deployment | Week 9 | Documentation, deployment, optimization |
| **Total** | **9 weeks** | **22 tools, full MCP server** |

---

## 16. Success Criteria

### 16.1 Functional Requirements

- ✅ All 22 tools implemented and functional
- ✅ Schema validation working
- ✅ Caching working correctly
- ✅ Rate limiting enforced
- ✅ Error handling robust

### 16.2 Performance Requirements

- ✅ Response time < 500ms (cached)
- ✅ Response time < 2s (API call)
- ✅ Cache hit rate > 80%
- ✅ Zero rate limit violations

### 16.3 Quality Requirements

- ✅ Test coverage > 80%
- ✅ Documentation complete
- ✅ Error handling comprehensive
- ✅ Logging comprehensive

---

## 17. Risk Mitigation

### 17.1 Technical Risks

| Risk | Impact | Mitigation |
|------|--------|------------|
| ESPN API changes | High | Version pinning, monitoring, graceful degradation |
| Rate limiting | Medium | Implement rate limiter, caching |
| Unstable endpoints | Medium | Error handling, fallbacks, optional tools |
| Data structure changes | Medium | Schema validation, flexible parsing |

### 17.2 Project Risks

| Risk | Impact | Mitigation |
|------|--------|------------|
| Timeline delays | Medium | Phased approach, prioritize core tools |
| API access issues | High | Alternative data sources, graceful degradation |
| Resource constraints | Low | Efficient caching, rate limiting |

---

## 18. References

### 18.1 Documentation

- **PRD:** `PRD_ESPN_MCP_Server_v2.0.md`
- **Research Reports:**
  - `ESPN_NFL_API_Research_Report.md`
  - `ESPN_NFL_Odds_API_Research_Report.md`
  - `ESPN_NFL_Weather_API_Research_Report.md`
- **Workflow:** `ESPN_MCP_WORKFLOW_PROMPT.md`

### 18.2 External Resources

- **MCP SDK:** https://github.com/modelcontextprotocol/sdk
- **ESPN API Community Docs:** https://github.com/pseudo-r/Public-ESPN-API
- **Pydantic Documentation:** https://docs.pydantic.dev/
- **HTTPX Documentation:** https://www.python-httpx.org/

---

## 19. Next Steps

### 19.1 Immediate Actions

1. ✅ Review and approve implementation plan
2. ⬜ Set up development environment
3. ⬜ Initialize project structure
4. ⬜ Begin Phase 1 implementation

### 19.2 Pre-Implementation Checklist

- [ ] Review PRD requirements
- [ ] Set up version control
- [ ] Create project repository
- [ ] Set up development environment
- [ ] Install dependencies
- [ ] Create initial project structure
- [ ] Set up testing framework
- [ ] Begin Phase 1 development

---

**End of Implementation Plan**

*Last Updated: January 2025*
*Ready for development team review and approval.*

