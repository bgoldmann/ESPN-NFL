# ESPN NFL MCP Server - Detailed Subtasks Breakdown

**Project Title:** ESPN NFL Model Context Protocol (MCP) Server  
**Version:** 2.0  
**Author:** Goldmann LLC Development Team  
**Date:** January 2025  
**Status:** 📋 Detailed Task Breakdown  

---

## Overview

This document provides a comprehensive breakdown of the ESPN NFL MCP Server implementation plan into detailed, actionable subtasks. Each subtask includes:
- Task description
- Estimated time
- Dependencies
- Acceptance criteria
- Deliverables

**Total Phases:** 9  
**Total Tools:** 22  
**Estimated Timeline:** 9 weeks

---

## Phase 1: Foundation (Week 1)

**Goal:** Set up project structure and core infrastructure

**Estimated Duration:** 5 days (40 hours)

### 1.1 Project Initialization

#### Task 1.1.1: Create Project Repository
- **Description:** Initialize Git repository and set up project structure
- **Estimated Time:** 2 hours
- **Dependencies:** None
- **Acceptance Criteria:**
  - [ ] Git repository initialized
  - [ ] `.gitignore` file created with Python/IDE ignores
  - [ ] Initial commit made
  - [ ] README.md placeholder created
- **Deliverables:** Git repository with basic structure

#### Task 1.1.2: Set up Python Project Configuration
- **Description:** Create `pyproject.toml` with project metadata and dependencies
- **Estimated Time:** 3 hours
- **Dependencies:** Task 1.1.1
- **Acceptance Criteria:**
  - [ ] `pyproject.toml` created with project metadata
  - [ ] All dependencies listed with version constraints
  - [ ] Python version requirement specified (>=3.10)
  - [ ] Project name, version, description defined
- **Deliverables:** `pyproject.toml` file

#### Task 1.1.3: Create Directory Structure
- **Description:** Create complete directory structure per implementation plan
- **Estimated Time:** 2 hours
- **Dependencies:** Task 1.1.1
- **Acceptance Criteria:**
  - [ ] All directories created (src/, tests/, docs/, scripts/)
  - [ ] Package structure created (`espn_nfl_mcp/`)
  - [ ] Subdirectories created (api/, schemas/, tools/)
  - [ ] All `__init__.py` files created
  - [ ] `.env.example` file created
- **Deliverables:** Complete directory structure

#### Task 1.1.4: Set up Virtual Environment and Install Dependencies
- **Description:** Create virtual environment and install project dependencies
- **Estimated Time:** 1 hour
- **Dependencies:** Tasks 1.1.2, 1.1.3
- **Acceptance Criteria:**
  - [ ] Virtual environment created
  - [ ] All dependencies installed successfully
  - [ ] Development dependencies installed (pytest, black, mypy, etc.)
  - [ ] Virtual environment activated and tested
- **Deliverables:** Working virtual environment with dependencies

---

### 1.2 Core Infrastructure Modules

#### Task 1.2.1: Implement Error Handling (`errors.py`)
- **Description:** Create custom exception classes for ESPN API errors
- **Estimated Time:** 4 hours
- **Dependencies:** Task 1.1.3
- **Acceptance Criteria:**
  - [ ] `ESPNAPIError` base exception class created
  - [ ] `ESPNRateLimitError` exception class created
  - [ ] `ESPNNotFoundError` exception class created
  - [ ] `ESPNValidationError` exception class created
  - [ ] All exceptions include appropriate error messages
  - [ ] Unit tests written for error classes
- **Deliverables:** `errors.py` module with exception classes and tests

#### Task 1.2.2: Implement Rate Limiter (`rate_limiter.py`)
- **Description:** Create rate limiter class enforcing 1 req/sec per endpoint
- **Estimated Time:** 6 hours
- **Dependencies:** Task 1.1.3
- **Acceptance Criteria:**
  - [ ] `RateLimiter` class implemented
  - [ ] Async support with `asyncio.Lock` per endpoint
  - [ ] Configurable requests per second (default 1.0)
  - [ ] Per-endpoint rate limiting
  - [ ] Proper waiting logic between requests
  - [ ] Unit tests written (including async tests)
- **Deliverables:** `rate_limiter.py` module with tests

#### Task 1.2.3: Implement Cache Manager (`cache.py`)
- **Description:** Create cache manager with TTL-based caching (live, completed, static)
- **Estimated Time:** 6 hours
- **Dependencies:** Task 1.1.3
- **Acceptance Criteria:**
  - [ ] `CacheManager` class implemented
  - [ ] Three cache types: live (30s), completed (5min), static (1hr)
  - [ ] LRU eviction policy
  - [ ] Configurable max size (default 500)
  - [ ] `get()` and `set()` methods implemented
  - [ ] `get_cache_for_type()` helper method
  - [ ] Unit tests written for all cache types
- **Deliverables:** `cache.py` module with tests

#### Task 1.2.4: Implement Base API Client (`api/base.py`)
- **Description:** Create base ESPN API client with retry logic and rate limiting
- **Estimated Time:** 8 hours
- **Dependencies:** Tasks 1.2.1, 1.2.2
- **Acceptance Criteria:**
  - [ ] `ESPNAPIClient` class implemented
  - [ ] Support for three base URLs (site, sports_core, site_web)
  - [ ] Async HTTP client (httpx) configured
  - [ ] Retry logic with exponential backoff (tenacity)
  - [ ] Rate limiter integration
  - [ ] Error handling for 429, 403, 404, 500 responses
  - [ ] Timeout configuration (10 seconds)
  - [ ] Unit tests written (with mocked HTTP responses)
- **Deliverables:** `api/base.py` module with tests

#### Task 1.2.5: Implement Utility Functions (`utils.py`)
- **Description:** Create helper utility functions for common operations
- **Estimated Time:** 4 hours
- **Dependencies:** Task 1.1.3
- **Acceptance Criteria:**
  - [ ] Date normalization functions (today, tomorrow, YYYYMMDD)
  - [ ] Event ID validation function
  - [ ] Team ID validation function
  - [ ] URL building helpers
  - [ ] Response parsing helpers
  - [ ] Unit tests written
- **Deliverables:** `utils.py` module with tests

---

### 1.3 Base Schemas

#### Task 1.3.1: Create Common Schemas (`schemas/common.py`)
- **Description:** Create shared Pydantic schemas (Team, GameStatus, Weather, etc.)
- **Estimated Time:** 6 hours
- **Dependencies:** Task 1.1.3
- **Acceptance Criteria:**
  - [ ] `Team` schema with all fields
  - [ ] `GameStatus` schema with status types
  - [ ] `Weather` schema with optional fields
  - [ ] `Venue` schema
  - [ ] `Player` base schema
  - [ ] All schemas properly typed with Optional fields
  - [ ] Validation tests written
- **Deliverables:** `schemas/common.py` module with tests

---

### 1.4 Testing Infrastructure

#### Task 1.4.1: Set up Testing Framework
- **Description:** Configure pytest, fixtures, and test utilities
- **Estimated Time:** 4 hours
- **Dependencies:** Tasks 1.1.4, 1.2.1-1.2.5
- **Acceptance Criteria:**
  - [ ] `pytest` installed and configured
  - [ ] `pytest-asyncio` configured for async tests
  - [ ] `conftest.py` with shared fixtures
  - [ ] Mock fixtures for ESPN API responses
  - [ ] Test discovery configured
  - [ ] Coverage reporting configured
- **Deliverables:** Working test framework with fixtures

#### Task 1.4.2: Write Infrastructure Unit Tests
- **Description:** Write comprehensive unit tests for all infrastructure modules
- **Estimated Time:** 8 hours
- **Dependencies:** Task 1.4.1
- **Acceptance Criteria:**
  - [ ] Tests for `errors.py` (all exception types)
  - [ ] Tests for `rate_limiter.py` (sync and async)
  - [ ] Tests for `cache.py` (all cache types)
  - [ ] Tests for `api/base.py` (mocked HTTP responses)
  - [ ] Tests for `utils.py` (all utility functions)
  - [ ] Test coverage > 80% for infrastructure
- **Deliverables:** Complete test suite for infrastructure modules

