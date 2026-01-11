# ESPN NFL Public API - Deep Research Report

**Report Title:** ESPN NFL Public API Comprehensive Research  
**Version:** 1.0  
**Author:** Goldmann LLC Research Team  
**Date:** January 2025  
**Status:** ✅ Complete Research Reference  
**Focus:** NFL (National Football League) Data Access  

---

## Executive Summary

This comprehensive research report documents ESPN's public API for NFL data access. ESPN does **not** officially document or support a public API, but several endpoints are accessible without authentication. The API is primarily accessed through three base domains:

- `site.api.espn.com` - Main site API
- `sports.core.api.espn.com` - Core sports data API
- `site.web.api.espn.com` - Web application API

**Key Finding:** The API is unofficial, unstable, and subject to change without notice. Implementation should include robust error handling, rate limiting, and caching strategies.

---

## 1. API Base URLs & Domains

### 1.1 Primary API Domains

| Domain | Purpose | Examples |
|--------|---------|----------|
| `site.api.espn.com` | Main site API - scores, standings, teams, schedules | Scoreboard, standings, rosters |
| `sports.core.api.espn.com` | Core sports data - odds, betting lines, team metadata | Betting odds, team information |
| `site.web.api.espn.com` | Web application API - play-by-play, detailed game data | Play-by-play, drives, plays |

### 1.2 NFL Base Path Structure

```
Base Pattern: /apis/site/v2/sports/football/nfl/{endpoint}
```

**Example:**
```
https://site.api.espn.com/apis/site/v2/sports/football/nfl/scoreboard
```

---

## 2. NFL-Specific Endpoints

### 2.1 Scoreboard Endpoint

**URL:** `https://site.api.espn.com/apis/site/v2/sports/football/nfl/scoreboard`

**Description:** Returns daily/weekly NFL games with scores, statuses, and team information.

**Query Parameters:**
- `dates` (optional): Date range in YYYYMMDD format (e.g., `20251017`)
- `seasontype` (optional): 2 (regular season), 3 (playoffs)
- `week` (optional): Week number (1-18 for regular season)

**Example Request:**
```
GET https://site.api.espn.com/apis/site/v2/sports/football/nfl/scoreboard?dates=20251017
```

**Response Structure:**
```json
{
  "leagues": [...],
  "events": [
    {
      "id": "401220339",
      "uid": "s:20~l:28~e:401220339",
      "date": "2025-09-07T17:00:00Z",
      "name": "Kansas City Chiefs at Baltimore Ravens",
      "shortName": "KC @ BAL",
      "competitions": [
        {
          "id": "401220339",
          "uid": "s:20~l:28~e:401220339~c:401220339",
          "date": "2025-09-07T17:00:00Z",
          "attendance": 71008,
          "type": {
            "id": "1",
            "abbreviation": "STD"
          },
          "timeValid": true,
          "neutralSite": false,
          "conferenceCompetition": false,
          "playByPlayAvailable": true,
          "recent": false,
          "venue": {
            "id": "4246",
            "fullName": "M&T Bank Stadium",
            "address": {"city": "Baltimore", "state": "MD"}
          },
          "competitors": [
            {
              "id": "12",
              "uid": "s:20~l:28~t:12",
              "type": "team",
              "order": 0,
              "homeAway": "away",
              "team": {
                "id": "12",
                "uid": "s:20~l:28~t:12",
                "location": "Kansas City",
                "name": "Chiefs",
                "abbreviation": "KC",
                "displayName": "Kansas City Chiefs",
                "shortDisplayName": "Chiefs",
                "color": "E31837",
                "alternateColor": "FFB612",
                "isActive": true,
                "venue": {"id": "3629"},
                "links": [...],
                "logo": "https://a.espncdn.com/i/teamlogos/nfl/500/kc.png"
              },
              "score": "17",
              "linescores": [
                {"value": 7},
                {"value": 3},
                {"value": 0},
                {"value": 7}
              ],
              "statistics": [],
              "records": [
                {
                  "name": "overall",
                  "abbreviation": "Overall",
                  "type": "total",
                  "summary": "1-0"
                }
              ]
            },
            {
              "id": "33",
              "uid": "s:20~l:28~t:33",
              "type": "team",
              "order": 1,
              "homeAway": "home",
              "team": {
                "id": "33",
                "uid": "s:20~l:28~t:33",
                "location": "Baltimore",
                "name": "Ravens",
                "abbreviation": "BAL",
                "displayName": "Baltimore Ravens",
                "shortDisplayName": "Ravens",
                "color": "24135F",
                "alternateColor": "000000",
                "isActive": true,
                "venue": {"id": "4246"},
                "links": [...],
                "logo": "https://a.espncdn.com/i/teamlogos/nfl/500/bal.png"
              },
              "score": "21",
              "linescores": [
                {"value": 0},
                {"value": 14},
                {"value": 0},
                {"value": 7}
              ],
              "statistics": [],
              "records": [
                {
                  "name": "overall",
                  "abbreviation": "Overall",
                  "type": "total",
                  "summary": "1-0"
                }
              ]
            }
          ],
          "status": {
            "clock": 0,
            "displayClock": "0:00",
            "period": 4,
            "type": {
              "id": "3",
              "name": "STATUS_FINAL",
              "state": "post",
              "completed": true,
              "description": "Final",
              "detail": "Final",
              "shortDetail": "Final"
            }
          }
        }
      ],
      "links": [
        {
          "language": "en-US",
          "rel": ["summary", "desktop", "event"],
          "href": "https://www.espn.com/nfl/game/_/gameId/401220339",
          "text": "Gamecast",
          "shortText": "Gamecast",
          "isExternal": false,
          "isPremium": false
        },
        {
          "language": "en-US",
          "rel": ["summary", "mobile", "event"],
          "href": "https://www.espn.com/nfl/game/_/gameId/401220339",
          "text": "Gamecast",
          "shortText": "Gamecast",
          "isExternal": false,
          "isPremium": false
        }
      ],
      "weather": {
        "displayName": "Sunny",
        "temperature": 78,
        "highTemperature": 82
      },
      "status": {
        "clock": 0,
        "displayClock": "0:00",
        "period": 4,
        "type": {
          "id": "3",
          "name": "STATUS_FINAL",
          "state": "post",
          "completed": true,
          "description": "Final",
          "detail": "Final",
          "shortDetail": "Final"
        }
      }
    }
  ]
}
```

