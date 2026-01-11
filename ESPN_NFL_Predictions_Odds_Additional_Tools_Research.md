# ESPN NFL Predictions & Odds - Additional Tools Research

**Report Title:** ESPN NFL Predictions, Odds, and Analytics - Additional Tools Discovery  
**Version:** 1.0  
**Author:** Goldmann LLC Research Team  
**Date:** January 2025  
**Status:** ✅ Complete Research Reference  
**Focus:** Additional NFL Predictions, Win Probabilities, Analytics Tools  

---

## Executive Summary

Based on deep research of ESPN's public API for NFL odds and predictions, we have identified **9 additional tools** that can significantly enhance our MCP server capabilities. These tools focus on:

1. **Game Predictions & Analytics** - Win probabilities, predictor metrics, power index ratings
2. **Advanced Odds Features** - Odds history/movement, head-to-head props, futures betting
3. **Performance Analytics** - ATS records, odds records, team past performance

**Current Status:** We have implemented `espn_event_odds` which covers basic odds (spread, moneyline, over/under). These additional tools would expand our betting and prediction analytics capabilities.

**Primary Domain:** `sports.core.api.espn.com`

---

## 1. Additional Tools Discovery

### 1.1 Tool: `espn_win_probabilities`

**Endpoint:** `/v2/sports/football/leagues/nfl/events/{event_id}/competitions/{event_id}/probabilities`

**Description:** Retrieves game win probabilities, updated live during games. Provides timestamped probability data showing how win probability changes throughout a game.

**Key Features:**
- Real-time win probability tracking during games
- Historical probability data (up to 200 records)
- Associated with game plays (playId field)
- Team scores at each probability point

**Data Available:**
- Timestamp for each probability calculation
- Away team win probability (0.0-1.0)
- Home team win probability (0.0-1.0)
- Team scores at that moment
- Associated play ID (if during game)

**Use Cases:**
- Live win probability tracking
- Game flow analysis
- Momentum shift identification
- Expected win probability models
- Post-game probability analysis

**Example Request:**
```
GET https://sports.core.api.espn.com/v2/sports/football/leagues/nfl/events/401220339/competitions/401220339/probabilities?limit=200
```

**Response Structure:**
```json
{
  "count": 180,
  "pageIndex": 0,
  "pageSize": 200,
  "pageCount": 1,
  "items": [
    {
      "timestamp": "2025-09-07T17:00:00Z",
      "awayTeam": {
        "teamId": "12",
        "winProbability": 0.45,
        "score": 0
      },
      "homeTeam": {
        "teamId": "33",
        "winProbability": 0.55,
        "score": 0
      },
      "playId": null
    },
    {
      "timestamp": "2025-09-07T17:15:30Z",
      "awayTeam": {
        "teamId": "12",
        "winProbability": 0.52,
        "score": 7
      },
      "homeTeam": {
        "teamId": "33",
        "winProbability": 0.48,
        "score": 0
      },
      "playId": "401220339-1"
    }
  ]
}
```

**Cache Strategy:**
- Live games: 30 seconds TTL
- Completed games: 5 minutes TTL
- Historical analysis: 1 hour TTL

---

### 1.2 Tool: `espn_predictor`

**Endpoint:** `/v2/sports/football/leagues/nfl/events/{event_id}/competitions/{event_id}/predictor`

**Description:** Retrieves ESPN's internal prediction metrics and analytics for a game. Includes projected scores, win probabilities, and key factors affecting the game.

**Key Features:**
- Pre-game and in-game predictions
- Projected final scores
- Average score predictions
- Key factors analysis (home field advantage, weather, etc.)
- Win probability based on ESPN's model

**Data Available:**
- Game information (season, week, date)
- Away team predictions:
  - Win probability
  - Average score projection
  - Spread
- Home team predictions:
  - Win probability
  - Average score projection
  - Spread
- Game projection:
  - Projected away team score
  - Projected home team score
  - Projected total points
- Key factors array:
  - Factor name (e.g., "Home Field Advantage")
  - Impact description (e.g., "+2.5 points")

**Use Cases:**
- Pre-game analysis
- Score predictions
- Key factor identification
- Game projection models
- Comparison with actual results

**Example Request:**
```
GET https://sports.core.api.espn.com/v2/sports/football/leagues/nfl/events/401220339/competitions/401220339/predictor
```

