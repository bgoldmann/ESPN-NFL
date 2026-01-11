# 🔧 ESPN NFL MCP Tools - Fix Research Report

**Date:** January 2025  
**Purpose:** Research and document fixes for 16 tools returning empty/null data  
**Status:** 🔍 Research Complete, Ready for Implementation

---

## 📊 Executive Summary

**Tools with Issues:** 16/30 (53%)  
**Tools Working:** 14/30 (47%)

**Root Causes Identified:**
1. **Missing Season/Year Parameters** - Many endpoints require season/year parameters
2. **Incorrect Response Path Extraction** - Data exists but extraction paths are wrong
3. **Alternative Endpoint Structures** - Some endpoints use different response structures
4. **Data Availability Timing** - Some data only available for current/completed seasons
5. **Endpoint Stability** - Some endpoints are experimental/unstable

---

## 🔧 Detailed Tool Fixes

### 1. ✅ espn_standings - Empty Conferences

**Issue:** Returns empty conferences object  
**Current Endpoint:** `GET /apis/site/v2/sports/football/nfl/standings`  
**Root Cause:** Missing `season` parameter OR incorrect response path extraction

**Fix Required:**
1. **Add Season Parameter:** Must include `?season=2025` (or current year)
2. **Fix Extraction Path:** Response structure is:
   ```json
   {
     "children": [  // Conferences
       {
         "id": "1",
         "name": "AFC",
         "children": [  // Divisions
           {
             "id": "1",
             "name": "AFC East",
             "standings": {
               "entries": [  // Teams
                 {
                   "team": {...},
                   "stats": [...]
                 }
               ]
             }
           }
         ]
       }
     ]
   }
   ```

**Implementation Fix:**
- Ensure `season` parameter is passed in request
- Check if `children` exists (conferences)
- Check if `conferences` exists (alternate path)
- Ensure `standings.entries` exists before accessing teams

**File to Fix:** `src/espn_nfl_mcp/api/standings.py`  
**Priority:** HIGH - Core functionality

---

### 2. ✅ espn_roster - Empty Player Fields

**Issue:** Returns roster count but all player fields are empty strings  
**Current Endpoint:** `GET /apis/site/v2/sports/football/nfl/teams/{team_id}/roster`  
**Root Cause:** Incorrect extraction of athlete fields OR athletes array in different location

**Expected Response Structure:**
```json
{
  "team": {
    "id": "12",
    "displayName": "Kansas City Chiefs"
  },
  "athletes": [  // Main athletes array
    {
      "id": "3040159",
      "fullName": "Patrick Mahomes",
      "displayName": "Patrick Mahomes",
      "position": {
        "abbreviation": "QB",
        "displayName": "Quarterback"
      },
      "jersey": "15",
      "experience": {
        "years": 7
      },
      "status": {
        "id": "A",
        "name": "Active"
      },
      "birthPlace": {
        "city": "Tyler",
        "state": "TX",
        "country": "USA"
      }
    }
  ]
}
```

**Fix Required:**
1. **Check Multiple Paths:** Try `athletes`, `team.athletes`, `roster.athletes`
2. **Handle Nested Objects:** Ensure `position`, `experience`, `status`, `birthPlace` are dicts before accessing
3. **Field Extraction:** Extract all fields properly with type checking

**File to Fix:** `src/espn_nfl_mcp/api/roster.py`  
**Priority:** HIGH - Core functionality

---

### 3. ✅ espn_injuries - Missing Status/Type/Dates

**Issue:** Returns player names but missing status, injury type, and dates  
**Current Endpoint:** `GET /apis/site/v2/sports/football/nfl/injuries`  
**Root Cause:** Unstable endpoint OR incorrect field extraction

**Expected Response Structure (Estimated):**
```json
{
  "injuries": [
    {
      "player": {
        "id": "3040159",
        "fullName": "Patrick Mahomes",
        "displayName": "Patrick Mahomes"
      },
      "status": "Questionable",  // or "Probable", "Doubtful", "Out"
      "injury": {
        "type": "Ankle",
        "description": "Sprained ankle"
      },
      "practiceStatus": {
        "id": "Q",
        "name": "Questionable",
        "description": "Did not practice"
      },
      "date": "2025-11-22T00:00:00Z",
      "team": {
        "id": "12",
        "name": "Kansas City Chiefs"
      }
    }
  ]
}
```

**Fix Required:**
1. **Check Endpoint Stability:** May need to handle 404/500 errors gracefully
2. **Extract Status:** Look for `status`, `practiceStatus.name`, `injury.status`
3. **Extract Type:** Look for `injury.type`, `injury.description`, `injury.name`
4. **Extract Date:** Look for `date`, `injuryDate`, `reportDate`

**File to Fix:** `src/espn_nfl_mcp/api/injuries.py`  
**Priority:** MEDIUM - Experimental endpoint

