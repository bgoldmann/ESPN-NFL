# ESPN NFL MCP Server

A comprehensive Model Context Protocol (MCP) server providing structured access to ESPN's NFL data.

## Overview

The ESPN NFL MCP Server v2.0 provides access to ESPN's NFL data through the Model Context Protocol, enabling AI-powered analysis, betting intelligence, and real-time game data access.

**Features:**
- 31 ESPN NFL MCP tools for comprehensive NFL data access
- 6 The Odds API tools for multi-sportsbook odds comparison (optional)
- Unified API layer with caching and rate limiting
- Schema validation and error handling
- Production-ready deployment

## 📚 Documentation

All documentation is organized in the `docs/` directory. See **[docs/README.md](docs/README.md)** for complete documentation index.

**Quick Links:**
- **[Setup Guide](docs/setup/)** - Installation and Claude Desktop setup
- **[Testing Guide](docs/testing/)** - Testing procedures and results
- **[Docker Guide](docs/docker/)** - Docker deployment instructions
- **[Development](docs/development/)** - Build status and fixes
- **[Configuration](docs/configuration/)** - Configuration examples
- **[Status](docs/status/)** - Project status tracking

## Installation

### Prerequisites

- Python 3.10+
- The Odds API key (optional, for odds comparison tools)
  - Get free API key at: https://the-odds-api.com/
  - Free tier: 500 requests/month
  - Set environment variable: `THE_ODDS_API_KEY=your_api_key_here`

### Prerequisites

- Python 3.10 or higher
- pip or poetry for package management

### Setup

1. **Clone the repository:**
```bash
git clone https://github.com/goldmannllc/espn-nfl-mcp.git
cd espn-nfl-mcp
```

2. **Create virtual environment:**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -e .
```

4. **Install development dependencies (optional):**
```bash
pip install -e ".[dev]"
```

5. **Set up environment variables:**
```bash
cp .env.example .env
# Edit .env with your configuration
```

## Quick Start

```python
from espn_nfl_mcp import app

# Server is ready to use with MCP clients
```

## Available Tools

### Core Tools
- `espn_scoreboard` - Get NFL games with scores and statuses
- `espn_summary` - Get comprehensive game summary with stats
- `espn_standings` - Get league standings by conference and division
- `espn_team` - Get team metadata and information

### Player & Schedule Tools
- `espn_roster` - Get team roster with player information
- `espn_schedule` - Get team or league schedule
- `espn_boxscore` - Get detailed player and team statistics

### Odds & Betting Tools
- `espn_event_odds` - Get betting odds (moneyline, spread, over/under)
- `espn_odds_history` - Get historical odds movement tracking
- `espn_futures` - Get season-long futures betting markets
- `espn_odds_records` - Get team betting records (favorite/underdog, over/under)
- `espn_head_to_head_odds` - Get head-to-head player prop bets
- `espn_team_odds_performance` - Get team historical performance vs. provider odds

### Advanced Tools
- `espn_weather` - Get game weather conditions
- `espn_news` - Get latest NFL news and articles
- `espn_play_by_play` - Get play-by-play data
- `espn_injuries` - Get injury reports
- `espn_highlights` - Get game video highlights

### Additional Data Tools
- `espn_player_stats` - Get individual player statistics
- `espn_team_stats` - Get team performance statistics and rankings
- `espn_depth_chart` - Get team depth charts
- `espn_transactions` - Get player transactions

### Search & Advanced Tools
- `espn_player_search` - Search for players by name
- `espn_draft` - Get NFL draft information
- `espn_venue` - Get stadium/venue information
- `espn_matchup_history` - Get historical matchup data

### Prediction & Analytics Tools
- `espn_win_probabilities` - Get live win probability tracking
- `espn_predictor` - Get game predictions and projections
- `espn_ats_record` - Get against-the-spread records
- `espn_power_index` - Get ESPN FPI team ratings

### Composite Tools
- `espn_game_summary` - Get unified game summary aggregating multiple endpoints

### The Odds API Tools (Optional)
*Requires `THE_ODDS_API_KEY` environment variable. Get free API key at: https://the-odds-api.com/*

- `odds_list_sports` - List available sports from The Odds API
- `odds_get_nfl_odds` - Get current NFL odds from multiple sportsbooks (DraftKings, FanDuel, BetMGM, etc.)
- `odds_get_event_odds` - Get betting odds for a specific NFL game from all sportsbooks
- `odds_get_historical_odds` - Get historical betting odds for completed games (for CLV analysis)
- `odds_compare_sportsbooks` - Compare betting odds across all sportsbooks for a specific game
- `odds_get_best_lines` - Find the best betting odds (highest value) across all sportsbooks

## Configuration

Environment variables (see `.env.example`):

- `ESPN_RATE_LIMIT` - Rate limit in requests per second (default: 1.0)
- `ESPN_TIMEOUT` - Request timeout in seconds (default: 10.0)
- `ESPN_MAX_RETRIES` - Maximum retry attempts (default: 3)
- `CACHE_MAX_SIZE` - Maximum cache entries (default: 500)
- `CACHE_LIVE_TTL` - Live game cache TTL in seconds (default: 30)
- `CACHE_COMPLETED_TTL` - Completed game cache TTL in seconds (default: 300)
- `CACHE_STATIC_TTL` - Static data cache TTL in seconds (default: 3600)
- `THE_ODDS_API_KEY` - The Odds API key (optional, for odds comparison tools)
- `LOG_LEVEL` - Logging level (default: INFO)
- `LOG_FORMAT` - Log format (default: json)

## Docker Deployment

### Quick Start

```bash
# Build and start the server
make build
make up

# View logs
make logs

# Stop the server
make down
```

See [docs/docker/DOCKER.md](docs/docker/DOCKER.md) for complete Docker deployment guide.

### Development with Docker

```bash
# Build development image
make build-dev
make up-dev

# Open shell in container
make shell

# Run tests
make test
```

## Development

### Running Tests

```bash
pytest
```

### Code Quality

```bash
# Format code
black src tests

# Type checking
mypy src

# Linting
ruff check src tests
```

## Documentation

- [API Documentation](docs/api.md)
- [Schema Documentation](docs/schemas.md)
- [Deployment Guide](docs/deployment.md)
- [Implementation Plan](ESPN_NFL_MCP_Server_Implementation_Plan.md)
- [Subtasks Breakdown](ESPN_NFL_MCP_Server_Subtasks.md)

## License

MIT License

## Author

Goldmann LLC

## Version

2.0.0