---

### 2.2 Event Summary Endpoint

**URL:** `https://site.api.espn.com/apis/site/v2/sports/football/nfl/summary?event={eventId}`

**Description:** Returns comprehensive game summary including score, key stats, leaders, and team information.

**Parameters:**
- `event` (required): Event ID (e.g., `401220339`)

**Example Request:**
```
GET https://site.api.espn.com/apis/site/v2/sports/football/nfl/summary?event=401220339
```

**Response Structure:**
```json
{
  "boxscore": {
    "teams": [
      {
        "team": {
          "id": "12",
          "uid": "s:20~l:28~t:12",
          "location": "Kansas City",
          "name": "Chiefs",
          "abbreviation": "KC",
          "displayName": "Kansas City Chiefs",
          "shortDisplayName": "Chiefs",
          "color": "E31837",
          "alternateColor": "FFB612",
          "isActive": true,
          "venue": {"id": "3629"},
          "links": [...],
          "logo": "https://a.espncdn.com/i/teamlogos/nfl/500/kc.png"
        },
        "statistics": [
          {
            "name": "totalYards",
            "displayName": "Total Yards",
            "shortDisplayName": "YDS",
            "description": "Total Yards",
            "abbreviation": "YDS",
            "value": 345,
            "displayValue": "345"
          },
          {
            "name": "rushingYards",
            "displayName": "Rushing Yards",
            "shortDisplayName": "RUSH",
            "description": "Rushing Yards",
            "abbreviation": "RUSH",
            "value": 135,
            "displayValue": "135"
          },
          {
            "name": "netPassingYards",
            "displayName": "Net Passing Yards",
            "shortDisplayName": "PASS",
            "description": "Net Passing Yards",
            "abbreviation": "PASS",
            "value": 210,
            "displayValue": "210"
          },
          {
            "name": "turnovers",
            "displayName": "Turnovers",
            "shortDisplayName": "TO",
            "description": "Turnovers",
            "abbreviation": "TO",
            "value": 2,
            "displayValue": "2"
          }
        ]
      }
    ],
    "players": [
      {
        "team": {
          "id": "12",
          "uid": "s:20~l:28~t:12",
          "location": "Kansas City",
          "name": "Chiefs",
          "abbreviation": "KC",
          "displayName": "Kansas City Chiefs",
          "shortDisplayName": "Chiefs"
        },
        "statistics": [
          {
            "name": "passingYards",
            "displayName": "Yards",
            "shortDisplayName": "YDS",
            "description": "Yards",
            "abbreviation": "YDS",
            "value": 245,
            "displayValue": "245"
          },
          {
            "name": "rushingYards",
            "displayName": "Yards",
            "shortDisplayName": "YDS",
            "description": "Yards",
            "abbreviation": "YDS",
            "value": 18,
            "displayValue": "18"
          }
        ],
        "athlete": {
          "id": "3040159",
          "uid": "s:20~l:28~p:3040159",
          "guid": "3040159",
          "firstName": "Patrick",
          "lastName": "Mahomes",
          "fullName": "Patrick Mahomes",
          "displayName": "Patrick Mahomes",
          "shortName": "P. Mahomes",
          "weight": 230,
          "displayWeight": "230 lbs",
          "height": 75,
          "displayHeight": "6'3\"",
          "age": 29,
          "dateOfBirth": "1995-09-17",
          "jersey": "15",
          "headshot": {
            "href": "https://a.espncdn.com/i/headshots/nfl/players/full/3040159.png",
            "alt": ""
          },
          "position": {
            "id": "1",
            "name": "Quarterback",
            "displayName": "Quarterback",
            "abbreviation": "QB",
            "leaf": true,
            "parent": {
              "id": "3",
              "name": "Offense"
            }
          },
          "injuries": [],
          "linked": true
        }
      }
    ]
  },
  "gameInfo": {
    "venue": {
      "id": "4246",
      "fullName": "M&T Bank Stadium",
      "address": {
        "city": "Baltimore",
        "state": "MD"
      }
    },
    "weather": {
      "displayName": "Sunny",
      "temperature": 78,
      "highTemperature": 82
    },
    "attendance": 71008
  },
  "header": {
    "id": "401220339",
    "uid": "s:20~l:28~e:401220339",
    "season": {
      "year": 2025,
      "type": 2,
      "slug": "2025"
    },
    "week": {
      "number": 1
    },
    "timeValid": true,
    "competitions": [
      {
        "id": "401220339",
        "uid": "s:20~l:28~e:401220339~c:401220339",
        "date": "2025-09-07T17:00:00Z",
        "attendance": 71008,
        "type": {
          "id": "1",
          "abbreviation": "STD"
        },
        "timeValid": true,
        "neutralSite": false,
        "conferenceCompetition": false,
        "playByPlayAvailable": true,
        "recent": false,
        "venue": {
          "id": "4246",
          "fullName": "M&T Bank Stadium",
          "address": {
            "city": "Baltimore",
            "state": "MD"
          }
        },
        "competitors": [...],
        "status": {
          "clock": 0,
          "displayClock": "0:00",
          "period": 4,
          "type": {
            "id": "3",
            "name": "STATUS_FINAL",
            "state": "post",
            "completed": true,
            "description": "Final",
            "detail": "Final",
            "shortDetail": "Final"
          }
        }
      }
    ]
  }
}
```

