# ESPN NFL Odds API - Deep Research Report

**Report Title:** ESPN NFL Betting Odds Public API Comprehensive Research  
**Version:** 1.0  
**Author:** Goldmann LLC Research Team  
**Date:** January 2025  
**Status:** ✅ Complete Research Reference  
**Focus:** NFL Betting Odds, Moneyline, Spread, Over/Under, Futures  

---

## Executive Summary

This comprehensive research report documents ESPN's public API specifically for NFL betting odds data. ESPN does **not** officially document or support a public API, but odds endpoints are accessible through the `sports.core.api.espn.com` domain without authentication.

**Key Finding:** The API provides access to multiple betting providers, odds history, win probabilities, futures betting, and team performance records against betting lines. However, the unofficial nature requires robust error handling and rate limiting strategies.

**Primary Domain:** `sports.core.api.espn.com`

---

## 1. API Base URL & Domain

### 1.1 Primary Domain

**Base URL:** `https://sports.core.api.espn.com`

**API Version:** `v2`

**Sport/League Path:** `/sports/football/leagues/nfl`

### 1.2 Base Path Structure

```
Base Pattern: /v2/sports/football/leagues/nfl/{endpoint}
```

**Example:**
```
https://sports.core.api.espn.com/v2/sports/football/leagues/nfl/events/{event_id}/competitions/{event_id}/odds
```

---

## 2. Complete Odds Endpoints Reference

### 2.1 List Odds Providers

**Endpoint:** `/v2/sports/football/leagues/nfl/events/{event_id}/competitions/{event_id}/odds`

**Description:** Retrieves list of available odds providers for a specific NFL game.

**HTTP Method:** `GET`

**Parameters:**
- `event_id` (path, required): Unique identifier for the NFL event/game

**Example Request:**
```
GET https://sports.core.api.espn.com/v2/sports/football/leagues/nfl/events/401220339/competitions/401220339/odds
```

**Response Structure:**
```json
{
  "count": 5,
  "pageIndex": 0,
  "pageSize": 25,
  "pageCount": 1,
  "items": [
    {
      "$ref": "http://sports.core.api.espn.com/v2/sports/football/leagues/nfl/events/401220339/competitions/401220339/odds/8?lang=en&region=us"
    },
    {
      "$ref": "http://sports.core.api.espn.com/v2/sports/football/leagues/nfl/events/401220339/competitions/401220339/odds/38?lang=en&region=us"
    },
    {
      "$ref": "http://sports.core.api.espn.com/v2/sports/football/leagues/nfl/events/401220339/competitions/401220339/odds/31?lang=en&region=us"
    }
  ]
}
```

**Note:** The `$ref` URLs point to specific provider odds endpoints. Extract provider IDs from the URL path.

---

### 2.2 Odds from Specific Provider

**Endpoint:** `/v2/sports/football/leagues/nfl/events/{event_id}/competitions/{event_id}/odds/{provider_id}`

**Description:** Retrieves complete odds data from a single betting provider for a specific game.

**HTTP Method:** `GET`

**Parameters:**
- `event_id` (path, required): Unique identifier for the NFL event
- `provider_id` (path, required): Betting provider identifier (see Provider IDs section)

**Query Parameters:**
- `lang` (optional): Language code (default: `en`)
- `region` (optional): Region code (default: `us`)

**Example Request:**
```
GET https://sports.core.api.espn.com/v2/sports/football/leagues/nfl/events/401220339/competitions/401220339/odds/8?lang=en&region=us
```