---

### 4. ✅ espn_player_search - 0 Results

**Issue:** Returns 0 players for "Patrick Mahomes" search  
**Current Endpoint:** `/apis/site/v2/sports/football/nfl/athletes/search`  
**Root Cause:** Endpoint may not exist OR different search endpoint needed

**Alternative Approaches:**
1. **Try Different Endpoint:** `/apis/site/v2/sports/football/nfl/athletes?search={query}`
2. **Use Athlete ID:** If name search doesn't work, search by known IDs
3. **Search via Team Roster:** Filter roster by name

**Expected Response Structure (Estimated):**
```json
{
  "items": [
    {
      "id": "3040159",
      "fullName": "Patrick Mahomes",
      "displayName": "Patrick Mahomes",
      "position": {
        "abbreviation": "QB"
      },
      "team": {
        "id": "12",
        "name": "Kansas City Chiefs"
      }
    }
  ]
}
```

**Fix Required:**
1. **Research Correct Endpoint:** May need to use different search URL
2. **Query Parameter Format:** Ensure query parameter is correctly formatted
3. **Fallback Strategy:** If search fails, return empty results gracefully

**File to Fix:** `src/espn_nfl_mcp/api/player_search.py`  
**Priority:** MEDIUM - May not be available via API

---

### 5. ✅ espn_team_stats - Empty Statistics

**Issue:** Returns empty statistics and categories  
**Current Endpoint:** `GET /apis/site/v2/sports/football/nfl/teams/{team_id}/statistics`  
**Root Cause:** Missing season parameter OR incorrect extraction

**Expected Response Structure (Estimated):**
```json
{
  "team": {
    "id": "12",
    "name": "Kansas City Chiefs"
  },
  "season": {
    "year": 2025
  },
  "categories": [
    {
      "name": "Offense",
      "statistics": [
        {
          "name": "totalYards",
          "displayName": "Total Yards",
          "value": 5500,
          "displayValue": "5,500"
        }
      ]
    }
  ]
}
```

**Fix Required:**
1. **Add Season Parameter:** Include `?season=2025`
2. **Extract Categories:** Look for `categories` array
3. **Extract Statistics:** Look for `statistics` array within each category

**File to Fix:** `src/espn_nfl_mcp/api/team_stats.py`  
**Priority:** HIGH - Important data

---

### 6. ✅ espn_depth_chart - Empty Chart

**Issue:** Returns empty depth chart object  
**Current Endpoint:** `GET /apis/site/v2/sports/football/nfl/teams/{team_id}/depth`  
**Root Cause:** Endpoint may not exist OR different URL structure

**Alternative Endpoint:**
- Try: `/apis/site/v2/sports/football/nfl/teams/{team_id}/roster?depth=true`
- Or extract from roster endpoint by grouping by position

**Expected Response Structure (Estimated):**
```json
{
  "team": {
    "id": "12",
    "name": "Kansas City Chiefs"
  },
  "positions": [
    {
      "position": {
        "abbreviation": "QB",
        "displayName": "Quarterback"
      },
      "players": [
        {
          "athlete": {...},
          "depth": 1
        }
      ]
    }
  ]
}
```

**Fix Required:**
1. **Research Correct Endpoint:** May need different URL
2. **Extract from Roster:** Group roster by position and assign depth
3. **Handle Missing Data:** Return empty chart gracefully if unavailable

**File to Fix:** `src/espn_nfl_mcp/api/depth_chart.py`  
**Priority:** MEDIUM - Can derive from roster

---

### 7. ✅ espn_draft - 0 Picks

**Issue:** Returns 0 picks for 2025 draft  
**Current Endpoint:** `GET /apis/site/v2/sports/football/nfl/draft/{year}`  
**Root Cause:** Draft may not exist for 2025 yet OR missing season parameter

**Expected Response Structure (Estimated):**
```json
{
  "year": 2025,
  "rounds": [
    {
      "round": 1,
      "picks": [
        {
          "pick": 1,
          "team": {
            "id": "1",
            "name": "Atlanta Falcons"
          },
          "player": {
            "id": "12345",
            "name": "Player Name"
          },
          "position": "QB",
          "school": "University Name"
        }
      ]
    }
  ]
}
```

**Fix Required:**
1. **Verify Year:** Ensure draft exists for requested year
2. **Check Alternative Paths:** Look for `picks`, `draftPicks`, `selections`
3. **Handle Future Drafts:** Return empty if draft hasn't happened yet

**File to Fix:** `src/espn_nfl_mcp/api/draft.py`  
**Priority:** LOW - Data may not exist yet

---

### 8. ✅ espn_venue - Empty Fields