---

### 2.3 Standings Endpoint

**URL:** `https://site.api.espn.com/apis/site/v2/sports/football/nfl/standings`

**Description:** Returns NFL league standings by division and conference.

**Query Parameters:**
- `season` (optional): Year (e.g., `2025`)
- `seasontype` (optional): 2 (regular season)

**Example Request:**
```
GET https://site.api.espn.com/apis/site/v2/sports/football/nfl/standings?season=2025
```

**Response Structure:**
```json
{
  "children": [
    {
      "id": "1",
      "uid": "s:20~l:28~g:1",
      "name": "AFC",
      "abbreviation": "AFC",
      "children": [
        {
          "id": "1",
          "uid": "s:20~l:28~g:1~d:1",
          "name": "AFC East",
          "abbreviation": "AFC East",
          "standings": {
            "entries": [
              {
                "team": {
                  "id": "2",
                  "uid": "s:20~l:28~t:2",
                  "location": "Buffalo",
                  "name": "Bills",
                  "abbreviation": "BUF",
                  "displayName": "Buffalo Bills",
                  "shortDisplayName": "Bills",
                  "color": "00338D",
                  "alternateColor": "C60C30",
                  "isActive": true,
                  "venue": {"id": "3700"},
                  "links": [...],
                  "logo": "https://a.espncdn.com/i/teamlogos/nfl/500/buf.png"
                },
                "stats": [
                  {
                    "name": "wins",
                    "displayName": "W",
                    "shortDisplayName": "W",
                    "description": "Wins",
                    "abbreviation": "W",
                    "type": "wins",
                    "value": 13,
                    "displayValue": "13"
                  },
                  {
                    "name": "losses",
                    "displayName": "L",
                    "shortDisplayName": "L",
                    "description": "Losses",
                    "abbreviation": "L",
                    "type": "losses",
                    "value": 4,
                    "displayValue": "4"
                  },
                  {
                    "name": "ties",
                    "displayName": "T",
                    "shortDisplayName": "T",
                    "description": "Ties",
                    "abbreviation": "T",
                    "type": "ties",
                    "value": 0,
                    "displayValue": "0"
                  },
                  {
                    "name": "winpercent",
                    "displayName": "Win %",
                    "shortDisplayName": "WIN%",
                    "description": "Win Percentage",
                    "abbreviation": "WIN%",
                    "type": "winpercent",
                    "value": 0.7647058823529411,
                    "displayValue": ".765"
                  },
                  {
                    "name": "gamesbehind",
                    "displayName": "GB",
                    "shortDisplayName": "GB",
                    "description": "Games Behind",
                    "abbreviation": "GB",
                    "type": "gamesbehind",
                    "value": 0,
                    "displayValue": "-"
                  },
                  {
                    "name": "pointsfor",
                    "displayName": "PF",
                    "shortDisplayName": "PF",
                    "description": "Points For",
                    "abbreviation": "PF",
                    "type": "pointsfor",
                    "value": 451,
                    "displayValue": "451"
                  },
                  {
                    "name": "pointsagainst",
                    "displayName": "PA",
                    "shortDisplayName": "PA",
                    "description": "Points Against",
                    "abbreviation": "PA",
                    "type": "pointsagainst",
                    "value": 311,
                    "displayValue": "311"
                  },
                  {
                    "name": "differential",
                    "displayName": "DIFF",
                    "shortDisplayName": "DIFF",
                    "description": "Point Differential",
                    "abbreviation": "DIFF",
                    "type": "differential",
                    "value": 140,
                    "displayValue": "+140"
                  },
                  {
                    "name": "streak",
                    "displayName": "STRK",
                    "shortDisplayName": "STRK",
                    "description": "Streak",
                    "abbreviation": "STRK",
                    "type": "streak",
                    "value": 2,
                    "displayValue": "W2"
                  },
                  {
                    "name": "clincher",
                    "displayName": "CLINCH",
                    "shortDisplayName": "CLINCH",
                    "description": "Clinch",
                    "abbreviation": "CLINCH",
                    "type": "clincher",
                    "value": 0,
                    "displayValue": "-"
                  }
                ]
              }
            ]
          }
        }
      ]
    }
  ]
}
```

---

### 2.4 Team Roster Endpoint