---

## Phase 2: Core Tools (Week 2)

**Goal:** Implement core NFL data tools (scoreboard, summary, standings, team)

**Estimated Duration:** 5 days (40 hours)

### 2.1 Scoreboard Tool

#### Task 2.1.1: Create Scoreboard API Module (`api/scoreboard.py`)
- **Description:** Implement ESPN scoreboard endpoint client
- **Estimated Time:** 4 hours
- **Dependencies:** Task 1.2.4
- **Acceptance Criteria:**
  - [ ] `ScoreboardAPI` class implemented
  - [ ] `get_scoreboard()` method with date/week/season_type params
  - [ ] Date normalization (today, tomorrow, YYYYMMDD)
  - [ ] Query parameter building
  - [ ] Error handling for API failures
  - [ ] Unit tests written
- **Deliverables:** `api/scoreboard.py` module

#### Task 2.1.2: Create Scoreboard Schema (`schemas/scoreboard.py`)
- **Description:** Create Pydantic schemas for scoreboard response
- **Estimated Time:** 3 hours
- **Dependencies:** Task 1.3.1
- **Acceptance Criteria:**
  - [ ] `ScoreboardResponse` schema
  - [ ] `Game` schema with all fields
  - [ ] Weather extraction schema
  - [ ] Schema validation tests written
- **Deliverables:** `schemas/scoreboard.py` module

#### Task 2.1.3: Create Scoreboard Tool (`tools/scoreboard.py`)
- **Description:** Implement MCP tool for scoreboard
- **Estimated Time:** 5 hours
- **Dependencies:** Tasks 2.1.1, 2.1.2
- **Acceptance Criteria:**
  - [ ] `get_tool_definition()` method returns MCP tool schema
  - [ ] `handle()` method processes tool calls
  - [ ] Parameter validation
  - [ ] Cache integration (30s live, 5min completed)
  - [ ] Response normalization
  - [ ] Error handling
  - [ ] Integration tests written
- **Deliverables:** `tools/scoreboard.py` module

---

### 2.2 Summary Tool

#### Task 2.2.1: Create Summary API Module (`api/summary.py`)
- **Description:** Implement ESPN summary endpoint client
- **Estimated Time:** 4 hours
- **Dependencies:** Task 1.2.4
- **Acceptance Criteria:**
  - [ ] `SummaryAPI` class implemented
  - [ ] `get_summary()` method with event_id param
  - [ ] Weather extraction from gameInfo
  - [ ] Top performers extraction
  - [ ] Error handling
  - [ ] Unit tests written
- **Deliverables:** `api/summary.py` module

#### Task 2.2.2: Create Summary Schema (`schemas/summary.py`)
- **Description:** Create Pydantic schemas for summary response
- **Estimated Time:** 4 hours
- **Dependencies:** Task 1.3.1
- **Acceptance Criteria:**
  - [ ] `GameSummaryResponse` schema
  - [ ] `TopPerformer` schema
  - [ ] `TeamStats` schema
  - [ ] `GameInfo` schema with weather
  - [ ] Schema validation tests written
- **Deliverables:** `schemas/summary.py` module

#### Task 2.2.3: Create Summary Tool (`tools/summary.py`)
- **Description:** Implement MCP tool for summary
- **Estimated Time:** 5 hours
- **Dependencies:** Tasks 2.2.1, 2.2.2
- **Acceptance Criteria:**
  - [ ] `get_tool_definition()` method
  - [ ] `handle()` method
  - [ ] Parameter validation
  - [ ] Cache integration (30s live, 5min completed)
  - [ ] Weather extraction and inclusion
  - [ ] Integration tests written
- **Deliverables:** `tools/summary.py` module

---

### 2.3 Standings Tool

#### Task 2.3.1: Create Standings API Module (`api/standings.py`)
- **Description:** Implement ESPN standings endpoint client
- **Estimated Time:** 4 hours
- **Dependencies:** Task 1.2.4
- **Acceptance Criteria:**
  - [ ] `StandingsAPI` class implemented
  - [ ] `get_standings()` method with season/season_type params
  - [ ] Conference/division parsing
  - [ ] Error handling
  - [ ] Unit tests written
- **Deliverables:** `api/standings.py` module

#### Task 2.3.2: Create Standings Schema (`schemas/standings.py`)
- **Description:** Create Pydantic schemas for standings response
- **Estimated Time:** 4 hours
- **Dependencies:** Task 1.3.1
- **Acceptance Criteria:**
  - [ ] `StandingsResponse` schema
  - [ ] `Conference` schema
  - [ ] `Division` schema
  - [ ] `StandingEntry` schema with stats
  - [ ] Schema validation tests written
- **Deliverables:** `schemas/standings.py` module

#### Task 2.3.3: Create Standings Tool (`tools/standings.py`)
- **Description:** Implement MCP tool for standings
- **Estimated Time:** 4 hours
- **Dependencies:** Tasks 2.3.1, 2.3.2
- **Acceptance Criteria:**
  - [ ] `get_tool_definition()` method
  - [ ] `handle()` method
  - [ ] Parameter validation
  - [ ] Cache integration (1 hour static)
  - [ ] Integration tests written
- **Deliverables:** `tools/standings.py` module

---

### 2.4 Team Tool

#### Task 2.4.1: Create Team API Module (`api/team.py`)
- **Description:** Implement ESPN team endpoint client
- **Estimated Time:** 3 hours
- **Dependencies:** Task 1.2.4
- **Acceptance Criteria:**
  - [ ] `TeamAPI` class implemented
  - [ ] `get_team()` method with team_id param
  - [ ] Error handling
  - [ ] Unit tests written
- **Deliverables:** `api/team.py` module

#### Task 2.4.2: Create Team Schema (`schemas/team.py`)
- **Description:** Create Pydantic schemas for team response
- **Estimated Time:** 3 hours
- **Dependencies:** Task 1.3.1
- **Acceptance Criteria:**
  - [ ] `TeamResponse` schema
  - [ ] Enhanced `Team` schema with venue/colors
  - [ ] Schema validation tests written
- **Deliverables:** `schemas/team.py` module

#### Task 2.4.3: Create Team Tool (`tools/team.py`)
- **Description:** Implement MCP tool for team
- **Estimated Time:** 3 hours
- **Dependencies:** Tasks 2.4.1, 2.4.2
- **Acceptance Criteria:**
  - [ ] `get_tool_definition()` method
  - [ ] `handle()` method
  - [ ] Parameter validation
  - [ ] Cache integration (1 hour static)
  - [ ] Integration tests written
- **Deliverables:** `tools/team.py` module

---

## Phase 3: Player & Schedule Tools (Week 3)

**Goal:** Implement player and schedule-related tools (roster, schedule, boxscore)

**Estimated Duration:** 5 days (40 hours)

### 3.1 Roster Tool

#### Task 3.1.1: Create Roster API Module (`api/roster.py`)
- **Description:** Implement ESPN roster endpoint client
- **Estimated Time:** 4 hours
- **Dependencies:** Task 1.2.4
- **Acceptance Criteria:**
  - [ ] `RosterAPI` class implemented
  - [ ] `get_roster()` method with team_id param
  - [ ] Player data extraction
  - [ ] Error handling
  - [ ] Unit tests written
- **Deliverables:** `api/roster.py` module

#### Task 3.1.2: Create Roster Schema (`schemas/roster.py`)
- **Description:** Create Pydantic schemas for roster response
- **Estimated Time:** 4 hours
- **Dependencies:** Task 1.3.1
- **Acceptance Criteria:**
  - [ ] `RosterResponse` schema
  - [ ] `Player` schema with all fields (height, weight, age, experience)
  - [ ] Schema validation tests written
- **Deliverables:** `schemas/roster.py` module

#### Task 3.1.3: Create Roster Tool (`tools/roster.py`)
- **Description:** Implement MCP tool for roster
- **Estimated Time:** 4 hours
- **Dependencies:** Tasks 3.1.1, 3.1.2
- **Acceptance Criteria:**
  - [ ] `get_tool_definition()` method
  - [ ] `handle()` method
  - [ ] Parameter validation
  - [ ] Cache integration (1 hour static)
  - [ ] Integration tests written