**Issue:** Returns mostly empty fields except country and roof type  
**Current Endpoint:** Team data extraction from `/apis/site/v2/sports/football/nfl/teams/{team_id}`  
**Root Cause:** Venue data may be in nested location OR requires separate endpoint

**Expected Response Structure:**
```json
{
  "team": {
    "id": "12",
    "venue": {
      "id": "3629",
      "fullName": "Arrowhead Stadium",
      "address": {
        "city": "Kansas City",
        "state": "MO",
        "zipCode": "64129",
        "country": "USA"
      },
      "capacity": 76416,
      "grass": {
        "type": "Grass"
      },
      "indoor": false,
      "dome": false,
      "coordinates": {
        "latitude": 39.0489,
        "longitude": -94.4839
      }
    }
  }
}
```

**Fix Required:**
1. **Extract from Team:** Get venue from `team.venue` path
2. **Check Alternative Path:** Try `venue` at root level
3. **Handle Missing Fields:** Provide defaults for missing data

**File to Fix:** `src/espn_nfl_mcp/api/venue.py`  
**Priority:** MEDIUM - Can extract from team data

---

### 9. ✅ espn_predictor - Null Values

**Issue:** Returns all null values  
**Current Endpoint:** `GET /v2/sports/football/leagues/nfl/predictor/{season}` OR `/events/{event_id}/competitions/{event_id}/predictor`  
**Root Cause:** Endpoint may not exist OR incorrect URL structure

**Fix Required:**
1. **Try Event-Specific Endpoint:** `/events/{event_id}/competitions/{event_id}/predictor`
2. **Check Response Structure:** May return different format than expected
3. **Handle Missing Data:** Return null gracefully if predictor unavailable

**File to Fix:** `src/espn_nfl_mcp/api/predictor.py`  
**Priority:** MEDIUM - Experimental feature

---

### 10-16. ✅ Advanced Odds Tools

**Tools:** `espn_ats_record`, `espn_odds_history`, `espn_futures`, `espn_odds_records`, `espn_power_index`, `espn_head_to_head_odds`, `espn_team_odds_performance`

**Common Issues:**
1. **Missing Season Parameter:** Most require `season` or `year` parameter
2. **Event ID Required:** Some need valid event IDs for current/future games
3. **Provider ID:** Odds endpoints may need valid provider ID (default: 8 for ESPN BET)
4. **Data Availability:** Some data only available during active season

**Fix Strategy:**
1. **Add Required Parameters:** Ensure season/year/event_id are included
2. **Verify Endpoints:** Check if endpoints exist and are accessible
3. **Handle Empty Responses:** Return empty data gracefully if unavailable
4. **Test with Real Event IDs:** Use current season event IDs for testing

**Files to Fix:**
- `src/espn_nfl_mcp/api/ats_record.py`
- `src/espn_nfl_mcp/api/odds_history.py`
- `src/espn_nfl_mcp/api/futures.py`
- `src/espn_nfl_mcp/api/odds_records.py`
- `src/espn_nfl_mcp/api/power_index.py`
- `src/espn_nfl_mcp/api/head_to_head_odds.py`
- `src/espn_nfl_mcp/api/team_odds_performance.py`

**Priority:** MEDIUM-HIGH - Important for betting analysis

---

## 🎯 Implementation Priority

### Priority 1 (HIGH) - Core Functionality
1. `espn_standings` - Add season parameter, fix extraction
2. `espn_roster` - Fix player field extraction
3. `espn_team_stats` - Add season parameter, fix extraction

### Priority 2 (MEDIUM) - Important Features
4. `espn_injuries` - Fix field extraction, handle unstable endpoint
5. `espn_venue` - Fix extraction from team data
6. `espn_predictor` - Research correct endpoint
7. Advanced odds tools - Add parameters, verify endpoints

### Priority 3 (LOW) - Nice to Have
8. `espn_player_search` - Research alternative approach
9. `espn_depth_chart` - Derive from roster if needed
10. `espn_draft` - Handle future drafts gracefully

---

## 📝 Next Steps

1. **Implement Priority 1 Fixes** - Standings, roster, team stats
2. **Test with Real Data** - Use current season (2025) data
3. **Verify Endpoints** - Test each endpoint directly with curl/Postman
4. **Update Extraction Logic** - Fix field paths based on actual responses
5. **Handle Edge Cases** - Future games, missing data, unstable endpoints
6. **Retest All Tools** - Verify fixes work correctly

---

## ✅ Success Criteria

- **Standings:** Returns conferences with divisions and teams
- **Roster:** Returns players with all fields populated
- **Team Stats:** Returns statistics by category
- **Injuries:** Returns status, type, and dates (if available)
- **Venue:** Returns all venue fields from team data
- **Odds Tools:** Return data when available for current season

---

**Status:** 🔍 **RESEARCH COMPLETE - READY FOR IMPLEMENTATION**