**URL:** `https://site.api.espn.com/apis/site/v2/sports/football/nfl/teams/{teamId}/roster`

**Description:** Returns complete roster for a specific NFL team.

**Parameters:**
- `teamId` (path): Team ID (e.g., `12` for Kansas City Chiefs)

**Example Request:**
```
GET https://site.api.espn.com/apis/site/v2/sports/football/nfl/teams/12/roster
```

**Response Structure:**
```json
{
  "team": {
    "id": "12",
    "uid": "s:20~l:28~t:12",
    "location": "Kansas City",
    "name": "Chiefs",
    "abbreviation": "KC",
    "displayName": "Kansas City Chiefs",
    "shortDisplayName": "Chiefs",
    "color": "E31837",
    "alternateColor": "FFB612",
    "isActive": true,
    "venue": {"id": "3629"},
    "links": [...],
    "logo": "https://a.espncdn.com/i/teamlogos/nfl/500/kc.png"
  },
  "athletes": [
    {
      "id": "3040159",
      "uid": "s:20~l:28~p:3040159",
      "guid": "3040159",
      "firstName": "Patrick",
      "lastName": "Mahomes",
      "fullName": "Patrick Mahomes",
      "displayName": "Patrick Mahomes",
      "shortName": "P. Mahomes",
      "weight": 230,
      "displayWeight": "230 lbs",
      "height": 75,
      "displayHeight": "6'3\"",
      "age": 29,
      "dateOfBirth": "1995-09-17",
      "jersey": "15",
      "headshot": {
        "href": "https://a.espncdn.com/i/headshots/nfl/players/full/3040159.png",
        "alt": ""
      },
      "position": {
        "id": "1",
        "name": "Quarterback",
        "displayName": "Quarterback",
        "abbreviation": "QB",
        "leaf": true,
        "parent": {
          "id": "3",
          "name": "Offense"
        }
      },
      "injuries": [],
      "experience": {
        "years": 7
      },
      "status": {
        "id": "A",
        "name": "ACT",
        "displayName": "Active",
        "abbreviation": "A"
      },
      "contract": {
        "salary": 45000000
      }
    }
  ]
}
```

---

### 2.5 Team Schedule Endpoint

**URL:** `https://site.api.espn.com/apis/site/v2/sports/football/nfl/teams/{teamId}/schedule`

**Description:** Returns complete schedule for a specific NFL team.

**Parameters:**
- `teamId` (path): Team ID
- `season` (query, optional): Year (e.g., `2025`)
- `seasontype` (query, optional): 2 (regular season), 3 (playoffs)

**Example Request:**
```
GET https://site.api.espn.com/apis/site/v2/sports/football/nfl/teams/12/schedule?season=2025
```

**Response Structure:**
```json
{
  "team": {
    "id": "12",
    "uid": "s:20~l:28~t:12",
    "location": "Kansas City",
    "name": "Chiefs",
    "abbreviation": "KC",
    "displayName": "Kansas City Chiefs",
    "shortDisplayName": "Chiefs"
  },
  "events": [
    {
      "id": "401220339",
      "uid": "s:20~l:28~e:401220339",
      "date": "2025-09-07T17:00:00Z",
      "name": "Kansas City Chiefs at Baltimore Ravens",
      "shortName": "KC @ BAL",
      "competitions": [
        {
          "id": "401220339",
          "uid": "s:20~l:28~e:401220339~c:401220339",
          "date": "2025-09-07T17:00:00Z",
          "attendance": 71008,
          "type": {
            "id": "1",
            "abbreviation": "STD"
          },
          "timeValid": true,
          "neutralSite": false,
          "conferenceCompetition": false,
          "playByPlayAvailable": true,
          "recent": false,
          "venue": {
            "id": "4246",
            "fullName": "M&T Bank Stadium",
            "address": {
              "city": "Baltimore",
              "state": "MD"
            }
          },
          "competitors": [
            {
              "id": "12",
              "uid": "s:20~l:28~t:12",
              "type": "team",
              "order": 0,
              "homeAway": "away",
              "team": {
                "id": "12",
                "uid": "s:20~l:28~t:12",
                "location": "Kansas City",
                "name": "Chiefs",
                "abbreviation": "KC",
                "displayName": "Kansas City Chiefs",
                "shortDisplayName": "Chiefs"
              },
              "score": "17",
              "linescores": [
                {"value": 7},
                {"value": 3},
                {"value": 0},
                {"value": 7}
              ]
            },
            {
              "id": "33",
              "uid": "s:20~l:28~t:33",
              "type": "team",
              "order": 1,
              "homeAway": "home",
              "team": {
                "id": "33",
                "uid": "s:20~l:28~t:33",
                "location": "Baltimore",
                "name": "Ravens",
                "abbreviation": "BAL",
                "displayName": "Baltimore Ravens",
                "shortDisplayName": "Ravens"
              },
              "score": "21"
            }
          ],
          "status": {
            "clock": 0,
            "displayClock": "0:00",
            "period": 4,
            "type": {
              "id": "3",
              "name": "STATUS_FINAL",
              "state": "post",
              "completed": true,
              "description": "Final",
              "detail": "Final",
              "shortDetail": "Final"
            }
          }
        }
      ],
      "links": [
        {
          "language": "en-US",
          "rel": ["summary", "desktop", "event"],
          "href": "https://www.espn.com/nfl/game/_/gameId/401220339",
          "text": "Gamecast",
          "shortText": "Gamecast",
          "isExternal": false,
          "isPremium": false
        }
      ],
      "weather": {
        "displayName": "Sunny",
        "temperature": 78,
        "highTemperature": 82
      },
      "status": {
        "clock": 0,
        "displayClock": "0:00",
        "period": 4,
        "type": {
          "id": "3",
          "name": "STATUS_FINAL",
          "state": "post",
          "completed": true,
          "description": "Final",
          "detail": "Final",
          "shortDetail": "Final"
        }
      }
    }
  ]
}
```