**Response Structure:**
```json
{
  "provider": {
    "id": "8",
    "name": "ESPN BET",
    "priority": 1
  },
  "details": "LAS VEGAS",
  "gameId": "401220339",
  "spread": 3.5,
  "overUnder": 48.5,
  "awayTeamOdds": {
    "favorite": false,
    "underdog": true,
    "moneyLine": 150,
    "spreadOdds": -110,
    "overUnderOdds": -110,
    "open": {
      "moneyLine": 140,
      "spread": 3.0,
      "spreadOdds": -110,
      "overUnder": 47.5,
      "overUnderOdds": -110
    },
    "current": {
      "moneyLine": 150,
      "spread": 3.5,
      "spreadOdds": -110,
      "overUnder": 48.5,
      "overUnderOdds": -110
    },
    "close": {
      "moneyLine": 155,
      "spread": 3.5,
      "spreadOdds": -110,
      "overUnder": 48.5,
      "overUnderOdds": -110
    },
    "team": {
      "$ref": "http://sports.core.api.espn.com/v2/sports/football/leagues/nfl/seasons/2025/teams/12?lang=en&region=us"
    },
    "teamId": "12"
  },
  "homeTeamOdds": {
    "favorite": true,
    "underdog": false,
    "moneyLine": -175,
    "spreadOdds": -110,
    "overUnderOdds": -110,
    "open": {
      "moneyLine": -170,
      "spread": -3.0,
      "spreadOdds": -110,
      "overUnder": 47.5,
      "overUnderOdds": -110
    },
    "current": {
      "moneyLine": -175,
      "spread": -3.5,
      "spreadOdds": -110,
      "overUnder": 48.5,
      "overUnderOdds": -110
    },
    "close": {
      "moneyLine": -180,
      "spread": -3.5,
      "spreadOdds": -110,
      "overUnder": 48.5,
      "overUnderOdds": -110
    },
    "team": {
      "$ref": "http://sports.core.api.espn.com/v2/sports/football/leagues/nfl/seasons/2025/teams/33?lang=en&region=us"
    },
    "teamId": "33"
  },
  "links": [
    {
      "language": "en-US",
      "rel": ["odds"],
      "href": "https://www.espn.com/nfl/game/_/gameId/401220339",
      "text": "Game Odds",
      "shortText": "Odds",
      "isExternal": false,
      "isPremium": false
    }
  ]
}
```

**Key Fields:**
- `spread`: Point spread (positive = underdog, negative = favorite)
- `overUnder`: Total points over/under line
- `moneyLine`: Moneyline odds (positive = underdog, negative = favorite)
- `spreadOdds`: Odds for spread bet (typically -110)
- `overUnderOdds`: Odds for over/under bet (typically -110)
- `open`: Opening odds/lines
- `current`: Current odds/lines
- `close`: Closing odds/lines

**Odds Format:**
- **American Format:** Positive numbers indicate underdog (e.g., +150 = bet $100 to win $150), negative numbers indicate favorite (e.g., -175 = bet $175 to win $100)
- **Decimal Conversion:** Positive: (odds/100) + 1, Negative: (100/|odds|) + 1

---

### 2.3 Odds History & Movement

**Endpoint:** `/v2/sports/football/leagues/nfl/events/{event_id}/competitions/{event_id}/odds/{provider_id}/history/0/movement`

**Description:** Provides historical data on how odds have changed over time for a specific game and provider.

**HTTP Method:** `GET`

**Parameters:**
- `event_id` (path, required): Unique identifier for the NFL event
- `provider_id` (path, required): Betting provider identifier

**Query Parameters:**
- `limit` (optional): Number of historical records to return (default: varies)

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

**Use Cases:**
- Track line movement before game
- Analyze market sentiment
- Identify sharp vs. public betting patterns
- Historical odds analysis

---

### 2.4 Head-to-Head Odds

**Endpoint:** `/v2/sports/football/leagues/nfl/events/{event_id}/competitions/{event_id}/odds/{provider_id}/head-to-heads`

**Description:** Retrieves specific head-to-head betting lines (player props, team props, etc.) for a game.

**HTTP Method:** `GET`

**Parameters:**
- `event_id` (path, required): Unique identifier for the NFL event
- `provider_id` (path, required): Betting provider identifier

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

**Note:** Structure may vary by provider and game availability.

---

### 2.5 Win Probabilities

**Endpoint:** `/v2/sports/football/leagues/nfl/events/{event_id}/competitions/{event_id}/probabilities`

**Description:** Retrieves game win probabilities, often updated live during the game.

**HTTP Method:** `GET`

**Parameters:**
- `event_id` (path, required): Unique identifier for the NFL event

**Query Parameters:**
- `limit` (optional): Number of probability records to return (default: 200)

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

**Key Fields:**
- `winProbability`: Probability value between 0.0 and 1.0
- `timestamp`: When probability was calculated
- `score`: Team score at that moment
- `playId`: Associated play ID (if during game)

**Use Cases:**
- Live win probability tracking
- Game flow analysis
- In-game momentum shifts
- Expected win probability models

---

### 2.6 Predictor Metrics

