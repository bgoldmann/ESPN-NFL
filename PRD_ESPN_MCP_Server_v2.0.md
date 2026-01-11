# PRD.md — ESPN NFL MCP Server (v2.0)

**Project Title:** ESPN NFL Model Context Protocol (MCP) Server  
**Version:** 2.0  
**Author:** Goldmann LLC  
**Date:** January 2025  
**Status:** ✅ Research Extended + Implementation Ready  
**Repository:** `espn-nfl-mcp`  

---

## 1. Overview

The ESPN NFL MCP Server v2.0 provides ESPN public API integration for NFL (National Football League) data under the Model Context Protocol (MCP).  
This version introduces **14 tools**, normalized schemas, and data aggregation capabilities across NFL scoreboards, odds, teams, schedules, box scores, athletes, injuries, weather, and more.

The goal: a unified, cache-optimized, AI-ready NFL API layer compatible with ProbWin.ai, SportsGameApp, and other LLM-based analytics engines.

---

## 2. Complete Tool List (v2.0)

| Tool | Description | API Source | Status |
|------|--------------|-------------|--------|
| `espn_scoreboard` | NFL games with scores and statuses | site.api.espn.com | ✅ |
| `espn_event_odds` | NFL betting lines (moneyline/spread/ou) | sports.core.api.espn.com | ✅ |
| `espn_play_by_play` | NFL play-by-play per event | site.web.api.espn.com | ✅ |
| `espn_team` | NFL team metadata | sports.core.api.espn.com | ✅ |
| `espn_standings` | NFL league standings (conference/division) | site.api.espn.com | ✅ |
| `espn_news` | Latest NFL news/articles | site.api.espn.com | 🆕 |
| `espn_summary` | NFL event-level summary stats | site.api.espn.com | 🆕 |
| `espn_boxscore` | Detailed NFL player/team stats | core event.boxscore ref | 🆕 |
| `espn_roster` | NFL team player roster | site.api.espn.com | 🆕 |
| `espn_schedule` | NFL team/league schedule | site.api.espn.com | 🆕 |
| `espn_injuries` | NFL injury reports | site.api.espn.com | 🧪 |
| `espn_highlights` | NFL game video clips | site.api.espn.com | 🧪 |
| `espn_weather` | NFL game weather conditions | site.api.espn.com | 🆕 |
| `espn_game_summary` | Unified NFL summary aggregator | internal composite | 🧠 |

---

## 3. Example Schemas

### 3.1 `espn_scoreboard`
```json
{
  "date": "2025-09-07",
  "games": [{
    "event_id": "401220339",
    "sport": "football",
    "league": "nfl",
    "name": "Kansas City Chiefs vs Baltimore Ravens",
    "status": {"type": "STATUS_FINAL", "detail": "Final"},
    "home_team": {"name": "Ravens", "score": 21},
    "away_team": {"name": "Chiefs", "score": 17},
    "week": 1,
    "season_type": "regular"
  }]
}
```

### 3.2 `espn_event_odds`
```json
{
  "event_id": "401220339",
  "bookmakers": [{
    "provider": "ESPN BET",
    "spread": -3.5,
    "over_under": 48.5,
    "home_team": {"moneyline": -175, "spread_odds": -110},
    "away_team": {"moneyline": 150, "spread_odds": -110}
  }]
}
```

### 3.3 `espn_summary`
```json
{
  "event_id": "401220339",
  "final_score": "21-17",
  "leaders": {
    "home": {"name": "Lamar Jackson", "pass_yds": 267, "rush_yds": 54, "tds": 2},
    "away": {"name": "Patrick Mahomes", "pass_yds": 298, "rush_yds": 18, "tds": 1}
  },
  "team_stats": {
    "home": {"total_yds": 385, "rushing_yds": 185, "passing_yds": 200},
    "away": {"total_yds": 342, "rushing_yds": 98, "passing_yds": 244}
  }
}
```

### 3.4 `espn_boxscore`
```json
{
  "event_id": "401220339",
  "teams": [{
    "team_id": "12",
    "name": "Kansas City Chiefs",
    "players": [
      {
        "name": "Patrick Mahomes",
        "position": "QB",
        "stats": {
          "pass_yds": 298,
          "pass_tds": 1,
          "rush_yds": 18,
          "rush_tds": 0,
          "int": 1,
          "rating": 95.2
        }
      }
    ],
    "team_stats": {
      "total_yds": 342,
      "rushing_yds": 98,
      "passing_yds": 244,
      "turnovers": 2
    }
  }]
}
```