---

### 2.6 Team Information Endpoint

**URL:** `https://site.api.espn.com/apis/site/v2/sports/football/nfl/teams/{teamId}`

**Description:** Returns detailed team metadata including venue, colors, and links.

**Parameters:**
- `teamId` (path): Team ID

**Example Request:**
```
GET https://site.api.espn.com/apis/site/v2/sports/football/nfl/teams/12
```

---

### 2.7 Play-by-Play Endpoint

**URL:** `https://site.web.api.espn.com/v2/sports/football/nfl/summary?event={eventId}`

**Description:** Returns detailed play-by-play data for a specific game.

**Parameters:**
- `event` (query): Event ID

**Example Request:**
```
GET https://site.web.api.espn.com/v2/sports/football/nfl/summary?event=401220339
```

**Note:** This endpoint may return drives, plays, and detailed game progression data. Structure varies significantly.

---

### 2.8 Betting Odds Endpoint

**URL:** `https://sports.core.api.espn.com/v2/sports/football/nfl/events/{eventId}/competitions/{eventId}/odds`

**Description:** Returns betting lines including moneyline, spread, and over/under.

**Parameters:**
- `eventId` (path): Event ID (used twice in path)

**Example Request:**
```
GET https://sports.core.api.espn.com/v2/sports/football/nfl/events/401220339/competitions/401220339/odds
```

**Response Structure (Estimated):**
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
    "open": {
      "moneyLine": 140
    },
    "current": {
      "moneyLine": 150
    },
    "close": {
      "moneyLine": 155
    }
  },
  "homeTeamOdds": {
    "favorite": true,
    "underdog": false,
    "moneyLine": -175,
    "spreadOdds": -110,
    "open": {
      "moneyLine": -170
    },
    "current": {
      "moneyLine": -175
    },
    "close": {
      "moneyLine": -180
    }
  }
}
```

---

### 2.9 News Endpoint (Estimated)

**URL:** `https://site.api.espn.com/apis/site/v2/sports/football/nfl/news`

**Description:** Returns latest NFL news articles.

**Query Parameters:**
- `limit` (optional): Number of articles to return

**Example Request:**
```
GET https://site.api.espn.com/apis/site/v2/sports/football/nfl/news?limit=10
```

---

### 2.10 Injuries Endpoint (Experimental)

**URL:** `https://site.api.espn.com/apis/site/v2/sports/football/nfl/injuries`

**Description:** Returns injury reports for NFL teams/players.

**Status:** ⚠️ Unstable - Endpoint structure may vary or be unavailable.

---

### 2.11 Highlights Endpoint (Experimental)

**URL:** `https://site.api.espn.com/apis/site/v2/sports/football/nfl/events/{eventId}/videos`

**Description:** Returns video highlights for a specific game.

**Status:** ⚠️ Unstable - Endpoint structure may vary or be unavailable.

---

## 3. NFL Team IDs Reference

| Team ID | Team Name | Abbreviation | UID |
|---------|-----------|--------------|-----|
| 1 | Atlanta Falcons | ATL | s:20~l:28~t:1 |
| 2 | Buffalo Bills | BUF | s:20~l:28~t:2 |
| 3 | Chicago Bears | CHI | s:20~l:28~t:3 |
| 4 | Cincinnati Bengals | CIN | s:20~l:28~t:4 |
| 5 | Cleveland Browns | CLE | s:20~l:28~t:5 |
| 6 | Dallas Cowboys | DAL | s:20~l:28~t:6 |
| 7 | Denver Broncos | DEN | s:20~l:28~t:7 |
| 8 | Detroit Lions | DET | s:20~l:28~t:8 |
| 9 | Green Bay Packers | GB | s:20~l:28~t:9 |
| 10 | Tennessee Titans | TEN | s:20~l:28~t:10 |
| 11 | Indianapolis Colts | IND | s:20~l:28~t:11 |
| 12 | Kansas City Chiefs | KC | s:20~l:28~t:12 |
| 13 | Las Vegas Raiders | LV | s:20~l:28~t:13 |
| 14 | Los Angeles Rams | LAR | s:20~l:28~t:14 |
| 15 | Miami Dolphins | MIA | s:20~l:28~t:15 |
| 16 | Minnesota Vikings | MIN | s:20~l:28~t:16 |
| 17 | New England Patriots | NE | s:20~l:28~t:17 |
| 18 | New Orleans Saints | NO | s:20~l:28~t:18 |
| 19 | New York Giants | NYG | s:20~l:28~t:19 |
| 20 | New York Jets | NYJ | s:20~l:28~t:20 |
| 21 | Philadelphia Eagles | PHI | s:20~l:28~t:21 |
| 22 | Arizona Cardinals | ARI | s:20~l:28~t:22 |
| 23 | Pittsburgh Steelers | PIT | s:20~l:28~t:23 |
| 24 | Los Angeles Chargers | LAC | s:20~l:28~t:24 |
| 25 | San Francisco 49ers | SF | s:20~l:28~t:25 |
| 26 | Seattle Seahawks | SEA | s:20~l:28~t:26 |
| 27 | Tampa Bay Buccaneers | TB | s:20~l:28~t:27 |
| 28 | Washington Commanders | WAS | s:20~l:28~t:28 |
| 29 | Carolina Panthers | CAR | s:20~l:28~t:29 |
| 30 | Jacksonville Jaguars | JAX | s:20~l:28~t:30 |
| 33 | Baltimore Ravens | BAL | s:20~l:28~t:33 |
| 34 | Houston Texans | HOU | s:20~l:28~t:34 |