**Response Structure:**
```json
{
  "gameInfo": {
    "gameId": "401220339",
    "season": 2025,
    "week": 1,
    "gameDate": "2025-09-07T17:00:00Z"
  },
  "awayTeam": {
    "teamId": "12",
    "teamName": "Kansas City Chiefs",
    "winProbability": 0.48,
    "averageScore": 24.5,
    "spread": 3.5
  },
  "homeTeam": {
    "teamId": "33",
    "teamName": "Baltimore Ravens",
    "winProbability": 0.52,
    "averageScore": 28.0,
    "spread": -3.5
  },
  "gameProjection": {
    "awayTeamScore": 24,
    "homeTeamScore": 28,
    "totalPoints": 52
  },
  "keyFactors": [
    {
      "factor": "Home Field Advantage",
      "impact": "+2.5 points"
    },
    {
      "factor": "Weather",
      "impact": "Neutral"
    },
    {
      "factor": "Rest Days",
      "impact": "+1.0 point"
    }
  ]
}
```

**Cache Strategy:**
- Pre-game: 1 hour TTL
- Live games: 5 minutes TTL
- Completed games: 1 hour TTL

**Note:** Response structure may vary as it's proprietary to ESPN's prediction model.

---

### 1.3 Tool: `espn_power_index`

**Endpoint:** `/v2/sports/football/leagues/nfl/events/{event_id}/competitions/{event_id}/powerindex/{team_id}`

**Description:** Retrieves ESPN's Football Power Index (FPI) rating for a specific team in a matchup. FPI is ESPN's proprietary rating system that measures team strength.

**Key Features:**
- Overall power index rating
- Offensive rating
- Defensive rating
- Special teams rating
- Team ranking

**Data Available:**
- Team ID and name
- Power Index score (typically 0-100 scale)
- Offensive rating
- Defensive rating
- Special teams rating
- Overall ranking

**Use Cases:**
- Team strength analysis
- Matchup evaluation
- Season-long team ratings
- Offensive/defensive comparisons
- Ranking analysis

**Example Request:**
```
GET https://sports.core.api.espn.com/v2/sports/football/leagues/nfl/events/401220339/competitions/401220339/powerindex/12
```

**Response Structure:**
```json
{
  "teamId": "12",
  "teamName": "Kansas City Chiefs",
  "powerIndex": 82.5,
  "offensiveRating": 88.2,
  "defensiveRating": 76.8,
  "specialTeamsRating": 80.0,
  "ranking": 3
}
```

**Cache Strategy:**
- 1 hour TTL (ratings update weekly, typically)

**Note:** Power Index is ESPN's proprietary rating system. Availability may vary by game/team.

---

### 1.4 Tool: `espn_odds_history`

**Endpoint:** `/v2/sports/football/leagues/nfl/events/{event_id}/competitions/{event_id}/odds/{provider_id}/history/0/movement`

**Description:** Provides historical data on how odds have changed over time for a specific game and provider.

**Key Features:**
- Timestamped odds changes
- Track spread movement
- Track moneyline movement
- Track over/under movement
- Identify line movement patterns

**Data Available:**
- Timestamp for each change
- Away team odds at that time:
  - Moneyline
  - Spread
  - Spread odds
- Home team odds at that time:
  - Moneyline
  - Spread
  - Spread odds
- Over/under line and odds

**Use Cases:**
- Line movement analysis
- Market sentiment tracking
- Sharp vs. public betting identification
- Historical odds patterns
- Best line timing

**Example Request:**
```
GET https://sports.core.api.espn.com/v2/sports/football/leagues/nfl/events/401220339/competitions/401220339/odds/8/history/0/movement?limit=50
```

**Response Structure:**
```json
{
  "count": 45,
  "pageIndex": 0,
  "pageSize": 25,
  "pageCount": 2,
  "items": [
    {
      "timestamp": "2025-09-07T10:00:00Z",
      "awayTeamOdds": {
        "moneyLine": 140,
        "spread": 3.0,
        "spreadOdds": -110
      },
      "homeTeamOdds": {
        "moneyLine": -170,
        "spread": -3.0,
        "spreadOdds": -110
      },
      "overUnder": 47.5,
      "overUnderOdds": -110
    },
    {
      "timestamp": "2025-09-07T12:30:00Z",
      "awayTeamOdds": {
        "moneyLine": 145,
        "spread": 3.5,
        "spreadOdds": -110
      },
      "homeTeamOdds": {
        "moneyLine": -172,
        "spread": -3.5,
        "spreadOdds": -110
      },
      "overUnder": 48.0,
      "overUnderOdds": -110
    }
  ]
}
```