**Endpoint:** `/v2/sports/football/leagues/nfl/events/{event_id}/competitions/{event_id}/predictor`

**Description:** Retrieves ESPN's internal prediction metrics and analytics for a game.

**HTTP Method:** `GET`

**Parameters:**
- `event_id` (path, required): Unique identifier for the NFL event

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
    }
  ]
}
```

**Note:** Response structure may vary and is proprietary to ESPN's prediction model.

---

### 2.7 Power Index Ratings

**Endpoint:** `/v2/sports/football/leagues/nfl/events/{event_id}/competitions/{event_id}/powerindex/{team_id}`

**Description:** Retrieves ESPN's power index rating for a specific team in a matchup.

**HTTP Method:** `GET`

**Parameters:**
- `event_id` (path, required): Unique identifier for the NFL event
- `team_id` (path, required): NFL team identifier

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

**Note:** Power index is ESPN's proprietary rating system.

---

### 2.8 Futures Betting Odds

**Endpoint:** `/v2/sports/football/leagues/nfl/seasons/{year}/futures`

**Description:** Retrieves season-long future bets, such as Super Bowl winner odds, division champions, MVP, etc.

**HTTP Method:** `GET`

**Parameters:**
- `year` (path, required): NFL season year (e.g., `2025`)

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
      "market": "AFC Champion",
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
          "odds": 250,
          "rank": 1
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

**Common Futures Markets:**
- Super Bowl Winner
- Conference Champions (AFC/NFC)
- Division Winners
- Regular Season MVP
- Offensive/Defensive Player of the Year
- Win Totals (Over/Under)

---

### 2.9 Against-the-Spread (ATS) Records

**Endpoint:** `/v2/sports/football/leagues/nfl/seasons/{year}/types/{season_type}/teams/{team_id}/ats`

**Description:** Provides a team's performance record against the point spread for a given season.

**HTTP Method:** `GET`

**Parameters:**
- `year` (path, required): NFL season year
- `season_type` (path, required): Season type (2 = regular season, 3 = postseason)
- `team_id` (path, required): NFL team identifier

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
    },
    {
      "gameId": "401220340",
      "opponent": "Los Angeles Chargers",
      "spread": -7.0,
      "result": "win",
      "score": "31-14",
      "spreadResult": "cover"
    }
  ]
}
```

**Key Metrics:**
- `wins`: Games where team covered the spread
- `losses`: Games where team failed to cover
- `pushes`: Games where team exactly matched the spread
- `winPercentage`: ATS win percentage

---

### 2.10 Odds Records

**Endpoint:** `/v2/sports/football/leagues/nfl/seasons/{year}/types/0/teams/{team_id}/odds-records`

**Description:** Shows a team's win/loss record based on betting odds, such as performance as a favorite or underdog.

**HTTP Method:** `GET`

**Parameters:**
- `year` (path, required): NFL season year
- `team_id` (path, required): NFL team identifier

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

**Key Metrics:**
- `asFavorite`: Record when team was favored
- `asUnderdog`: Record when team was underdog
- `overUnder`: Record for total points over/under

---

### 2.11 Team Past Performance Relative to Odds

**Endpoint:** `/v2/sports/football/leagues/nfl/teams/{team_id}/odds/{provider_id}/past-performances`

**Description:** Retrieves historical performance data for a team relative to a specific provider's odds.

**HTTP Method:** `GET`

**Parameters:**
- `team_id` (path, required): NFL team identifier
- `provider_id` (path, required): Betting provider identifier

**Query Parameters:**
- `limit` (optional): Number of games to return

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

---

## 3. Betting Provider IDs

### 3.1 Known Provider IDs

| Provider ID | Provider Name | Status |
|-------------|---------------|--------|
| 8 | ESPN BET | ✅ Active |
| 31 | William Hill | ✅ Active |
| 36 | Unibet | ✅ Active |
| 38 | Caesars | ✅ Active |
| 41 | SugarHouse | ✅ Active |
| 2000 | Bet 365 | ✅ Active |

**Note:** Provider IDs may change. Always fetch available providers from the odds list endpoint first.

### 3.2 Provider Information

**How to Get Provider List:**
1. Call the odds endpoint: `/events/{event_id}/competitions/{event_id}/odds`
2. Extract provider IDs from the `$ref` URLs in the response
3. Parse the provider ID from the URL path