**Note:** Team IDs may change. Always fetch from API when possible.

---

## 4. Event ID Format

**Format:** `401XXXXXX` (9 digits)

**Structure:**
- `401` - NFL sport/league identifier
- `XXXXXX` - Sequential game identifier

**Example Event IDs:**
- `401220339` - Regular season game
- `401585673` - Playoff game (may differ)

**Notes:**
- Event IDs are unique per game/event
- Event IDs can be extracted from scoreboard or schedule endpoints
- Event IDs are consistent across all endpoints

---

## 5. Rate Limiting & Best Practices

### 5.1 Rate Limiting Guidelines

**Observed Behavior:**
- No official rate limit documented
- 429 (Too Many Requests) responses possible
- 403 (Forbidden) responses possible for excessive requests
- IP-based throttling suspected

**Recommended Practices:**
- **1 request per second per endpoint** (as per PRD)
- Implement exponential backoff for 429/403 responses
- Use caching (30-second TTL minimum)
- Respect `Retry-After` headers if present
- Rotate User-Agent headers
- Use connection pooling

### 5.2 Caching Strategy

**Recommended Cache Settings:**
- **TTL:** 30 seconds (scoreboard, live games)
- **TTL:** 5 minutes (standings, rosters, schedules)
- **TTL:** 1 hour (historical game data)
- **Max Entries:** 500 (LRU cache)

**Cache Keys:**
```
cache_key = f"{endpoint}:{params_hash}"
```

### 5.3 Error Handling

**Common HTTP Status Codes:**
- `200 OK` - Success
- `404 Not Found` - Endpoint/resource not found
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
    log_error("Resource not found")
    return None
else:
    log_error(f"Unexpected error: {response.status}")
    use_cached_data()