- **Deliverables:** `tools/roster.py` module

---

### 3.2 Schedule Tool

#### Task 3.2.1: Create Schedule API Module (`api/schedule.py`)
- **Description:** Implement ESPN schedule endpoint client
- **Estimated Time:** 4 hours
- **Dependencies:** Task 1.2.4
- **Acceptance Criteria:**
  - [ ] `ScheduleAPI` class implemented
  - [ ] `get_schedule()` method with team_id/season/season_type params
  - [ ] Support team-specific or league-wide schedules
  - [ ] Error handling
  - [ ] Unit tests written
- **Deliverables:** `api/schedule.py` module

#### Task 3.2.2: Create Schedule Schema (`schemas/schedule.py`)
- **Description:** Create Pydantic schemas for schedule response
- **Estimated Time:** 4 hours
- **Dependencies:** Task 1.3.1
- **Acceptance Criteria:**
  - [ ] `ScheduleResponse` schema
  - [ ] `ScheduleGame` schema with week/opponent/result
  - [ ] Schema validation tests written
- **Deliverables:** `schemas/schedule.py` module

#### Task 3.2.3: Create Schedule Tool (`tools/schedule.py`)
- **Description:** Implement MCP tool for schedule
- **Estimated Time:** 4 hours
- **Dependencies:** Tasks 3.2.1, 3.2.2
- **Acceptance Criteria:**
  - [ ] `get_tool_definition()` method
  - [ ] `handle()` method
  - [ ] Parameter validation
  - [ ] Cache integration (1 hour static)
  - [ ] Integration tests written
- **Deliverables:** `tools/schedule.py` module

---

### 3.3 Boxscore Tool

#### Task 3.3.1: Create Boxscore API Module (`api/boxscore.py`)
- **Description:** Implement ESPN boxscore endpoint client
- **Estimated Time:** 6 hours
- **Dependencies:** Task 1.2.4, Task 2.2.1
- **Acceptance Criteria:**
  - [ ] `BoxscoreAPI` class implemented
  - [ ] `get_boxscore()` method with event_id param
  - [ ] Extract from summary endpoint or direct boxscore
  - [ ] Player stats extraction (by position)
  - [ ] Team stats extraction
  - [ ] Error handling
  - [ ] Unit tests written
- **Deliverables:** `api/boxscore.py` module

#### Task 3.3.2: Create Boxscore Schema (`schemas/boxscore.py`)
- **Description:** Create Pydantic schemas for boxscore response
- **Estimated Time:** 6 hours
- **Dependencies:** Task 1.3.1
- **Acceptance Criteria:**
  - [ ] `BoxscoreResponse` schema
  - [ ] `PlayerStats` schema (passing, rushing, receiving, defense)
  - [ ] `TeamStats` schema
  - [ ] Position-based stat organization
  - [ ] Schema validation tests written
- **Deliverables:** `schemas/boxscore.py` module

#### Task 3.3.3: Create Boxscore Tool (`tools/boxscore.py`)
- **Description:** Implement MCP tool for boxscore
- **Estimated Time:** 5 hours
- **Dependencies:** Tasks 3.3.1, 3.3.2
- **Acceptance Criteria:**
  - [ ] `get_tool_definition()` method
  - [ ] `handle()` method
  - [ ] Parameter validation
  - [ ] Cache integration (5 minutes completed)
  - [ ] Integration tests written
- **Deliverables:** `tools/boxscore.py` module

---

## Phase 4: Odds & Betting Tools (Week 4)

**Goal:** Implement odds and betting-related tools

**Estimated Duration:** 5 days (40 hours)

### 4.1 Event Odds Tool

#### Task 4.1.1: Research Odds Endpoints
- **Description:** Test and validate ESPN odds endpoints
- **Estimated Time:** 6 hours
- **Dependencies:** Task 1.2.4
- **Acceptance Criteria:**
  - [ ] Odds endpoint URLs validated
  - [ ] Provider list endpoint tested
  - [ ] Provider-specific odds endpoint tested
  - [ ] Response structure documented
  - [ ] Error scenarios identified
- **Deliverables:** Odds endpoint documentation

#### Task 4.1.2: Create Odds Utilities (`utils/odds.py`)
- **Description:** Create odds conversion utilities
- **Estimated Time:** 4 hours
- **Dependencies:** Task 1.2.5
- **Acceptance Criteria:**
  - [ ] American to decimal odds conversion
  - [ ] American to implied probability conversion
  - [ ] Decimal to American odds conversion
  - [ ] Unit tests written
- **Deliverables:** `utils/odds.py` module

#### Task 4.1.3: Create Odds API Module (`api/odds.py`)
- **Description:** Implement ESPN odds endpoint client
- **Estimated Time:** 6 hours
- **Dependencies:** Tasks 4.1.1, 1.2.4
- **Acceptance Criteria:**
  - [ ] `OddsAPI` class implemented
  - [ ] `get_odds()` method with event_id/provider_id params
  - [ ] Multi-provider support
  - [ ] Fallback to provider list if specific provider fails
  - [ ] Opening/current/closing line extraction
  - [ ] Error handling
  - [ ] Unit tests written
- **Deliverables:** `api/odds.py` module

#### Task 4.1.4: Create Odds Schema (`schemas/odds.py`)
- **Description:** Create Pydantic schemas for odds response
- **Estimated Time:** 4 hours
- **Dependencies:** Task 1.3.1
- **Acceptance Criteria:**
  - [ ] `OddsResponse` schema
  - [ ] `TeamOdds` schema
  - [ ] `ProviderOdds` schema
  - [ ] Implied probability fields
  - [ ] Schema validation tests written
- **Deliverables:** `schemas/odds.py` module

#### Task 4.1.5: Create Odds Tool (`tools/odds.py`)
- **Description:** Implement MCP tool for odds
- **Estimated Time:** 6 hours
- **Dependencies:** Tasks 4.1.3, 4.1.4, 4.1.2
- **Acceptance Criteria:**
  - [ ] `get_tool_definition()` method
  - [ ] `handle()` method
  - [ ] Parameter validation
  - [ ] Cache integration (10 seconds - odds change frequently)
  - [ ] Odds conversion integration
  - [ ] Integration tests written
- **Deliverables:** `tools/odds.py` module

---

## Phase 5: Advanced Tools (Week 5)

**Goal:** Implement advanced and experimental tools (weather, news, play-by-play, injuries, highlights)

**Estimated Duration:** 5 days (40 hours)

### 5.1 Weather Tool

#### Task 5.1.1: Create Weather Extraction Utility (`utils/weather.py`)
- **Description:** Create utility to extract weather from game responses
- **Estimated Time:** 4 hours
- **Dependencies:** Task 1.2.5
- **Acceptance Criteria:**
  - [ ] Weather extraction from scoreboard events
  - [ ] Weather extraction from summary gameInfo
  - [ ] Indoor game detection (missing weather)
  - [ ] Unit tests written
- **Deliverables:** `utils/weather.py` module

#### Task 5.1.2: Create Weather Schema (`schemas/weather.py`)
- **Description:** Create Pydantic schemas for weather response
- **Estimated Time:** 2 hours
- **Dependencies:** Task 1.3.1
- **Acceptance Criteria:**
  - [ ] `WeatherResponse` schema (enhances common Weather)
  - [ ] Venue information included
  - [ ] Schema validation tests written
- **Deliverables:** `schemas/weather.py` module

#### Task 5.1.3: Create Weather Tool (`tools/weather.py`)
- **Description:** Implement MCP tool for weather
- **Estimated Time:** 4 hours
- **Dependencies:** Tasks 5.1.1, 5.1.2, 2.2.1
- **Acceptance Criteria:**
  - [ ] `get_tool_definition()` method
  - [ ] `handle()` method
  - [ ] Weather extraction from scoreboard/summary
  - [ ] Indoor game handling (return None gracefully)
  - [ ] Cache integration (30 minutes)
  - [ ] Integration tests written
- **Deliverables:** `tools/weather.py` module

---

### 5.2 News Tool