**Example Extraction:**
```
$ref: "http://sports.core.api.espn.com/v2/sports/football/leagues/nfl/events/401220339/competitions/401220339/odds/8?lang=en&region=us"
Provider ID: 8
```

---

## 4. Odds Data Formats

### 4.1 Moneyline Odds

**Format:** American odds format

**Positive Numbers (Underdog):**
- Example: `+150`
- Meaning: Bet $100 to win $150
- Implied Probability: `100 / (odds + 100) = 100 / 250 = 0.40` (40%)

**Negative Numbers (Favorite):**
- Example: `-175`
- Meaning: Bet $175 to win $100
- Implied Probability: `|odds| / (|odds| + 100) = 175 / 275 = 0.636` (63.6%)

**Conversion Formulas:**
- **American to Decimal:** Positive: `(odds/100) + 1`, Negative: `(100/|odds|) + 1`
- **American to Fractional:** Positive: `odds/100`, Negative: `100/|odds|`

### 4.2 Point Spread

**Format:** Decimal number

**Positive Spread (Underdog):**
- Example: `+3.5`
- Meaning: Team gets 3.5 points added to their score

**Negative Spread (Favorite):**
- Example: `-3.5`
- Meaning: Team gives 3.5 points to opponent

**Common Spread Values:**
- Whole numbers: `3`, `7`, `10`, `14` (possible push)
- Half numbers: `3.5`, `7.5`, `10.5` (no push possible)

### 4.3 Over/Under (Total)

**Format:** Decimal number

**Example:** `48.5`
- Meaning: Combined total points for both teams
- Over: Both teams score more than 48.5 points combined
- Under: Both teams score less than 48.5 points combined

**Common Totals:**
- Range: Typically 35-60 points for NFL
- Half numbers prevent pushes

### 4.4 Spread Odds / Over-Under Odds

**Format:** American odds (typically -110)

**Standard Odds:**
- Most spreads/over-unders: `-110`
- Meaning: Bet $110 to win $100
- Implied Probability: `110 / (110 + 100) = 0.524` (52.4%)

**Alternative Odds:**
- May vary: `-105`, `-115`, `+100`, etc.
- Indicates market movement or provider preference

---

## 5. Response Schema Patterns

### 5.1 Team Odds Object

```json
{
  "favorite": boolean,
  "underdog": boolean,
  "moneyLine": number,
  "spreadOdds": number,
  "overUnderOdds": number,
  "open": {
    "moneyLine": number,
    "spread": number,
    "spreadOdds": number,
    "overUnder": number,
    "overUnderOdds": number
  },
  "current": {
    "moneyLine": number,
    "spread": number,
    "spreadOdds": number,
    "overUnder": number,
    "overUnderOdds": number
  },
  "close": {
    "moneyLine": number,
    "spread": number,
    "spreadOdds": number,
    "overUnder": number,
    "overUnderOdds": number
  },
  "team": {
    "$ref": "string"
  },
  "teamId": "string"
}
```

### 5.2 Provider Object

```json
{
  "id": "string",
  "name": "string",
  "priority": number
}
```

### 5.3 Odds History Item

```json
{
  "timestamp": "ISO 8601 datetime",
  "awayTeamOdds": {
    "moneyLine": number,
    "spread": number,
    "spreadOdds": number
  },
  "homeTeamOdds": {
    "moneyLine": number,
    "spread": number,
    "spreadOdds": number
  },
  "overUnder": number,
  "overUnderOdds": number
}
```

---

## 6. Rate Limiting & Best Practices

### 6.1 Rate Limiting Guidelines

**Recommended Practices:**
- **1 request per second per endpoint** (as per PRD)
- Implement exponential backoff for 429/403 responses
- Cache odds data (5-30 second TTL depending on use case)
- Prioritize provider list endpoint before fetching individual provider odds

**Observed Behavior:**
- No official rate limit documented
- 429 (Too Many Requests) responses possible
- 403 (Forbidden) responses possible for excessive requests
- IP-based throttling suspected

### 6.2 Caching Strategy

**Recommended Cache Settings:**
- **TTL:** 5-10 seconds (live odds - may change rapidly)
- **TTL:** 30 seconds (pre-game odds - less volatile)
- **TTL:** 5 minutes (futures odds - very stable)
- **TTL:** 1 hour (ATS records, historical data - rarely change)