```

---

## 6. Third-Party Libraries & Tools

### 6.1 Python Libraries

#### 6.1.1 nfl-api-client
- **URL:** https://nfl-api-client.readthedocs.io/
- **Install:** `pip install nfl-api-client`
- **Features:** Roster, depth charts, standings, stats
- **Status:** ✅ Actively maintained

#### 6.1.2 espn-api
- **URL:** https://pypi.org/project/espn-api/
- **Install:** `pip install espn_api`
- **Features:** Fantasy Football/Basketball API
- **Status:** ✅ Community maintained

#### 6.1.3 PyESPN
- **URL:** https://enderlocke.github.io/pyespn/
- **Install:** `pip install pyespn`
- **Features:** Unified interface for multiple sports
- **Status:** ✅ Actively developed

#### 6.1.4 lukhed-sports
- **URL:** https://pypi.org/project/lukhed-sports/
- **Install:** `pip install lukhed-sports`
- **Features:** Team/player statistics, rosters
- **Status:** ✅ Available

### 6.2 JavaScript/TypeScript Libraries

#### 6.2.1 @mikelaferriere/espn-api
- **URL:** https://mikelaferriere.github.io/espn-api/
- **Install:** `npm install @mikelaferriere/espn-api`
- **Features:** TypeScript wrapper with type mappings
- **Status:** ✅ Maintained

#### 6.2.2 espn-ff-api
- **URL:** https://www.npmjs.com/package/espn-ff-api
- **Install:** `npm install espn-ff-api`
- **Features:** Fantasy Football API access
- **Status:** ✅ Available

### 6.3 R Packages

#### 6.3.1 fflr
- **URL:** https://k5cents.github.io/fflr/
- **Install:** `remotes::install_github("k5cents/fflr")`
- **Features:** ESPN v3 API data parsing
- **Status:** ⚠️ Removed from CRAN, available on GitHub

---

## 7. Legal & Ethical Considerations

### 7.1 Terms of Service

**Key Points:**
- ESPN's public API is **not officially documented**
- No explicit prohibition in current ToS
- Commercial use may require permission
- Data scraping may violate ToS

**Recommendation:** Review ESPN's Terms of Service before commercial deployment.

### 7.2 Attribution Requirements

**ESPN Branding Guidelines:**
- Must display ESPN logo on pages/screens showing ESPN data
- Logo must link to http://espn.go.com/
- Logo should be adjacent to ESPN content
- Reference: https://a.espncdn.com/prod/assets/apis/pdfs/espn_api_branding_guide_10-12-11.pdf

### 7.3 Data Usage

**Best Practices:**
- Use data responsibly
- Don't overload ESPN servers
- Implement proper rate limiting
- Cache data appropriately
- Attribute ESPN as data source
- Monitor for ToS changes

---

## 8. API Stability & Maintenance

### 8.1 Stability Concerns

**Risks:**
- ⚠️ Endpoints may change without notice
- ⚠️ Response structure may vary
- ⚠️ Endpoints may be removed
- ⚠️ Rate limiting may be enforced
- ⚠️ IP blocking possible

### 8.2 Mitigation Strategies

1. **Defensive Programming:**
   - Validate all response schemas
   - Handle missing fields gracefully
   - Implement fallback mechanisms

2. **Monitoring:**
   - Track API response times
   - Monitor error rates
   - Alert on schema changes
   - Log endpoint failures

3. **Versioning:**
   - Version API client code
   - Maintain backward compatibility
   - Document breaking changes

4. **Backup Plans:**
   - Cache critical data locally
   - Consider alternative data sources
   - Implement graceful degradation

---

## 9. Data Schema Patterns

### 9.1 Common Response Fields

**Team Object:**
```json
{
  "id": "string",
  "uid": "string",
  "location": "string",
  "name": "string",
  "abbreviation": "string",
  "displayName": "string",
  "shortDisplayName": "string",
  "color": "hex",
  "alternateColor": "hex",
  "isActive": boolean,
  "venue": {"id": "string"},
  "links": [...],
  "logo": "url"
}
```

**Competitor Object:**
```json
{
  "id": "string",
  "uid": "string",
  "type": "team",
  "order": number,
  "homeAway": "home|away",
  "team": {...},
  "score": "string",
  "linescores": [{"value": number}],
  "statistics": [...],
  "records": [...]
}
```

**Status Object:**
```json
{
  "clock": number,
  "displayClock": "string",
  "period": number,
  "type": {
    "id": "string",
    "name": "STATUS_FINAL|STATUS_IN_PROGRESS|STATUS_SCHEDULED",
    "state": "pre|in|post",
    "completed": boolean,
    "description": "string",
    "detail": "string",
    "shortDetail": "string"
  }
}
```

**Athlete Object:**
```json
{
  "id": "string",
  "uid": "string",
  "guid": "string",
  "firstName": "string",
  "lastName": "string",
  "fullName": "string",
  "displayName": "string",
  "shortName": "string",
  "weight": number,
  "displayWeight": "string",
  "height": number,
  "displayHeight": "string",
  "age": number,
  "dateOfBirth": "YYYY-MM-DD",
  "jersey": "string",
  "headshot": {
    "href": "url",
    "alt": "string"
  },
  "position": {
    "id": "string",
    "name": "string",
    "displayName": "string",
    "abbreviation": "string",
    "leaf": boolean,
    "parent": {...}
  },
  "injuries": [...],
  "experience": {
    "years": number
  },
  "status": {
    "id": "string",
    "name": "string",
    "displayName": "string",
    "abbreviation": "string"
  }
}
```

---

## 10. Implementation Recommendations

### 10.1 Client Architecture

**Recommended Structure:**
```
espn-nfl-client/
├── client.py          # Main client class
├── endpoints.py       # Endpoint definitions
├── schemas.py         # Response schemas (Zod/Pydantic)
├── cache.py           # Caching layer
├── rate_limiter.py    # Rate limiting logic
├── errors.py          # Custom exceptions
└── utils.py           # Helper functions
```

### 10.2 Schema Validation

**Recommended:** Use Zod (TypeScript) or Pydantic (Python) for response validation.

**Example (Pydantic):**
```python
from pydantic import BaseModel

class Team(BaseModel):
    id: str
    uid: str
    location: str
    name: str
    abbreviation: str
    displayName: str
    logo: str
```

### 10.3 Error Handling

**Recommended Approach:**
```python
class ESPNAPIError(Exception):
    pass

class ESPNRateLimitError(ESPNAPIError):
    pass

class ESPNNotFoundError(ESPNAPIError):
    pass
```

### 10.4 Caching Implementation

**Recommended:** Use LRU cache with TTL.

**Example (Python):**
```python
from functools import lru_cache
from datetime import datetime, timedelta

cache_ttl = {
    'scoreboard': timedelta(seconds=30),
    'standings': timedelta(minutes=5),
    'roster': timedelta(minutes=5),
    'schedule': timedelta(minutes=5),
}
```

---

## 11. Testing & Development

### 11.1 Test Endpoints

**Recommended Test URLs:**
```
# Scoreboard (should always work)
https://site.api.espn.com/apis/site/v2/sports/football/nfl/scoreboard

# Event Summary (use known event ID)
https://site.api.espn.com/apis/site/v2/sports/football/nfl/summary?event=401220339

# Team Roster (Kansas City Chiefs)
https://site.api.espn.com/apis/site/v2/sports/football/nfl/teams/12/roster