#### Task 5.2.1: Create News API Module (`api/news.py`)
- **Description:** Implement ESPN news endpoint client
- **Estimated Time:** 4 hours
- **Dependencies:** Task 1.2.4
- **Acceptance Criteria:**
  - [ ] `NewsAPI` class implemented
  - [ ] `get_news()` method with limit param
  - [ ] Article data extraction
  - [ ] Error handling
  - [ ] Unit tests written
- **Deliverables:** `api/news.py` module

#### Task 5.2.2: Create News Schema (`schemas/news.py`)
- **Description:** Create Pydantic schemas for news response
- **Estimated Time:** 3 hours
- **Dependencies:** Task 1.3.1
- **Acceptance Criteria:**
  - [ ] `NewsResponse` schema
  - [ ] `NewsArticle` schema
  - [ ] Schema validation tests written
- **Deliverables:** `schemas/news.py` module

#### Task 5.2.3: Create News Tool (`tools/news.py`)
- **Description:** Implement MCP tool for news
- **Estimated Time:** 3 hours
- **Dependencies:** Tasks 5.2.1, 5.2.2
- **Acceptance Criteria:**
  - [ ] `get_tool_definition()` method
  - [ ] `handle()` method
  - [ ] Parameter validation
  - [ ] Cache integration (5 minutes)
  - [ ] Integration tests written
- **Deliverables:** `tools/news.py` module

---

### 5.3 Play-by-Play Tool

#### Task 5.3.1: Create Play-by-Play API Module (`api/play_by_play.py`)
- **Description:** Implement ESPN play-by-play endpoint client
- **Estimated Time:** 6 hours
- **Dependencies:** Task 1.2.4
- **Acceptance Criteria:**
  - [ ] `PlayByPlayAPI` class implemented
  - [ ] `get_play_by_play()` method with event_id param
  - [ ] Drives and plays extraction
  - [ ] Play details extraction (down, distance, yard line)
  - [ ] Scoring plays identification
  - [ ] Error handling
  - [ ] Unit tests written
- **Deliverables:** `api/play_by_play.py` module

#### Task 5.3.2: Create Play-by-Play Schema (`schemas/play_by_play.py`)
- **Description:** Create Pydantic schemas for play-by-play response
- **Estimated Time:** 5 hours
- **Dependencies:** Task 1.3.1
- **Acceptance Criteria:**
  - [ ] `PlayByPlayResponse` schema
  - [ ] `Drive` schema
  - [ ] `Play` schema with all fields
  - [ ] Schema validation tests written
- **Deliverables:** `schemas/play_by_play.py` module

#### Task 5.3.3: Create Play-by-Play Tool (`tools/play_by_play.py`)
- **Description:** Implement MCP tool for play-by-play
- **Estimated Time:** 4 hours
- **Dependencies:** Tasks 5.3.1, 5.3.2
- **Acceptance Criteria:**
  - [ ] `get_tool_definition()` method
  - [ ] `handle()` method
  - [ ] Parameter validation
  - [ ] Cache integration (5 minutes completed)
  - [ ] Integration tests written
- **Deliverables:** `tools/play_by_play.py` module

---

### 5.4 Injuries Tool (Experimental)

#### Task 5.4.1: Research Injuries Endpoint
- **Description:** Test and validate ESPN injuries endpoint
- **Estimated Time:** 4 hours
- **Dependencies:** Task 1.2.4
- **Acceptance Criteria:**
  - [ ] Injuries endpoint URL validated
  - [ ] Response structure documented
  - [ ] Error scenarios identified (unstable endpoint)
  - [ ] Fallback strategies defined
- **Deliverables:** Injuries endpoint documentation

#### Task 5.4.2: Create Injuries API Module (`api/injuries.py`)
- **Description:** Implement ESPN injuries endpoint client with graceful degradation
- **Estimated Time:** 5 hours
- **Dependencies:** Tasks 5.4.1, 1.2.4
- **Acceptance Criteria:**
  - [ ] `InjuriesAPI` class implemented
  - [ ] `get_injuries()` method with optional team_id param
  - [ ] Graceful error handling (return None if endpoint fails)
  - [ ] Error logging
  - [ ] Unit tests written
- **Deliverables:** `api/injuries.py` module

#### Task 5.4.3: Create Injuries Schema (`schemas/injuries.py`)
- **Description:** Create Pydantic schemas for injuries response
- **Estimated Time:** 3 hours
- **Dependencies:** Task 1.3.1
- **Acceptance Criteria:**
  - [ ] `InjuriesResponse` schema
  - [ ] `Injury` schema with player/injury/status
  - [ ] Schema validation tests written
- **Deliverables:** `schemas/injuries.py` module

#### Task 5.4.4: Create Injuries Tool (`tools/injuries.py`)
- **Description:** Implement MCP tool for injuries with experimental flag
- **Estimated Time:** 4 hours
- **Dependencies:** Tasks 5.4.2, 5.4.3
- **Acceptance Criteria:**
  - [ ] `get_tool_definition()` method (marked as experimental)
  - [ ] `handle()` method
  - [ ] Graceful degradation on errors
  - [ ] Cache integration (1 hour)
  - [ ] Integration tests written
- **Deliverables:** `tools/injuries.py` module

---

### 5.5 Highlights Tool (Experimental)

#### Task 5.5.1: Research Highlights Endpoint
- **Description:** Test and validate ESPN highlights endpoint
- **Estimated Time:** 4 hours
- **Dependencies:** Task 1.2.4
- **Acceptance Criteria:**
  - [ ] Highlights endpoint URL validated
  - [ ] Response structure documented
  - [ ] Error scenarios identified (unstable endpoint)
  - [ ] Fallback strategies defined
- **Deliverables:** Highlights endpoint documentation

#### Task 5.5.2: Create Highlights API Module (`api/highlights.py`)
- **Description:** Implement ESPN highlights endpoint client with graceful degradation
- **Estimated Time:** 5 hours
- **Dependencies:** Tasks 5.5.1, 1.2.4
- **Acceptance Criteria:**
  - [ ] `HighlightsAPI` class implemented
  - [ ] `get_highlights()` method with event_id param
  - [ ] Graceful error handling (return None if endpoint fails)
  - [ ] Error logging
  - [ ] Unit tests written
- **Deliverables:** `api/highlights.py` module

#### Task 5.5.3: Create Highlights Schema (`schemas/highlights.py`)
- **Description:** Create Pydantic schemas for highlights response
- **Estimated Time:** 3 hours
- **Dependencies:** Task 1.3.1
- **Acceptance Criteria:**
  - [ ] `HighlightsResponse` schema
  - [ ] `Video` schema with title/url/thumbnail
  - [ ] Schema validation tests written
- **Deliverables:** `schemas/highlights.py` module

#### Task 5.5.4: Create Highlights Tool (`tools/highlights.py`)
- **Description:** Implement MCP tool for highlights with experimental flag
- **Estimated Time:** 4 hours
- **Dependencies:** Tasks 5.5.2, 5.5.3
- **Acceptance Criteria:**
  - [ ] `get_tool_definition()` method (marked as experimental)
  - [ ] `handle()` method
  - [ ] Graceful degradation on errors
  - [ ] Cache integration (1 hour)
  - [ ] Integration tests written
- **Deliverables:** `tools/highlights.py` module

---

## Phase 6: Additional Data Tools (Week 6)

**Goal:** Implement additional NFL data tools (player_stats, team_stats, depth_chart, transactions)

**Estimated Duration:** 5 days (40 hours)

### 6.1 Player Stats Tool

#### Task 6.1.1: Research Player Stats Endpoint
- **Description:** Test and validate ESPN player statistics endpoint
- **Estimated Time:** 4 hours
- **Dependencies:** Task 1.2.4
- **Acceptance Criteria:**
  - [ ] Player stats endpoint URL validated
  - [ ] Season vs game stats structure documented
  - [ ] Position-based stat availability documented
  - [ ] Error scenarios identified
- **Deliverables:** Player stats endpoint documentation