**Cache Keys:**
```
cache_key = f"nfl_odds:{endpoint}:{params_hash}"
```

**Examples:**
```
nfl_odds:provider_list:401220339
nfl_odds:provider:401220339:8
nfl_odds:probabilities:401220339
nfl_odds:futures:2025
```

### 6.3 Error Handling

**Common HTTP Status Codes:**
- `200 OK` - Success
- `404 Not Found` - Event/provider not found
- `429 Too Many Requests` - Rate limit exceeded
- `403 Forbidden` - Access denied
- `500 Internal Server Error` - ESPN server error

**Error Handling Strategy:**
```python
# Pseudocode
if response.status == 429:
    wait_time = exponential_backoff(attempt)
    sleep(wait_time)
    retry_request()
elif response.status == 403:
    log_error("Access forbidden - possible IP ban")
    use_cached_data()
elif response.status == 404:
    # Odds may not be available for all games
    log_warning("Odds not available for this game")
    return None
else:
    log_error(f"Unexpected error: {response.status}")
    use_cached_data()
```

### 6.4 Special Considerations

**Odds Availability:**
- Not all games have odds available
- Odds may be unavailable for:
  - Very early season games
  - Mid-week games
  - Games with limited betting interest
  - Games that have already started (may switch to live odds)

**Data Freshness:**
- Odds can change frequently (every few minutes)
- Implement appropriate polling intervals
- Consider WebSocket/SSE if available (not confirmed for ESPN)

**Provider-Specific Notes:**
- Some providers may not have odds for all games
- Provider availability may vary by region
- ESPN BET typically has the most comprehensive coverage

---

## 7. Use Cases & Integration Examples

### 7.1 Basic Odds Retrieval

**Get Odds for a Specific Game:**
```python
import requests

event_id = "401220339"
base_url = "https://sports.core.api.espn.com/v2/sports/football/leagues/nfl"

# 1. Get list of available providers
providers_url = f"{base_url}/events/{event_id}/competitions/{event_id}/odds"
providers_response = requests.get(providers_url)
providers_data = providers_response.json()

# 2. Extract provider IDs
provider_ids = []
for item in providers_data.get("items", []):
    ref_url = item.get("$ref", "")
    if "/odds/" in ref_url:
        provider_id = ref_url.split("/odds/")[1].split("?")[0]
        provider_ids.append(provider_id)

# 3. Get odds from ESPN BET (provider ID 8)
if "8" in provider_ids:
    odds_url = f"{base_url}/events/{event_id}/competitions/{event_id}/odds/8"
    odds_response = requests.get(odds_url)
    odds_data = odds_response.json()
    
    print(f"Spread: {odds_data.get('spread')}")
    print(f"Over/Under: {odds_data.get('overUnder')}")
    print(f"Home Moneyline: {odds_data['homeTeamOdds']['moneyLine']}")
    print(f"Away Moneyline: {odds_data['awayTeamOdds']['moneyLine']}")
```

### 7.2 Odds Comparison Across Providers

**Compare Odds from Multiple Providers:**
```python
def compare_odds(event_id, provider_ids):
    base_url = "https://sports.core.api.espn.com/v2/sports/football/leagues/nfl"
    odds_comparison = {}
    
    for provider_id in provider_ids:
        try:
            odds_url = f"{base_url}/events/{event_id}/competitions/{event_id}/odds/{provider_id}"
            response = requests.get(odds_url)
            data = response.json()
            
            odds_comparison[provider_id] = {
                "provider": data.get("provider", {}).get("name", "Unknown"),
                "spread": data.get("spread"),
                "overUnder": data.get("overUnder"),
                "homeML": data["homeTeamOdds"]["moneyLine"],
                "awayML": data["awayTeamOdds"]["moneyLine"]
            }
        except Exception as e:
            print(f"Error fetching odds from provider {provider_id}: {e}")
    
    return odds_comparison

# Usage
providers = ["8", "38", "31"]  # ESPN BET, Caesars, William Hill
comparison = compare_odds("401220339", providers)
```

### 7.3 Track Line Movement