### 3.5 `espn_roster`
```json
{
  "team_id": "12",
  "team_name": "Kansas City Chiefs",
  "roster": [{
    "athlete_id": "3040159",
    "name": "Patrick Mahomes",
    "position": "QB",
    "jersey": "15",
    "status": "Active",
    "height": "6'3\"",
    "weight": 230,
    "age": 29,
    "experience": 7
  }]
}
```

### 3.6 `espn_schedule`
```json
{
  "team_id": "12",
  "team_name": "Kansas City Chiefs",
  "season": 2025,
  "schedule": [{
    "event_id": "401220339",
    "date": "2025-09-07T17:00:00Z",
    "week": 1,
    "opponent": "Baltimore Ravens",
    "opponent_id": "33",
    "home_away": "away",
    "status": "FINAL",
    "result": "L",
    "score": "17-21"
  }]
}
```

### 3.7 `espn_injuries`
```json
{
  "league": "nfl",
  "team_id": "4",
  "team_name": "Cincinnati Bengals",
  "injuries": [{
    "player_name": "Joe Burrow",
    "player_id": "3139478",
    "position": "QB",
    "injury": "Wrist sprain",
    "status": "Out",
    "date": "2025-09-15"
  }]
}
```

### 3.8 `espn_highlights`
```json
{
  "event_id": "401220339",
  "videos": [{
    "title": "Mahomes throws TD pass to Kelce",
    "duration": 45,
    "thumbnail": "https://a.espncdn.com/video/mahomes-kelce.jpg",
    "url": "https://www.espn.com/video/clip/_/id/401220339"
  }]
}
```

### 3.9 `espn_weather`
```json
{
  "event_id": "401220339",
  "venue": "M&T Bank Stadium",
  "weather": {
    "displayName": "Sunny",
    "temperature": 78,
    "highTemperature": 82,
    "windSpeed": 5,
    "windDirection": "NE",
    "conditionId": "1"
  }
}
```

### 3.10 `espn_game_summary`
```json
{
  "event_id": "401220339",
  "sport": "football",
  "league": "nfl",
  "week": 1,
  "summary": {
    "winner": "Baltimore Ravens",
    "final_score": "21-17",
    "top_performers": [
      {"name": "Lamar Jackson", "stat": "267 pass yds, 2 TDs"},
      {"name": "Patrick Mahomes", "stat": "298 pass yds, 1 TD"}
    ],
    "weather": {"condition": "Sunny", "temperature": 78},
    "odds": {"home_ml": -175, "away_ml": 150, "spread": -3.5}
  }
}
```

---

## 4. Error Handling
- Graceful degradation for unstable endpoints (injuries, highlights)
- Zod schema validation with error messages
- Cached fallback (30s LRU for live data, 5min for static data)
- Exponential backoff for ESPN 429/403 responses
- NFL-specific error handling for missing weather data (indoor games)

---

## 5. Caching & Rate Control
| Setting | Value |
|----------|--------|
| Cache TTL (Live Games) | 30 seconds |
| Cache TTL (Completed Games) | 5 minutes |
| Cache TTL (Static Data) | 1 hour |
| Max Entries | 500 |
| Rate Limit | 1 req/sec per endpoint |
| Fallback | Use cached JSON |

---

## 6. Integration & AI Usage
Ideal for:
- ProbWin.ai NFL prediction pipelines
- n8n / LangGraph agents for NFL analysis
- NFL sports dashboards and fantasy football tools
- AI commentary generation (NFL game summaries, betting analysis)
- NFL betting intelligence and strategy automation

---

## 7. References
- ESPN Public APIs (unofficial): site.api.espn.com / sports.core.api.espn.com / site.web.api.espn.com
- Model Context Protocol SDK: https://github.com/modelcontextprotocol/sdk
- Community Docs: https://github.com/pseudo-r/Public-ESPN-API
- NFL Research Reports: ESPN_NFL_API_Research_Report.md, ESPN_NFL_Odds_API_Research_Report.md, ESPN_NFL_Weather_API_Research_Report.md