#### Task 6.1.2: Create Player Stats API Module (`api/player_stats.py`)
- **Description:** Implement ESPN player statistics endpoint client
- **Estimated Time:** 6 hours
- **Dependencies:** Tasks 6.1.1, 1.2.4
- **Acceptance Criteria:**
  - [ ] `PlayerStatsAPI` class implemented
  - [ ] `get_player_stats()` method with athlete_id/season/week params
  - [ ] Support season totals or game-specific stats
  - [ ] Position-based stat extraction (QB, RB, WR, DEF, etc.)
  - [ ] Error handling
  - [ ] Unit tests written
- **Deliverables:** `api/player_stats.py` module

#### Task 6.1.3: Create Player Stats Schema (`schemas/player_stats.py`)
- **Description:** Create Pydantic schemas for player stats response
- **Estimated Time:** 6 hours
- **Dependencies:** Task 1.3.1
- **Acceptance Criteria:**
  - [ ] `PlayerStatsResponse` schema
  - [ ] `PassingStats` schema
  - [ ] `RushingStats` schema
  - [ ] `ReceivingStats` schema
  - [ ] `DefensiveStats` schema
  - [ ] Position-based stat organization
  - [ ] Schema validation tests written
- **Deliverables:** `schemas/player_stats.py` module

#### Task 6.1.4: Create Player Stats Tool (`tools/player_stats.py`)
- **Description:** Implement MCP tool for player stats
- **Estimated Time:** 5 hours
- **Dependencies:** Tasks 6.1.2, 6.1.3
- **Acceptance Criteria:**
  - [ ] `get_tool_definition()` method
  - [ ] `handle()` method
  - [ ] Parameter validation (season/week)
  - [ ] Cache integration (1 hour season, 5min game)
  - [ ] Integration tests written
- **Deliverables:** `tools/player_stats.py` module

---

### 6.2 Team Stats Tool

#### Task 6.2.1: Research Team Stats Endpoint
- **Description:** Test and validate ESPN team statistics endpoint
- **Estimated Time:** 4 hours
- **Dependencies:** Task 1.2.4
- **Acceptance Criteria:**
  - [ ] Team stats endpoint URL validated
  - [ ] Offensive/defensive stats structure documented
  - [ ] Ranking information availability documented
  - [ ] Error scenarios identified
- **Deliverables:** Team stats endpoint documentation

#### Task 6.2.2: Create Team Stats API Module (`api/team_stats.py`)
- **Description:** Implement ESPN team statistics endpoint client
- **Estimated Time:** 6 hours
- **Dependencies:** Tasks 6.2.1, 1.2.4
- **Acceptance Criteria:**
  - [ ] `TeamStatsAPI` class implemented
  - [ ] `get_team_stats()` method with team_id/season/season_type params
  - [ ] Offensive stats extraction
  - [ ] Defensive stats extraction
  - [ ] Rankings extraction
  - [ ] Efficiency metrics extraction (3rd down, red zone)
  - [ ] Error handling
  - [ ] Unit tests written
- **Deliverables:** `api/team_stats.py` module

#### Task 6.2.3: Create Team Stats Schema (`schemas/team_stats.py`)
- **Description:** Create Pydantic schemas for team stats response
- **Estimated Time:** 5 hours
- **Dependencies:** Task 1.3.1
- **Acceptance Criteria:**
  - [ ] `TeamStatsResponse` schema
  - [ ] `OffensiveStats` schema
  - [ ] `DefensiveStats` schema
  - [ ] `Rankings` schema
  - [ ] `EfficiencyMetrics` schema
  - [ ] Schema validation tests written
- **Deliverables:** `schemas/team_stats.py` module

#### Task 6.2.4: Create Team Stats Tool (`tools/team_stats.py`)
- **Description:** Implement MCP tool for team stats
- **Estimated Time:** 5 hours
- **Dependencies:** Tasks 6.2.2, 6.2.3
- **Acceptance Criteria:**
  - [ ] `get_tool_definition()` method
  - [ ] `handle()` method
  - [ ] Parameter validation
  - [ ] Cache integration (1 hour)
  - [ ] Integration tests written
- **Deliverables:** `tools/team_stats.py` module

---

### 6.3 Depth Chart Tool

#### Task 6.3.1: Research Depth Chart Endpoint
- **Description:** Test and validate ESPN depth chart endpoint
- **Estimated Time:** 4 hours
- **Dependencies:** Task 1.2.4
- **Acceptance Criteria:**
  - [ ] Depth chart endpoint URL validated
  - [ ] Position group structure documented
  - [ ] Starter/backup organization documented
  - [ ] Error scenarios identified
- **Deliverables:** Depth chart endpoint documentation

#### Task 6.3.2: Create Depth Chart API Module (`api/depth_chart.py`)
- **Description:** Implement ESPN depth chart endpoint client
- **Estimated Time:** 5 hours
- **Dependencies:** Tasks 6.3.1, 1.2.4
- **Acceptance Criteria:**
  - [ ] `DepthChartAPI` class implemented
  - [ ] `get_depth_chart()` method with team_id/season params
  - [ ] Position group extraction (QB, RB, WR, TE, OL, DL, LB, DB, K, P)
  - [ ] Starter/backup organization
  - [ ] Fallback to roster if depth chart unavailable
  - [ ] Error handling
  - [ ] Unit tests written
- **Deliverables:** `api/depth_chart.py` module

#### Task 6.3.3: Create Depth Chart Schema (`schemas/depth_chart.py`)
- **Description:** Create Pydantic schemas for depth chart response
- **Estimated Time:** 4 hours
- **Dependencies:** Task 1.3.1
- **Acceptance Criteria:**
  - [ ] `DepthChartResponse` schema
  - [ ] `PositionGroup` schema
  - [ ] `DepthEntry` schema (1st string, 2nd string, etc.)
  - [ ] Schema validation tests written
- **Deliverables:** `schemas/depth_chart.py` module

#### Task 6.3.4: Create Depth Chart Tool (`tools/depth_chart.py`)
- **Description:** Implement MCP tool for depth chart
- **Estimated Time:** 4 hours
- **Dependencies:** Tasks 6.3.2, 6.3.3
- **Acceptance Criteria:**
  - [ ] `get_tool_definition()` method
  - [ ] `handle()` method
  - [ ] Parameter validation
  - [ ] Cache integration (1 hour)
  - [ ] Integration tests written
- **Deliverables:** `tools/depth_chart.py` module

---

### 6.4 Transactions Tool

#### Task 6.4.1: Research Transactions Endpoint
- **Description:** Test and validate ESPN transactions endpoint
- **Estimated Time:** 4 hours
- **Dependencies:** Task 1.2.4
- **Acceptance Criteria:**
  - [ ] Transactions endpoint URL validated
  - [ ] Transaction types documented (trade, signing, release, waiver, IR)
  - [ ] Response structure documented
  - [ ] Error scenarios identified
- **Deliverables:** Transactions endpoint documentation

#### Task 6.4.2: Create Transactions API Module (`api/transactions.py`)
- **Description:** Implement ESPN transactions endpoint client
- **Estimated Time:** 5 hours
- **Dependencies:** Tasks 6.4.1, 1.2.4
- **Acceptance Criteria:**
  - [ ] `TransactionsAPI` class implemented
  - [ ] `get_transactions()` method with optional team_id/limit params
  - [ ] Transaction type parsing
  - [ ] Date filtering
  - [ ] Error handling
  - [ ] Unit tests written
- **Deliverables:** `api/transactions.py` module

#### Task 6.4.3: Create Transactions Schema (`schemas/transactions.py`)
- **Description:** Create Pydantic schemas for transactions response
- **Estimated Time:** 4 hours
- **Dependencies:** Task 1.3.1
- **Acceptance Criteria:**
  - [ ] `TransactionsResponse` schema
  - [ ] `Transaction` schema with type/player/teams/date
  - [ ] Transaction type enum
  - [ ] Schema validation tests written
- **Deliverables:** `schemas/transactions.py` module

#### Task 6.4.4: Create Transactions Tool (`tools/transactions.py`)
- **Description:** Implement MCP tool for transactions
- **Estimated Time:** 4 hours
- **Dependencies:** Tasks 6.4.2, 6.4.3
- **Acceptance Criteria:**
  - [ ] `get_tool_definition()` method
  - [ ] `handle()` method
  - [ ] Parameter validation
  - [ ] Cache integration (30 minutes)
  - [ ] Integration tests written