**Monitor Odds Changes Over Time:**
```python
import time
from datetime import datetime

def track_line_movement(event_id, provider_id, duration_minutes=60, interval_seconds=30):
    base_url = "https://sports.core.api.espn.com/v2/sports/football/leagues/nfl"
    movement_history = []
    
    start_time = time.time()
    end_time = start_time + (duration_minutes * 60)
    
    while time.time() < end_time:
        try:
            odds_url = f"{base_url}/events/{event_id}/competitions/{event_id}/odds/{provider_id}"
            response = requests.get(odds_url)
            data = response.json()
            
            movement_history.append({
                "timestamp": datetime.now().isoformat(),
                "spread": data.get("spread"),
                "overUnder": data.get("overUnder"),
                "homeML": data["homeTeamOdds"]["moneyLine"],
                "awayML": data["awayTeamOdds"]["moneyLine"]
            })
            
            print(f"[{movement_history[-1]['timestamp']}] Spread: {movement_history[-1]['spread']}")
            
        except Exception as e:
            print(f"Error tracking odds: {e}")
        
        time.sleep(interval_seconds)
    
    return movement_history
```

### 7.4 Win Probability Tracking

**Monitor Live Win Probabilities:**
```python
def get_live_win_probabilities(event_id, limit=200):
    base_url = "https://sports.core.api.espn.com/v2/sports/football/leagues/nfl"
    url = f"{base_url}/events/{event_id}/competitions/{event_id}/probabilities?limit={limit}"
    
    response = requests.get(url)
    data = response.json()
    
    probabilities = []
    for item in data.get("items", []):
        probabilities.append({
            "timestamp": item.get("timestamp"),
            "awayWinProb": item["awayTeam"]["winProbability"],
            "homeWinProb": item["homeTeam"]["winProbability"],
            "awayScore": item["awayTeam"]["score"],
            "homeScore": item["homeTeam"]["score"]
        })
    
    return probabilities
```

---

## 8. Third-Party Libraries & Tools

### 8.1 R Package: espnscrapeR

**Package:** `espnscrapeR`  
**URL:** https://github.com/jthomasmock/espnscrapeR  
**Function:** `get_nfl_odds(game_id)`

**Example:**
```r
library(espnscrapeR)

# Get odds for a specific game
odds <- get_nfl_odds(game_id = "401220339")
print(odds)
```

**Features:**
- Retrieves odds for specific NFL games
- Returns structured data frame
- Handles provider selection

### 8.2 Python Libraries

**Note:** No dedicated Python library specifically for ESPN NFL odds found, but general ESPN API libraries may support odds endpoints.

**Recommended Approach:**
- Use `requests` library for direct API calls
- Implement custom wrapper for odds-specific endpoints
- Use caching libraries (e.g., `cachetools`) for rate limiting

---

## 9. Legal & Ethical Considerations

### 9.1 Terms of Service

**Key Points:**
- ESPN's public API is **not officially documented**
- No explicit prohibition in current ToS for odds data
- Commercial use may require permission
- Data scraping may violate ToS

**Recommendation:** Review ESPN's Terms of Service before commercial deployment, especially for betting/odds-related applications.

### 9.2 Data Accuracy & Disclaimer

**Important Notes:**
- Odds data is for informational purposes only
- ESPN does not guarantee accuracy of odds
- Odds may differ from actual sportsbook offerings
- Always verify critical odds data with official sources

### 9.3 Responsible Use

**Best Practices:**
- Don't use odds data for illegal gambling operations
- Respect rate limits and server resources
- Implement proper attribution
- Follow local gambling regulations
- Use data responsibly and ethically

---

## 10. Alternative Data Sources

### 10.1 Commercial Odds APIs

**The Odds API:**
- URL: https://the-odds-api.com/
- Features: Multi-bookmaker odds aggregation
- Pricing: Free tier available, paid plans for higher limits
- Status: ✅ Officially supported

**OpticOdds:**
- URL: https://opticodds.com/
- Features: Real-time NFL odds from 100+ sportsbooks
- Pricing: Paid service
- Status: ✅ Commercial API

**Sportsbook API:**
- URL: https://sportsbookapi.com/
- Features: Real-time odds from major U.S. sportsbooks
- Pricing: Multiple pricing tiers
- Status: ✅ Commercial API

**BallDontLie NFL API:**
- URL: https://nfl.balldontlie.io/
- Features: NFL odds from multiple vendors
- Pricing: Check website
- Status: ✅ Available

### 10.2 When to Use Alternatives

**Consider alternatives if:**
- Need official support and documentation
- Require guaranteed uptime and SLA
- Need more comprehensive odds coverage
- Want historical odds data
- Need real-time WebSocket updates
- Building commercial betting applications

