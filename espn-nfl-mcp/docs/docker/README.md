# Docker Documentation

Docker deployment and containerization guides for the ESPN NFL MCP Server.

## Contents

- **DOCKER.md** - Complete Docker deployment guide
- **DOCKER_QUICKSTART.md** - Quick reference for Docker commands
- **DOCKER_SETUP_COMPLETE.md** - Docker setup summary
- **DOCKER_FILES_CREATED.md** - Docker files documentation

## Quick Start

```bash
# Build and start
docker-compose build
docker-compose up -d

# View logs
docker-compose logs -f

# Run tests
docker-compose exec espn-nfl-mcp python3 scripts/test_tools_simple.py

# Stop
docker-compose down
```

## Docker Files

- `Dockerfile` - Production image
- `Dockerfile.dev` - Development image
- `docker-compose.yml` - Production configuration
- `docker-compose.dev.yml` - Development configuration
- `.dockerignore` - Build exclusions
- `Makefile` - Docker convenience commands