- **Deliverables:** `tools/transactions.py` module

---

## Phase 7: Search & Advanced Tools (Week 7)

**Goal:** Implement search and advanced NFL tools (player_search, draft, venue, matchup_history)

**Estimated Duration:** 5 days (40 hours)

### 7.1 Player Search Tool

#### Task 7.1.1: Research Player Search Options
- **Description:** Test player search endpoint or implement roster filtering
- **Estimated Time:** 4 hours
- **Dependencies:** Task 1.2.4
- **Acceptance Criteria:**
  - [ ] Search endpoint URL validated (if available)
  - [ ] Fallback strategy (roster filtering) defined
  - [ ] Name matching logic designed
  - [ ] Error scenarios identified
- **Deliverables:** Player search strategy documentation

#### Task 7.1.2: Create Player Search Utility (`utils/player_search.py`)
- **Description:** Create player search utility with name matching
- **Estimated Time:** 4 hours
- **Dependencies:** Task 7.1.1, Task 3.1.1
- **Acceptance Criteria:**
  - [ ] Name matching function (partial match)
  - [ ] Case-insensitive search
  - [ ] Team filtering support
  - [ ] Fuzzy matching (optional)
  - [ ] Unit tests written
- **Deliverables:** `utils/player_search.py` module

#### Task 7.1.3: Create Player Search API Module (`api/player_search.py`)
- **Description:** Implement player search endpoint client or roster filtering
- **Estimated Time:** 5 hours
- **Dependencies:** Tasks 7.1.1, 7.1.2, 1.2.4
- **Acceptance Criteria:**
  - [ ] `PlayerSearchAPI` class implemented
  - [ ] `search_players()` method with query/team_id params
  - [ ] Search endpoint integration (if available)
  - [ ] Fallback to roster filtering
  - [ ] Error handling
  - [ ] Unit tests written
- **Deliverables:** `api/player_search.py` module

#### Task 7.1.4: Create Player Search Schema (`schemas/player_search.py`)
- **Description:** Create Pydantic schemas for player search response
- **Estimated Time:** 3 hours
- **Dependencies:** Task 1.3.1
- **Acceptance Criteria:**
  - [ ] `PlayerSearchResponse` schema
  - [ ] `PlayerSearchResult` schema (player + match score)
  - [ ] Schema validation tests written
- **Deliverables:** `schemas/player_search.py` module

#### Task 7.1.5: Create Player Search Tool (`tools/player_search.py`)
- **Description:** Implement MCP tool for player search
- **Estimated Time:** 4 hours
- **Dependencies:** Tasks 7.1.3, 7.1.4
- **Acceptance Criteria:**
  - [ ] `get_tool_definition()` method
  - [ ] `handle()` method
  - [ ] Parameter validation
  - [ ] Cache integration (1 hour)
  - [ ] Integration tests written
- **Deliverables:** `tools/player_search.py` module

---

### 7.2 Draft Tool

#### Task 7.2.1: Research Draft Endpoint
- **Description:** Test and validate ESPN draft endpoint
- **Estimated Time:** 4 hours
- **Dependencies:** Task 1.2.4
- **Acceptance Criteria:**
  - [ ] Draft endpoint URL validated
  - [ ] Draft structure documented (rounds, picks)
  - [ ] Trade information availability documented
  - [ ] Error scenarios identified
- **Deliverables:** Draft endpoint documentation

#### Task 7.2.2: Create Draft API Module (`api/draft.py`)
- **Description:** Implement ESPN draft endpoint client
- **Estimated Time:** 6 hours
- **Dependencies:** Tasks 7.2.1, 1.2.4
- **Acceptance Criteria:**
  - [ ] `DraftAPI` class implemented
  - [ ] `get_draft()` method with year/team_id params
  - [ ] Draft pick organization (by round/pick)
  - [ ] Trade information extraction
  - [ ] Error handling
  - [ ] Unit tests written
- **Deliverables:** `api/draft.py` module

#### Task 7.2.3: Create Draft Schema (`schemas/draft.py`)
- **Description:** Create Pydantic schemas for draft response
- **Estimated Time:** 5 hours
- **Dependencies:** Task 1.3.1
- **Acceptance Criteria:**
  - [ ] `DraftResponse` schema
  - [ ] `DraftPick` schema
  - [ ] `DraftRound` schema
  - [ ] Trade information schema
  - [ ] Schema validation tests written
- **Deliverables:** `schemas/draft.py` module