---

## 11. Implementation Recommendations

### 11.1 Client Architecture

**Recommended Structure:**
```
espn-nfl-odds-client/
├── client.py           # Main client class
├── endpoints.py        # Odds endpoint definitions
├── schemas.py          # Response schemas (Pydantic/Zod)
├── providers.py        # Provider ID management
├── cache.py            # Caching layer
├── rate_limiter.py     # Rate limiting logic
├── odds_calculator.py  # Odds conversion utilities
├── errors.py           # Custom exceptions
└── utils.py            # Helper functions
```

### 11.2 Schema Validation

**Recommended:** Use Zod (TypeScript) or Pydantic (Python) for response validation.

**Example (Pydantic):**
```python
from pydantic import BaseModel
from typing import Optional

class TeamOdds(BaseModel):
    favorite: bool
    underdog: bool
    moneyLine: int
    spreadOdds: int
    teamId: str

class OddsResponse(BaseModel):
    provider: dict
    spread: float
    overUnder: float
    awayTeamOdds: TeamOdds
    homeTeamOdds: TeamOdds
```

### 11.3 Odds Calculation Utilities

**Implied Probability:**
```python
def american_to_implied_probability(odds: int) -> float:
    """Convert American odds to implied probability."""
    if odds > 0:
        return 100 / (odds + 100)
    else:
        return abs(odds) / (abs(odds) + 100)

def implied_probability_to_american(prob: float) -> int:
    """Convert implied probability to American odds."""
    if prob < 0.5:
        return int((100 / prob) - 100)
    else:
        return int(-((100 * prob) / (1 - prob)))
```

**Decimal Conversion:**
```python
def american_to_decimal(odds: int) -> float:
    """Convert American odds to decimal odds."""
    if odds > 0:
        return (odds / 100) + 1
    else:
        return (100 / abs(odds)) + 1
```

---

## 12. Testing & Development

### 12.1 Test Endpoints

**Recommended Test URLs:**
```
# Provider List (use known event ID from scoreboard)
https://sports.core.api.espn.com/v2/sports/football/leagues/nfl/events/401220339/competitions/401220339/odds

# ESPN BET Odds (provider ID 8)
https://sports.core.api.espn.com/v2/sports/football/leagues/nfl/events/401220339/competitions/401220339/odds/8

# Win Probabilities
https://sports.core.api.espn.com/v2/sports/football/leagues/nfl/events/401220339/competitions/401220339/probabilities?limit=200

# Futures (current season)
https://sports.core.api.espn.com/v2/sports/football/leagues/nfl/seasons/2025/futures

# ATS Records (Kansas City Chiefs, 2025 season, regular season)
https://sports.core.api.espn.com/v2/sports/football/leagues/nfl/seasons/2025/types/2/teams/12/ats
```

### 12.2 Development Workflow

1. **Get Event ID from Scoreboard:**
   ```
   GET https://site.api.espn.com/apis/site/v2/sports/football/nfl/scoreboard
   Extract event IDs from response
   ```

2. **Get Available Providers:**
   ```
   GET /events/{event_id}/competitions/{event_id}/odds
   Extract provider IDs from $ref URLs
   ```

3. **Fetch Provider-Specific Odds:**
   ```
   GET /events/{event_id}/competitions/{event_id}/odds/{provider_id}
   Parse and validate response
   ```

4. **Implement Caching:**
   - Cache provider list (30 seconds)
   - Cache individual provider odds (5-10 seconds)
   - Cache futures odds (5 minutes)

---

## 13. Common Issues & Troubleshooting

### 13.1 Odds Not Available

**Symptoms:**
- 404 response for odds endpoint
- Empty provider list
- Missing odds data in response

**Possible Causes:**
- Game too far in future
- Game already started/completed
- Limited betting interest
- Provider doesn't offer odds for this game

**Solutions:**
- Check event ID validity
- Try different provider
- Wait closer to game time
- Implement graceful fallback

### 13.2 Rate Limiting

**Symptoms:**
- 429 Too Many Requests
- 403 Forbidden
- Connection timeouts

**Solutions:**
- Implement exponential backoff
- Reduce request frequency
- Use caching aggressively
- Rotate IP addresses if necessary

### 13.3 Response Structure Changes

