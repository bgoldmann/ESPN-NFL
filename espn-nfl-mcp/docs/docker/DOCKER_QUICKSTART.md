# 🐳 Docker Quick Start Guide

**Quick reference for deploying ESPN NFL MCP Server with Docker**

---

## ⚡ Quick Commands

### Production

```bash
# Build and start
docker-compose up -d

# View logs
docker-compose logs -f

# Stop
docker-compose down

# Rebuild
docker-compose build && docker-compose up -d
```

### Development

```bash
# Build and start dev environment
docker-compose -f docker-compose.dev.yml up -d

# Open shell
docker-compose -f docker-compose.dev.yml exec espn-nfl-mcp-dev /bin/bash

# Stop
docker-compose -f docker-compose.dev.yml down
```

### Using Makefile

```bash
# Production
make build      # Build image
make up         # Start container
make logs       # View logs
make down       # Stop container
make health     # Health check

# Development
make build-dev  # Build dev image
make up-dev     # Start dev container
make shell      # Open shell
make down-dev   # Stop dev container

# Testing
make test       # Run tests

# Maintenance
make clean      # Remove containers
make prune      # Deep clean
```

---

## 🚀 First Time Setup

```bash
# 1. Clone repository
git clone <repo-url>
cd espn-nfl-mcp

# 2. Build Docker image
docker-compose build

# 3. Start server
docker-compose up -d

# 4. Verify it's running
docker-compose ps
docker-compose logs espn-nfl-mcp

# 5. Test health check
docker-compose exec espn-nfl-mcp python3 -c \
  "import sys; sys.path.insert(0, 'src'); from espn_nfl_mcp.server import app; print('✅ OK')"
```

---

## 🌐 HTTP Mode (Optional)

To run in HTTP mode instead of stdio:

```bash
# Modify docker-compose.yml or run manually:
docker-compose run --rm -p 8000:8000 espn-nfl-mcp \
    python3 scripts/http_server.py 8000

# Test HTTP endpoint
curl http://localhost:8000/health
curl http://localhost:8000/tools
curl -X POST http://localhost:8000/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name": "espn_scoreboard", "arguments": {"date": "today"}}'
```

---

## 📋 Environment Variables

Create `.env` file:

```bash
ESPN_RATE_LIMIT=1.0
ESPN_TIMEOUT=10.0
CACHE_MAX_SIZE=500
LOG_LEVEL=INFO
```

Or set in `docker-compose.yml`:

```yaml
environment:
  - ESPN_RATE_LIMIT=1.0
  - LOG_LEVEL=INFO
```

---

## 🔍 Troubleshooting

**Container won't start:**
```bash
docker-compose logs espn-nfl-mcp
docker-compose ps
```

**Import errors:**
```bash
docker-compose exec espn-nfl-mcp pip list
docker-compose exec espn-nfl-mcp python3 -c "import espn_nfl_mcp"
```

**Rebuild from scratch:**
```bash
docker-compose down -v
docker-compose build --no-cache
docker-compose up -d
```

---

**For complete documentation, see [DOCKER.md](DOCKER.md)**