#### Task 7.2.4: Create Draft Tool (`tools/draft.py`)
- **Description:** Implement MCP tool for draft
- **Estimated Time:** 4 hours
- **Dependencies:** Tasks 7.2.2, 7.2.3
- **Acceptance Criteria:**
  - [ ] `get_tool_definition()` method
  - [ ] `handle()` method
  - [ ] Parameter validation
  - [ ] Cache integration (1 day - draft doesn't change)
  - [ ] Integration tests written
- **Deliverables:** `tools/draft.py` module

---

### 7.3 Venue Tool

#### Task 7.3.1: Research Venue Data Sources
- **Description:** Test venue endpoint or extract from team data
- **Estimated Time:** 4 hours
- **Dependencies:** Task 1.2.4, Task 2.4.1
- **Acceptance Criteria:**
  - [ ] Venue endpoint URL validated (if available)
  - [ ] Venue extraction from team endpoint documented
  - [ ] Stadium information structure documented
  - [ ] Error scenarios identified
- **Deliverables:** Venue data strategy documentation

#### Task 7.3.2: Create Venue Extraction Utility (`utils/venue.py`)
- **Description:** Create utility to extract venue information
- **Estimated Time:** 4 hours
- **Dependencies:** Task 7.3.1
- **Acceptance Criteria:**
  - [ ] Venue extraction from team data
  - [ ] Stadium information parsing
  - [ ] Roof type detection
  - [ ] Unit tests written
- **Deliverables:** `utils/venue.py` module

#### Task 7.3.3: Create Venue API Module (`api/venue.py`)
- **Description:** Implement venue endpoint client or team data extraction
- **Estimated Time:** 5 hours
- **Dependencies:** Tasks 7.3.1, 7.3.2, 1.2.4
- **Acceptance Criteria:**
  - [ ] `VenueAPI` class implemented
  - [ ] `get_venue()` method with venue_id or team_id param
  - [ ] Direct endpoint integration (if available)
  - [ ] Fallback to team endpoint extraction
  - [ ] Error handling
  - [ ] Unit tests written
- **Deliverables:** `api/venue.py` module

#### Task 7.3.4: Create Venue Schema (`schemas/venue.py`)
- **Description:** Create Pydantic schemas for venue response
- **Estimated Time:** 3 hours
- **Dependencies:** Task 1.3.1
- **Acceptance Criteria:**
  - [ ] `VenueResponse` schema
  - [ ] Enhanced `Venue` schema (capacity, surface, roof type)
  - [ ] Address and location fields
  - [ ] Schema validation tests written
- **Deliverables:** `schemas/venue.py` module

#### Task 7.3.5: Create Venue Tool (`tools/venue.py`)
- **Description:** Implement MCP tool for venue
- **Estimated Time:** 4 hours
- **Dependencies:** Tasks 7.3.3, 7.3.4
- **Acceptance Criteria:**
  - [ ] `get_tool_definition()` method
  - [ ] `handle()` method
  - [ ] Parameter validation
  - [ ] Cache integration (1 day - venues rarely change)
  - [ ] Integration tests written
- **Deliverables:** `tools/venue.py` module

---

### 7.4 Matchup History Tool

#### Task 7.4.1: Research Matchup History Data Sources
- **Description:** Test matchup history endpoint or aggregate from schedules
- **Estimated Time:** 5 hours
- **Dependencies:** Task 1.2.4, Task 3.2.1
- **Acceptance Criteria:**
  - [ ] Matchup history endpoint URL validated (if available)
  - [ ] Aggregation strategy from schedules defined
  - [ ] Head-to-head record calculation logic designed
  - [ ] Error scenarios identified
- **Deliverables:** Matchup history strategy documentation

#### Task 7.4.2: Create Matchup History Utility (`utils/matchup_history.py`)
- **Description:** Create utility to aggregate matchup history
- **Estimated Time:** 6 hours
- **Dependencies:** Task 7.4.1, Task 3.2.1
- **Acceptance Criteria:**
  - [ ] Matchup aggregation from team schedules
  - [ ] Head-to-head record calculation
  - [ ] Recent games filtering
  - [ ] Home/away split calculation
  - [ ] Average score calculation
  - [ ] Unit tests written
- **Deliverables:** `utils/matchup_history.py` module

#### Task 7.4.3: Create Matchup History API Module (`api/matchup_history.py`)
- **Description:** Implement matchup history endpoint client or aggregation
- **Estimated Time:** 5 hours
- **Dependencies:** Tasks 7.4.1, 7.4.2, 1.2.4
- **Acceptance Criteria:**
  - [ ] `MatchupHistoryAPI` class implemented
  - [ ] `get_matchup_history()` method with team_id_1/team_id_2/limit params
  - [ ] Direct endpoint integration (if available)
  - [ ] Fallback to schedule aggregation
  - [ ] Error handling
  - [ ] Unit tests written
- **Deliverables:** `api/matchup_history.py` module

#### Task 7.4.4: Create Matchup History Schema (`schemas/matchup_history.py`)
- **Description:** Create Pydantic schemas for matchup history response
- **Estimated Time:** 4 hours
- **Dependencies:** Task 1.3.1
- **Acceptance Criteria:**
  - [ ] `MatchupHistoryResponse` schema
  - [ ] `HeadToHeadRecord` schema
  - [ ] `HistoricalGame` schema
  - [ ] `MatchupStats` schema (averages, splits)
  - [ ] Schema validation tests written
- **Deliverables:** `schemas/matchup_history.py` module

#### Task 7.4.5: Create Matchup History Tool (`tools/matchup_history.py`)
- **Description:** Implement MCP tool for matchup history
- **Estimated Time:** 4 hours
- **Dependencies:** Tasks 7.4.3, 7.4.4
- **Acceptance Criteria:**
  - [ ] `get_tool_definition()` method
  - [ ] `handle()` method
  - [ ] Parameter validation
  - [ ] Cache integration (1 hour - historical data)
  - [ ] Integration tests written
- **Deliverables:** `tools/matchup_history.py` module

---

## Phase 8: Composite Tools & Integration (Week 8)

**Goal:** Implement composite tools and finalize integration

**Estimated Duration:** 5 days (40 hours)

### 8.1 Game Summary Tool (Composite)

#### Task 8.1.1: Design Game Summary Aggregation Logic
- **Description:** Design data aggregation strategy for game summary
- **Estimated Time:** 4 hours
- **Dependencies:** Tasks 2.2.1, 4.1.3, 5.1.1
- **Acceptance Criteria:**
  - [ ] Aggregation flow defined
  - [ ] Data normalization strategy defined
  - [ ] Error handling strategy (partial data) defined
  - [ ] Cache strategy defined
- **Deliverables:** Game summary aggregation design document

#### Task 8.1.2: Create Game Summary Aggregation Utility (`utils/game_summary.py`)
- **Description:** Create utility to aggregate game summary data
- **Estimated Time:** 6 hours
- **Dependencies:** Task 8.1.1
- **Acceptance Criteria:**
  - [ ] Summary data aggregation
  - [ ] Odds data integration (optional)
  - [ ] Weather data integration (optional)
  - [ ] Data normalization
  - [ ] Partial data handling
  - [ ] Unit tests written
- **Deliverables:** `utils/game_summary.py` module

#### Task 8.1.3: Create Game Summary Schema (`schemas/game_summary.py`)
- **Description:** Create Pydantic schemas for aggregated game summary
- **Estimated Time:** 4 hours
- **Dependencies:** Task 1.3.1
- **Acceptance Criteria:**
  - [ ] `GameSummaryAggregateResponse` schema
  - [ ] Optional odds field
  - [ ] Optional weather field
  - [ ] All summary fields included
  - [ ] Schema validation tests written
- **Deliverables:** `schemas/game_summary.py` module

#### Task 8.1.4: Create Game Summary Tool (`tools/game_summary.py`)
- **Description:** Implement MCP tool for aggregated game summary
- **Estimated Time:** 6 hours
- **Dependencies:** Tasks 8.1.2, 8.1.3
- **Acceptance Criteria:**
  - [ ] `get_tool_definition()` method
  - [ ] `handle()` method
  - [ ] Multiple endpoint calls (summary, odds, weather)
  - [ ] Parameter validation (include_odds, include_weather)
  - [ ] Data aggregation
  - [ ] Cache integration (30s live, 5min completed)
  - [ ] Integration tests written
- **Deliverables:** `tools/game_summary.py` module

---

### 8.2 MCP Server Integration

#### Task 8.2.1: Create Main Server File (`server.py`)
- **Description:** Create main MCP server with tool registration
- **Estimated Time:** 6 hours
- **Dependencies:** All tool implementations (Phases 2-7, 8.1.4)
- **Acceptance Criteria:**
  - [ ] MCP Server class initialized
  - [ ] All 22 tools imported
  - [ ] `list_tools()` method implemented
  - [ ] `call_tool()` method with router implemented
  - [ ] Error handling integration
  - [ ] Logging integration
  - [ ] Server startup script
- **Deliverables:** `server.py` module

#### Task 8.2.2: Configure Logging
- **Description:** Set up structured logging for the server
- **Estimated Time:** 4 hours
- **Dependencies:** Task 8.2.1
- **Acceptance Criteria:**
  - [ ] Structured logging configured (structlog/loguru)
  - [ ] Log levels configured
  - [ ] Request/response logging
  - [ ] Error logging
  - [ ] Performance logging
  - [ ] Log format configuration
- **Deliverables:** Logging configuration

#### Task 8.2.3: Integrate Error Handling
- **Description:** Integrate comprehensive error handling across all tools
- **Estimated Time:** 4 hours
- **Dependencies:** Task 8.2.1
- **Acceptance Criteria:**
  - [ ] Error handling in tool router
  - [ ] Error response formatting
  - [ ] Error logging
  - [ ] Graceful degradation
  - [ ] User-friendly error messages
- **Deliverables:** Error handling integration

---

### 8.3 End-to-End Testing

#### Task 8.3.1: Create End-to-End Test Suite
- **Description:** Create comprehensive end-to-end tests for all tools
- **Estimated Time:** 8 hours
- **Dependencies:** Task 8.2.1
- **Acceptance Criteria:**
  - [ ] Test suite for all 22 tools
  - [ ] Real ESPN API calls (with rate limiting)
  - [ ] Response validation
  - [ ] Error scenario tests
  - [ ] Integration test configuration
- **Deliverables:** End-to-end test suite

#### Task 8.3.2: Test Caching Behavior
- **Description:** Test caching across all tools
- **Estimated Time:** 4 hours
- **Dependencies:** Task 8.3.1
- **Acceptance Criteria:**
  - [ ] Cache hit/miss tests
  - [ ] TTL expiration tests
  - [ ] Cache type tests (live/completed/static)
  - [ ] Cache size limit tests
- **Deliverables:** Cache behavior test suite

#### Task 8.3.3: Test Rate Limiting
- **Description:** Test rate limiting enforcement
- **Estimated Time:** 4 hours
- **Dependencies:** Task 8.3.1
- **Acceptance Criteria:**
  - [ ] Rate limit enforcement tests
  - [ ] Per-endpoint rate limiting tests
  - [ ] Concurrent request handling tests
  - [ ] Rate limit recovery tests
- **Deliverables:** Rate limiting test suite

#### Task 8.3.4: Test Error Scenarios
- **Description:** Test error handling across all scenarios
- **Estimated Time:** 6 hours
- **Dependencies:** Task 8.3.1
- **Acceptance Criteria:**
  - [ ] 404 error handling tests
  - [ ] 429 rate limit error tests
  - [ ] 403 forbidden error tests
  - [ ] 500 server error tests
  - [ ] Network error tests
  - [ ] Timeout error tests
  - [ ] Validation error tests
- **Deliverables:** Error scenario test suite

---

## Phase 9: Documentation & Deployment (Week 9)

**Goal:** Complete documentation and prepare for deployment

**Estimated Duration:** 5 days (40 hours)

### 9.1 API Documentation

#### Task 9.1.1: Write Tool Documentation (`docs/api.md`)
- **Description:** Document all 22 MCP tools with examples
- **Estimated Time:** 10 hours
- **Dependencies:** All tool implementations
- **Acceptance Criteria:**
  - [ ] All 22 tools documented
  - [ ] Tool descriptions and parameters
  - [ ] Request/response examples
  - [ ] Usage examples
  - [ ] Error scenarios documented
- **Deliverables:** `docs/api.md`

#### Task 9.1.2: Write Schema Documentation (`docs/schemas.md`)
- **Description:** Document all Pydantic schemas
- **Estimated Time:** 6 hours
- **Dependencies:** All schema implementations
- **Acceptance Criteria:**
  - [ ] All schemas documented
  - [ ] Field descriptions
  - [ ] Type information
  - [ ] Example values
- **Deliverables:** `docs/schemas.md`

---

### 9.2 Usage Documentation

#### Task 9.2.1: Create README (`README.md`)
- **Description:** Create comprehensive README with setup and usage
- **Estimated Time:** 6 hours
- **Dependencies:** Task 9.1.1
- **Acceptance Criteria:**
  - [ ] Project overview
  - [ ] Installation instructions
  - [ ] Quick start guide
  - [ ] Usage examples
  - [ ] Tool list
  - [ ] Configuration guide
  - [ ] Contributing guidelines
- **Deliverables:** `README.md`

#### Task 9.2.2: Create Usage Examples
- **Description:** Create practical usage examples for common scenarios
- **Estimated Time:** 4 hours
- **Dependencies:** Task 9.2.1
- **Acceptance Criteria:**
  - [ ] Basic usage examples
  - [ ] Advanced usage examples
  - [ ] Common workflows
  - [ ] Code snippets
- **Deliverables:** Usage examples document

---

### 9.3 Deployment Documentation

#### Task 9.3.1: Write Deployment Guide (`docs/deployment.md`)
- **Description:** Create deployment guide for production
- **Estimated Time:** 6 hours
- **Dependencies:** Task 9.2.1
- **Acceptance Criteria:**
  - [ ] Production deployment steps
  - [ ] Environment configuration
  - [ ] Docker deployment (optional)
  - [ ] Systemd service setup (optional)
  - [ ] Monitoring and logging setup
  - [ ] Troubleshooting guide
- **Deliverables:** `docs/deployment.md`

#### Task 9.3.2: Create Environment Configuration Template
- **Description:** Create `.env.example` with all configuration options
- **Estimated Time:** 2 hours
- **Dependencies:** Task 9.3.1
- **Acceptance Criteria:**
  - [ ] All environment variables documented
  - [ ] Default values specified
  - [ ] Configuration descriptions
- **Deliverables:** `.env.example` file

---

### 9.4 CI/CD Pipeline

#### Task 9.4.1: Set up CI/CD Pipeline
- **Description:** Configure CI/CD pipeline for automated testing and deployment
- **Estimated Time:** 8 hours
- **Dependencies:** Task 8.3.1
- **Acceptance Criteria:**
  - [ ] CI pipeline configured (GitHub Actions/GitLab CI)
  - [ ] Automated test runs on PRs
  - [ ] Code quality checks (linting, formatting)
  - [ ] Test coverage reporting
  - [ ] Automated deployment (optional)
- **Deliverables:** CI/CD pipeline configuration

---

### 9.5 Performance Optimization

#### Task 9.5.1: Performance Profiling
- **Description:** Profile server performance and identify bottlenecks
- **Estimated Time:** 6 hours
- **Dependencies:** Task 8.2.1
- **Acceptance Criteria:**
  - [ ] Response time profiling
  - [ ] Memory usage profiling
  - [ ] Cache hit rate analysis
  - [ ] Bottleneck identification
  - [ ] Performance report
- **Deliverables:** Performance analysis report

#### Task 9.5.2: Optimize Performance
- **Description:** Implement performance optimizations
- **Estimated Time:** 6 hours
- **Dependencies:** Task 9.5.1
- **Acceptance Criteria:**
  - [ ] Response time optimizations
  - [ ] Memory usage optimizations
  - [ ] Cache optimization
  - [ ] Connection pooling optimization
  - [ ] Performance improvements verified
- **Deliverables:** Optimized codebase

---

### 9.6 Security Review

#### Task 9.6.1: Security Audit
- **Description:** Conduct security audit of the codebase
- **Estimated Time:** 6 hours
- **Dependencies:** Task 8.2.1
- **Acceptance Criteria:**
  - [ ] Input validation review
  - [ ] Error message security review
  - [ ] Rate limiting review
  - [ ] Dependency security review
  - [ ] Security vulnerabilities identified
- **Deliverables:** Security audit report

#### Task 9.6.2: Fix Security Issues
- **Description:** Address identified security vulnerabilities
- **Estimated Time:** 4 hours
- **Dependencies:** Task 9.6.1
- **Acceptance Criteria:**
  - [ ] All security issues fixed
  - [ ] Input validation strengthened
  - [ ] Error messages sanitized
  - [ ] Dependencies updated
- **Deliverables:** Secure codebase

---

### 9.7 Final Testing

#### Task 9.7.1: Final Integration Testing
- **Description:** Comprehensive final testing of entire system
- **Estimated Time:** 8 hours
- **Dependencies:** Tasks 9.5.2, 9.6.2
- **Acceptance Criteria:**
  - [ ] All tools tested end-to-end
  - [ ] All error scenarios tested
  - [ ] Performance benchmarks met
  - [ ] No critical bugs found
- **Deliverables:** Final test report

---

## Summary Statistics

### Total Tasks by Phase

| Phase | Tasks | Estimated Hours |
|-------|-------|----------------|
| Phase 1: Foundation | 15 | 40 |
| Phase 2: Core Tools | 12 | 40 |
| Phase 3: Player & Schedule Tools | 9 | 40 |
| Phase 4: Odds & Betting Tools | 5 | 40 |
| Phase 5: Advanced Tools | 20 | 40 |
| Phase 6: Additional Data Tools | 16 | 40 |
| Phase 7: Search & Advanced Tools | 20 | 40 |
| Phase 8: Composite & Integration | 11 | 40 |
| Phase 9: Documentation & Deployment | 17 | 40 |
| **Total** | **125** | **360 hours (9 weeks)** |

### Task Breakdown by Category

| Category | Count | Percentage |
|----------|-------|------------|
| API Modules | 22 | 17.6% |
| Schemas | 22 | 17.6% |
| Tools | 22 | 17.6% |
| Utilities | 8 | 6.4% |
| Research | 8 | 6.4% |
| Testing | 15 | 12.0% |
| Documentation | 7 | 5.6% |
| Integration | 5 | 4.0% |
| Infrastructure | 5 | 4.0% |
| Deployment | 11 | 8.8% |

---

## Dependencies Overview

### Critical Path

1. **Foundation (Phase 1)** → **All other phases**
2. **Core Tools (Phase 2)** → **Composite Tools (Phase 8)**
3. **All Tools (Phases 2-7)** → **Server Integration (Phase 8)**
4. **Server Integration (Phase 8)** → **Final Testing (Phase 9)**

### Parallel Work Opportunities

- **Phase 2-7:** Tool development can be done in parallel after Phase 1
- **Phase 9:** Documentation can start in parallel with Phase 8
- **Testing:** Can be done incrementally during each phase

---

## Risk Mitigation

### High-Risk Tasks

| Task | Risk | Mitigation |
|------|------|------------|
| ESPN API changes | High | Version pinning, monitoring, graceful degradation |
| Unstable endpoints (injuries, highlights) | Medium | Experimental flags, graceful degradation |
| Rate limiting violations | Medium | Aggressive rate limiting, caching |
| Performance issues | Low | Performance profiling, optimization |

---

**End of Subtasks Breakdown**

*Last Updated: January 2025*
*Total Subtasks: 125*
*Estimated Timeline: 9 weeks (360 hours)*