# Standings
https://site.api.espn.com/apis/site/v2/sports/football/nfl/standings
```

### 11.2 Development Tools

- **Postman/Insomnia:** API testing
- **curl:** Command-line testing
- **Browser DevTools:** Network inspection
- **JSON validators:** Schema validation

---

## 12. Alternative Data Sources

### 12.1 Official NFL APIs

**Options:**
- NFL Official API (requires registration, may have fees)
- NFL Game Pass API (limited access)

### 12.2 Third-Party Providers

**Commercial Options:**
- **Sportradar:** Comprehensive sports data API (paid)
- **Stats Perform:** Sports data and analytics (paid)
- **SportsDataIO:** NFL API with official data (paid)
- **The Odds API:** Betting odds aggregation (paid)

### 12.3 Free Alternatives

- **NFL.com:** Web scraping (less reliable)
- **Pro Football Reference:** Web scraping (statistics)
- **GitHub Community APIs:** Various unofficial APIs

---

## 13. Community Resources

### 13.1 GitHub Repositories

- **pseudo-r/Public-ESPN-API:** Community documentation
  - URL: https://github.com/pseudo-r/Public-ESPN-API
  - Status: Community maintained

### 13.2 Documentation Sites

- **ScrapeCreators Blog:** ESPN API access guide
  - URL: https://scrapecreators.com/blog/espn-api-free-sports-data
  - Content: Practical examples and considerations

### 13.3 Discussion Forums

- **Reddit:** r/fantasyfootball (API discussions)
- **Stack Overflow:** ESPN API tags
- **GitHub Discussions:** Various ESPN API projects

---

## 14. Future Considerations

### 14.1 API Changes

**Monitoring:**
- Set up automated endpoint health checks
- Monitor response structure changes
- Track new endpoint availability
- Watch for deprecation notices (unlikely)

### 14.2 Feature Roadmap

**Potential Additions:**
- Real-time WebSocket support (unlikely)
- Official API documentation (unlikely)
- Enhanced play-by-play data
- Advanced statistics endpoints
- Injury report standardization
- Video highlight API stabilization

### 14.3 Migration Planning

**If API Changes:**
1. Identify alternative endpoints
2. Update schema validations
3. Migrate cached data if needed
4. Update documentation
5. Notify users of changes

---

## 15. Conclusion

ESPN's public API for NFL data provides valuable access to scores, standings, rosters, schedules, and game summaries. However, the unofficial nature of the API requires:

1. **Robust Error Handling:** Implement graceful degradation
2. **Rate Limiting:** Respect server resources
3. **Caching:** Minimize API calls
4. **Schema Validation:** Handle varying response structures
5. **Monitoring:** Track API health and changes
6. **Legal Compliance:** Follow attribution requirements

**Recommended Approach:**
- Use third-party libraries when possible
- Implement comprehensive caching
- Monitor API health continuously
- Have backup data sources ready
- Follow ESPN's branding guidelines

---

## 16. References

1. **ESPN Branding Guide:**
   - https://a.espncdn.com/prod/assets/apis/pdfs/espn_api_branding_guide_10-12-11.pdf

2. **Community Documentation:**
   - https://github.com/pseudo-r/Public-ESPN-API

3. **Third-Party Libraries:**
   - nfl-api-client: https://nfl-api-client.readthedocs.io/
   - PyESPN: https://enderlocke.github.io/pyespn/
   - @mikelaferriere/espn-api: https://mikelaferriere.github.io/espn-api/

4. **Alternative Data Sources:**
   - SportsDataIO: https://discoverylab.sportsdata.io/developers/api-documentation/nfl

5. **Model Context Protocol:**
   - SDK: https://github.com/modelcontextprotocol/sdk

---

## 17. Appendix: Quick Reference

### 17.1 Common Endpoints

| Endpoint | URL Pattern | Status |
|----------|-------------|--------|
| Scoreboard | `/apis/site/v2/sports/football/nfl/scoreboard` | ✅ Stable |
| Event Summary | `/apis/site/v2/sports/football/nfl/summary?event={id}` | ✅ Stable |
| Standings | `/apis/site/v2/sports/football/nfl/standings` | ✅ Stable |
| Team Roster | `/apis/site/v2/sports/football/nfl/teams/{id}/roster` | ✅ Stable |
| Team Schedule | `/apis/site/v2/sports/football/nfl/teams/{id}/schedule` | ✅ Stable |
| Team Info | `/apis/site/v2/sports/football/nfl/teams/{id}` | ✅ Stable |
| Play-by-Play | `site.web.api.espn.com/v2/sports/football/nfl/summary?event={id}` | ⚠️ Variable |
| Betting Odds | `sports.core.api.espn.com/v2/sports/football/nfl/events/{id}/competitions/{id}/odds` | ⚠️ Variable |
| News | `/apis/site/v2/sports/football/nfl/news` | 🧪 Experimental |
| Injuries | `/apis/site/v2/sports/football/nfl/injuries` | 🧪 Experimental |
| Highlights | `/apis/site/v2/sports/football/nfl/events/{id}/videos` | 🧪 Experimental |

### 17.2 Status Codes Reference

| Code | Meaning | Action |
|------|---------|--------|
| `200` | Success | Process response |
| `404` | Not Found | Log error, return None |
| `429` | Rate Limited | Wait + retry with backoff |
| `403` | Forbidden | Use cached data, log warning |
| `500` | Server Error | Retry or use cached data |

### 17.3 Common Query Parameters

| Parameter | Usage | Example |
|-----------|-------|---------|
| `dates` | Date range (YYYYMMDD) | `?dates=20251017` |
| `season` | Year | `?season=2025` |
| `seasontype` | Season type (2=regular, 3=playoffs) | `?seasontype=2` |
| `week` | Week number | `?week=1` |
| `event` | Event ID | `?event=401220339` |
| `limit` | Result limit | `?limit=10` |

---

**End of Report**

*Last Updated: January 2025*
*For questions or updates, refer to community resources or ESPN's official channels.*

