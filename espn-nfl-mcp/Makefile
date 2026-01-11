# Makefile for ESPN NFL MCP Server Docker operations

.PHONY: help build build-dev up up-dev down logs shell test clean

# Default target
help:
	@echo "ESPN NFL MCP Server - Docker Commands"
	@echo ""
	@echo "Production:"
	@echo "  make build      - Build production Docker image"
	@echo "  make up         - Start production container"
	@echo "  make down       - Stop production container"
	@echo "  make logs       - View container logs"
	@echo ""
	@echo "Development:"
	@echo "  make build-dev  - Build development Docker image"
	@echo "  make up-dev     - Start development container"
	@echo "  make down-dev   - Stop development container"
	@echo "  make shell      - Open shell in running container"
	@echo ""
	@echo "Testing:"
	@echo "  make test       - Run tests in Docker container"
	@echo ""
	@echo "Maintenance:"
	@echo "  make clean      - Remove containers and images"
	@echo "  make prune      - Clean up Docker system"

# Production
build:
	docker-compose build

up:
	docker-compose up -d

down:
	docker-compose down

logs:
	docker-compose logs -f espn-nfl-mcp

# Development
build-dev:
	docker-compose -f docker-compose.dev.yml build

up-dev:
	docker-compose -f docker-compose.dev.yml up -d

down-dev:
	docker-compose -f docker-compose.dev.yml down

shell:
	docker-compose exec espn-nfl-mcp /bin/bash || \
	docker-compose -f docker-compose.dev.yml exec espn-nfl-mcp-dev /bin/bash

# Testing
test:
	docker-compose -f docker-compose.dev.yml --profile testing up --abort-on-container-exit espn-nfl-mcp-tests

# Maintenance
clean:
	docker-compose down -v
	docker-compose -f docker-compose.dev.yml down -v
	docker rmi espn-nfl-mcp:latest espn-nfl-mcp:dev 2>/dev/null || true

prune:
	docker system prune -af --volumes

# Health check
health:
	@docker-compose ps
	@echo ""
	@docker-compose exec espn-nfl-mcp python3 -c "import sys; sys.path.insert(0, 'src'); from espn_nfl_mcp.server import app; print('✅ Server healthy')" || echo "❌ Server unhealthy"