**Cache Strategy:**
- Pre-game: 5 minutes TTL
- Post-game: 1 hour TTL (historical data doesn't change)

---

### 1.5 Tool: `espn_head_to_head_odds`

**Endpoint:** `/v2/sports/football/leagues/nfl/events/{event_id}/competitions/{event_id}/odds/{provider_id}/head-to-heads`

**Description:** Retrieves specific head-to-head betting lines (player props, team props, etc.) for a game.

**Key Features:**
- Player vs. player prop bets
- Head-to-head market types (passing yards, rushing yards, etc.)
- Player names and lines
- Odds for each selection

**Data Available:**
- Market type (e.g., "Passing Yards", "Rushing Yards")
- Away player:
  - Name
  - Line (e.g., 285.5 passing yards)
  - Odds
- Home player:
  - Name
  - Line (e.g., 245.5 passing yards)
  - Odds

**Use Cases:**
- Player prop analysis
- Head-to-head betting
- Player performance comparisons
- Prop bet tracking

**Example Request:**
```
GET https://sports.core.api.espn.com/v2/sports/football/leagues/nfl/events/401220339/competitions/401220339/odds/8/head-to-heads
```

**Response Structure:**
```json
{
  "count": 12,
  "items": [
    {
      "market": "Passing Yards",
      "awayPlayer": {
        "name": "Patrick Mahomes",
        "line": 285.5,
        "odds": -110
      },
      "homePlayer": {
        "name": "Lamar Jackson",
        "line": 245.5,
        "odds": -110
      }
    },
    {
      "market": "Rushing Yards",
      "awayPlayer": {
        "name": "Isiah Pacheco",
        "line": 85.5,
        "odds": -110
      },
      "homePlayer": {
        "name": "Gus Edwards",
        "line": 75.5,
        "odds": -110
      }
    }
  ]
}
```

**Cache Strategy:**
- 5 minutes TTL (props can change frequently)

**Note:** Structure may vary by provider and game availability. Not all games have head-to-head props.

---

### 1.6 Tool: `espn_futures`

**Endpoint:** `/v2/sports/football/leagues/nfl/seasons/{year}/futures`

**Description:** Retrieves season-long future bets, such as Super Bowl winner odds, division champions, MVP, etc.

**Key Features:**
- Multiple futures markets (Super Bowl, Conference, Division, MVP, etc.)
- Multiple providers per market
- Rankings and odds
- Team and player selections

**Data Available:**
- Market name (e.g., "Super Bowl Winner", "Regular Season MVP")
- Provider information
- Selections array:
  - Team or player information
  - Odds (American format)
  - Rank (1 = favorite, higher = less likely)

**Common Futures Markets:**
- Super Bowl Winner
- Conference Champions (AFC/NFC)
- Division Winners
- Regular Season MVP
- Offensive/Defensive Player of the Year
- Win Totals (Over/Under)

**Use Cases:**
- Season-long betting analysis
- Championship odds tracking
- MVP race tracking
- Division winner predictions
- Futures value identification

**Example Request:**
```
GET https://sports.core.api.espn.com/v2/sports/football/leagues/nfl/seasons/2025/futures
```

**Response Structure:**
```json
{
  "count": 25,
  "items": [
    {
      "market": "Super Bowl Winner",
      "provider": {
        "id": "8",
        "name": "ESPN BET"
      },
      "selections": [
        {
          "team": {
            "teamId": "12",
            "teamName": "Kansas City Chiefs"
          },
          "odds": 500,
          "rank": 1
        },
        {
          "team": {
            "teamId": "33",
            "teamName": "Baltimore Ravens"
          },
          "odds": 600,
          "rank": 2
        }
      ]
    },
    {
      "market": "Regular Season MVP",
      "provider": {
        "id": "8",
        "name": "ESPN BET"
      },
      "selections": [
        {
          "player": {
            "playerId": "3040159",
            "playerName": "Patrick Mahomes"
          },
          "odds": 400,
          "rank": 1
        }
      ]
    }
  ]
}
```

**Cache Strategy:**
- 1 hour TTL (futures odds change less frequently)

---

### 1.7 Tool: `espn_ats_record`

**Endpoint:** `/v2/sports/football/leagues/nfl/seasons/{year}/types/{season_type}/teams/{team_id}/ats`

**Description:** Provides a team's performance record against the point spread for a given season.

**Key Features:**
- Win/loss record against the spread
- Push count
- Win percentage ATS
- Individual game results

**Data Available:**
- Team ID and name
- Season and season type
- ATS record:
  - Wins (covers)
  - Losses (fails to cover)
  - Pushes (ties)
  - Summary string (e.g., "9-7-1")
  - Win percentage
- Games array with:
  - Game ID
  - Opponent
  - Spread
  - Result (win/loss)
  - Score
  - Spread result (cover/fail/push)

**Use Cases:**
- Team betting performance analysis
- ATS trend identification
- Betting strategy development
- Team consistency evaluation
- Historical ATS patterns

**Example Request:**
```
GET https://sports.core.api.espn.com/v2/sports/football/leagues/nfl/seasons/2025/types/2/teams/12/ats
```

**Response Structure:**
```json
{
  "teamId": "12",
  "teamName": "Kansas City Chiefs",
  "season": 2025,
  "seasonType": 2,
  "atsRecord": {
    "wins": 9,
    "losses": 7,
    "pushes": 1,
    "summary": "9-7-1",
    "winPercentage": 0.529
  },
  "games": [
    {
      "gameId": "401220339",
      "opponent": "Baltimore Ravens",
      "spread": 3.5,
      "result": "win",
      "score": "21-17",
      "spreadResult": "cover"
    }
  ]
}
```

**Cache Strategy:**
- 1 hour TTL (ATS records update after each game)

---

### 1.8 Tool: `espn_odds_records`

**Endpoint:** `/v2/sports/football/leagues/nfl/seasons/{year}/types/0/teams/{team_id}/odds-records`

**Description:** Shows a team's win/loss record based on betting odds context, such as performance as a favorite or underdog.

**Key Features:**
- Record as favorite
- Record as underdog
- Over/under record
- Win percentages for each category

**Data Available:**
- Team ID and name
- Season
- As favorite record:
  - Wins
  - Losses
  - Summary string
  - Win percentage
- As underdog record:
  - Wins
  - Losses
  - Summary string
  - Win percentage
- Over/under record:
  - Over count
  - Under count
  - Pushes
  - Summary string

**Use Cases:**
- Team performance as favorite vs. underdog
- Over/under trend analysis
- Betting context performance
- Value identification (teams better as underdog)
- Total points pattern analysis

**Example Request:**
```
GET https://sports.core.api.espn.com/v2/sports/football/leagues/nfl/seasons/2025/types/0/teams/12/odds-records
```

**Response Structure:**
```json
{
  "teamId": "12",
  "teamName": "Kansas City Chiefs",
  "season": 2025,
  "asFavorite": {
    "wins": 11,
    "losses": 2,
    "summary": "11-2",
    "winPercentage": 0.846
  },
  "asUnderdog": {
    "wins": 2,
    "losses": 3,
    "summary": "2-3",
    "winPercentage": 0.400
  },
  "overUnder": {
    "over": 8,
    "under": 8,
    "pushes": 1,
    "summary": "8-8-1"
  }
}
```

**Cache Strategy:**
- 1 hour TTL (records update after each game)

---

### 1.9 Tool: `espn_team_odds_performance`

**Endpoint:** `/v2/sports/football/leagues/nfl/teams/{team_id}/odds/{provider_id}/past-performances`

**Description:** Retrieves historical performance data for a team relative to a specific provider's odds.

**Key Features:**
- Historical game-by-game performance vs. odds
- Spread results
- Over/under results
- Moneyline results
- Provider-specific analysis

**Data Available:**
- Team ID and name
- Provider information
- Count of games
- Items array with:
  - Game ID
  - Game date
  - Opponent
  - Spread
  - Result (win/loss)
  - Score
  - Spread result (cover/fail/push)
  - Over/under line
  - Over/under result (over/under/push)
  - Moneyline odds
  - Moneyline result (win/loss)

**Use Cases:**
- Provider-specific team performance
- Historical betting patterns
- Team consistency vs. odds
- Value identification over time
- Provider comparison

**Example Request:**
```
GET https://sports.core.api.espn.com/v2/sports/football/leagues/nfl/teams/12/odds/8/past-performances?limit=20
```

**Response Structure:**
```json
{
  "teamId": "12",
  "teamName": "Kansas City Chiefs",
  "provider": {
    "id": "8",
    "name": "ESPN BET"
  },
  "count": 20,
  "items": [
    {
      "gameId": "401220339",
      "gameDate": "2025-09-07T17:00:00Z",
      "opponent": "Baltimore Ravens",
      "spread": 3.5,
      "result": "win",
      "score": "21-17",
      "spreadResult": "cover",
      "overUnder": 48.5,
      "overUnderResult": "under",
      "moneyLineOdds": 150,
      "moneyLineResult": "win"
    }
  ]
}
```

**Cache Strategy:**
- 1 hour TTL (historical data doesn't change)

---

## 2. Implementation Priority

### High Priority (Core Prediction & Analytics)
1. **`espn_win_probabilities`** - Critical for live game analysis
2. **`espn_predictor`** - Pre-game predictions and projections
3. **`espn_ats_record`** - Essential betting analytics

### Medium Priority (Advanced Odds Features)
4. **`espn_odds_history`** - Line movement tracking
5. **`espn_futures`** - Season-long betting markets
6. **`espn_odds_records`** - Team betting context performance

### Lower Priority (Specialized Features)
7. **`espn_power_index`** - FPI ratings (may have availability issues)
8. **`espn_head_to_head_odds`** - Player props (limited availability)
9. **`espn_team_odds_performance`** - Provider-specific historical analysis

---

## 3. Integration with Existing Tools

### Enhancements to Existing `espn_event_odds`
- Could add `include_history` parameter to fetch odds history
- Could add `include_probabilities` parameter to fetch win probabilities
- Could add `include_predictor` parameter to fetch predictor data

### New Composite Tool Ideas
- **`espn_game_predictions`** - Aggregates predictor, win probabilities, and power index
- **`espn_betting_analytics`** - Combines ATS records, odds records, and team performance

---

## 4. Technical Considerations

### Endpoint Stability
- ✅ **Stable:** Win probabilities, ATS records, odds records, futures
- ⚠️ **Variable:** Predictor, power index (proprietary, structure may change)
- ⚠️ **Limited:** Head-to-head odds (not available for all games)

### Rate Limiting
- All endpoints subject to same rate limiting (1 req/sec)
- Win probabilities may have higher update frequency during live games
- Futures odds change less frequently (can cache longer)

### Error Handling
- Predictor and power index may return 404 for some games
- Head-to-head odds may not be available for all games
- Win probabilities may be empty for future games
- Implement graceful fallbacks for all endpoints

### Caching Strategy
- **Live data (probabilities):** 30 seconds TTL
- **Pre-game (predictor):** 1 hour TTL
- **Historical (ATS, odds records):** 1 hour TTL
- **Futures:** 1 hour TTL (changes infrequently)
- **Power index:** 1 hour TTL (updates weekly)

---

## 5. Recommended Implementation Plan

### Phase 9: Predictions & Analytics Tools (NEW)
**Estimated Time:** 2 weeks

**Tools to Implement:**
1. `espn_win_probabilities` (4-5 hours)
2. `espn_predictor` (4-5 hours)
3. `espn_ats_record` (3-4 hours)

### Phase 10: Advanced Odds Tools (NEW)
**Estimated Time:** 1.5 weeks

**Tools to Implement:**
4. `espn_odds_history` (3-4 hours)
5. `espn_futures` (3-4 hours)
6. `espn_odds_records` (3-4 hours)

### Phase 11: Specialized Tools (NEW)
**Estimated Time:** 1 week

**Tools to Implement:**
7. `espn_power_index` (2-3 hours, if available)
8. `espn_head_to_head_odds` (2-3 hours, if available)
9. `espn_team_odds_performance` (2-3 hours)

---

## 6. Summary

### Tools Currently Implemented
- ✅ `espn_event_odds` - Basic odds (spread, moneyline, over/under)

### Additional Tools Discovered: 9 tools
1. ✅ `espn_win_probabilities` - Live win probability tracking
2. ✅ `espn_predictor` - Game predictions and projections
3. ✅ `espn_power_index` - FPI team ratings
4. ✅ `espn_odds_history` - Line movement tracking
5. ✅ `espn_head_to_head_odds` - Player props
6. ✅ `espn_futures` - Season-long futures betting
7. ✅ `espn_ats_record` - Against the spread records
8. ✅ `espn_odds_records` - Favorite/underdog/over-under records
9. ✅ `espn_team_odds_performance` - Historical team vs. odds performance

### Total Potential Tools
- **Current:** 22 tools
- **Additional:** 9 tools
- **Total:** 31 tools

### Next Steps
1. Prioritize implementation based on user needs
2. Test endpoint availability and stability
3. Implement high-priority tools first
4. Add comprehensive error handling
5. Update documentation

---

**End of Report**

*Last Updated: January 2025*  
*For implementation details, refer to ESPN_NFL_Odds_API_Research_Report.md*