**Symptoms:**
- Parsing errors
- Missing expected fields
- Unexpected data types

**Solutions:**
- Validate all responses with schemas
- Handle missing fields gracefully
- Log unexpected structures
- Monitor for API changes

---

## 14. Best Practices Summary

### 14.1 Do's

✅ **Do:**
- Cache odds data appropriately
- Implement exponential backoff
- Validate all response schemas
- Handle errors gracefully
- Use provider list endpoint first
- Monitor for API changes
- Respect rate limits
- Log errors and anomalies

### 14.2 Don'ts

❌ **Don't:**
- Poll too frequently (< 5 seconds)
- Ignore error responses
- Assume odds availability
- Hard-code provider IDs
- Skip schema validation
- Overload ESPN servers
- Use for illegal gambling operations

---

## 15. Conclusion

ESPN's public API for NFL betting odds provides valuable access to:
- Multiple betting provider odds
- Real-time odds updates
- Historical odds movement
- Win probabilities
- Futures betting odds
- Team performance against betting lines

**Key Considerations:**
1. **Unofficial Status:** API is not officially documented
2. **Rate Limiting:** Implement proper throttling and caching
3. **Availability:** Odds may not be available for all games
4. **Accuracy:** Verify critical data with official sources
5. **Legal Compliance:** Follow gambling regulations and ESPN ToS

**Recommended Approach:**
- Use ESPN API for general odds data and analysis
- Consider commercial alternatives for production betting applications
- Implement robust error handling and caching
- Monitor for API changes continuously

---

## 16. References

1. **Public ESPN API Documentation:**
   - https://github.com/pseudo-r/Public-ESPN-API

2. **Community Resources:**
   - ESPN API Gist: https://gist.github.com/nbblasco/e78f422951f51d91d464f5ca4486fe90
   - espnscrapeR Package: https://github.com/jthomasmock/espnscrapeR

3. **Alternative Odds APIs:**
   - The Odds API: https://the-odds-api.com/
   - OpticOdds: https://opticodds.com/
   - Sportsbook API: https://sportsbookapi.com/

4. **Model Context Protocol:**
   - SDK: https://github.com/modelcontextprotocol/sdk

---

## 17. Appendix: Quick Reference

### 17.1 Endpoints Summary

| Endpoint | Method | Description | Status |
|----------|--------|-------------|--------|
| `/events/{id}/competitions/{id}/odds` | GET | List providers | ✅ Stable |
| `/events/{id}/competitions/{id}/odds/{provider}` | GET | Provider odds | ✅ Stable |
| `/events/{id}/competitions/{id}/odds/{provider}/history/0/movement` | GET | Odds history | ✅ Stable |
| `/events/{id}/competitions/{id}/odds/{provider}/head-to-heads` | GET | Head-to-head props | ⚠️ Variable |
| `/events/{id}/competitions/{id}/probabilities` | GET | Win probabilities | ✅ Stable |
| `/events/{id}/competitions/{id}/predictor` | GET | Predictor metrics | ⚠️ Variable |
| `/events/{id}/competitions/{id}/powerindex/{team}` | GET | Power index | ⚠️ Variable |
| `/seasons/{year}/futures` | GET | Futures odds | ✅ Stable |
| `/seasons/{year}/types/{type}/teams/{id}/ats` | GET | ATS records | ✅ Stable |
| `/seasons/{year}/types/0/teams/{id}/odds-records` | GET | Odds records | ✅ Stable |
| `/teams/{id}/odds/{provider}/past-performances` | GET | Past performance | ✅ Stable |

### 17.2 Provider IDs Quick Reference

| ID | Name | Priority |
|----|------|----------|
| 8 | ESPN BET | 1 |
| 38 | Caesars | 2 |
| 31 | William Hill | 3 |
| 36 | Unibet | 4 |
| 41 | SugarHouse | 5 |
| 2000 | Bet 365 | 6 |

### 17.3 Odds Format Conversion

| Format | Example | Conversion |
|--------|---------|------------|
| American (Underdog) | +150 | Decimal: 2.50 |
| American (Favorite) | -175 | Decimal: 1.571 |
| Implied Probability | 40% | American: +150 |
| Decimal | 2.50 | American: +150 |

---

**End of Report**

*Last Updated: January 2025*
*For questions or updates, refer to community resources or ESPN's official channels.*

