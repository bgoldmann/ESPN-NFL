# Docker Deployment Guide - ESPN NFL MCP Server

**Version:** 2.0.0  
**Last Updated:** January 2025

---

## 📦 Quick Start

### Production Deployment

```bash
# Build and start the server
make build
make up

# View logs
make logs

# Stop the server
make down
```

Or using docker-compose directly:

```bash
docker-compose up -d
docker-compose logs -f
docker-compose down
```

### Development Deployment

```bash
# Build and start development container
make build-dev
make up-dev

# Open shell in container
make shell

# Stop development container
make down-dev
```

---

## 🏗️ Architecture

### Production Image (`Dockerfile`)

- **Base:** Python 3.11-slim (multi-stage build)
- **Size:** ~150-200MB (optimized)
- **Security:** Non-root user (`mcpuser`)
- **Mode:** stdio (default MCP protocol)

### Development Image (`Dockerfile.dev`)

- **Base:** Python 3.11-slim
- **Features:** Dev dependencies, test tools
- **Volume mounting:** Source code for hot reload
- **Mode:** Development with debugging

---

## 📋 Prerequisites

- Docker Engine 20.10+
- Docker Compose 2.0+
- 512MB RAM minimum
- 1GB disk space

---

## 🚀 Usage

### Mode 1: stdio (Default MCP Protocol)

The default mode uses stdio for MCP communication:

```bash
# Start container
docker-compose up -d

# Container runs and communicates via stdin/stdout
# Connect using MCP client (Claude Desktop, etc.)
```

### Mode 2: HTTP (Alternative)

For HTTP-based access, use the HTTP server script:

```bash
# Build with HTTP support
docker-compose build

# Run with HTTP server
docker-compose run --rm -p 8000:8000 espn-nfl-mcp \
    python3 scripts/http_server.py 8000

# Or modify docker-compose.yml:
# Uncomment ports section and change CMD to:
# CMD ["python3", "scripts/http_server.py", "8000"]
```

**HTTP Endpoints:**
- `GET /health` - Health check
- `GET /tools` - List all 31 tools
- `POST /tools/call` - Call a tool
- `GET /docs` - API documentation (Swagger)

**Example HTTP Call:**
```bash
curl -X POST http://localhost:8000/tools/call \
  -H "Content-Type: application/json" \
  -d '{
    "name": "espn_scoreboard",
    "arguments": {"date": "today"}
  }'
```

---

## ⚙️ Configuration

### Environment Variables

Set in `docker-compose.yml` or `.env` file:

```yaml
environment:
  # Rate limiting
  ESPN_RATE_LIMIT=1.0        # Requests per second
  ESPN_TIMEOUT=10.0          # Request timeout (seconds)
  ESPN_MAX_RETRIES=3         # Max retry attempts
  
  # Cache configuration
  CACHE_MAX_SIZE=500         # Max cache entries
  CACHE_LIVE_TTL=30          # Live game cache TTL (seconds)
  CACHE_COMPLETED_TTL=300    # Completed game cache TTL (seconds)
  CACHE_STATIC_TTL=3600      # Static data cache TTL (seconds)
  
  # Logging
  LOG_LEVEL=INFO             # DEBUG, INFO, WARNING, ERROR
  LOG_FORMAT=json            # json or text
```

### Custom Configuration

Create `.env` file:

```bash
ESPN_RATE_LIMIT=0.5
CACHE_MAX_SIZE=1000
LOG_LEVEL=DEBUG
```

Then reference in `docker-compose.yml`:
```yaml
env_file:
  - .env
```

---

## 🔍 Monitoring & Debugging

### View Logs

```bash
# Follow logs
make logs

# Or directly
docker-compose logs -f espn-nfl-mcp

# Last 100 lines
docker-compose logs --tail=100 espn-nfl-mcp
```

### Health Check

```bash
# Check container health
make health

# Or directly
docker-compose ps
docker-compose exec espn-nfl-mcp python3 -c \
  "import sys; sys.path.insert(0, 'src'); from espn_nfl_mcp.server import app; print('OK')"
```

### Container Shell

```bash
# Open shell in running container
make shell

# Or directly
docker-compose exec espn-nfl-mcp /bin/bash
```

---

## 🧪 Testing

### Run Tests in Docker

```bash
# Run all tests
make test

# Or directly
docker-compose -f docker-compose.dev.yml --profile testing up \
  --abort-on-container-exit espn-nfl-mcp-tests
```

### Interactive Testing

```bash
# Start dev container
make up-dev

# Run tests interactively
docker-compose -f docker-compose.dev.yml exec espn-nfl-mcp-dev \
  pytest tests/ -v

# Run specific test
docker-compose -f docker-compose.dev.yml exec espn-nfl-mcp-dev \
  pytest tests/test_scoreboard.py -v
```

---

## 📊 Resource Management

### Resource Limits

Default limits in `docker-compose.yml`:
- **CPU:** 1.0 core limit, 0.5 core reservation
- **Memory:** 512MB limit, 256MB reservation

Adjust as needed:
```yaml
deploy:
  resources:
    limits:
      cpus: '2.0'
      memory: 1G
```

### Persistent Cache (Optional)

To persist cache across restarts:

```yaml
volumes:
  - mcp-cache:/app/cache

volumes:
  mcp-cache:
```

---

## 🔒 Security

### Non-Root User

The container runs as non-root user `mcpuser` (UID 1000) for security.

### Image Scanning

```bash
# Scan for vulnerabilities (requires trivy)
trivy image espn-nfl-mcp:latest

# Or use docker scout
docker scout cves espn-nfl-mcp:latest
```

---

## 🛠️ Troubleshooting

### Container Won't Start

```bash
# Check logs
docker-compose logs espn-nfl-mcp

# Check container status
docker-compose ps

# Inspect container
docker-compose exec espn-nfl-mcp /bin/bash
```

### Import Errors

```bash
# Verify Python path
docker-compose exec espn-nfl-mcp python3 -c "import sys; print(sys.path)"

# Check installed packages
docker-compose exec espn-nfl-mcp pip list
```

### Memory Issues

```bash
# Increase memory limit in docker-compose.yml
deploy:
  resources:
    limits:
      memory: 1G
```

### Port Conflicts

```bash
# Check if port is in use
lsof -i :8000

# Change port in docker-compose.yml
ports:
  - "8001:8000"
```

---

## 📈 Production Deployment

### Docker Compose (Recommended)

```bash
# Production deployment
docker-compose -f docker-compose.yml up -d

# Enable auto-restart
# Already configured: restart: unless-stopped
```

### Kubernetes Deployment

```yaml
# Example Kubernetes deployment
apiVersion: apps/v1
kind: Deployment
metadata:
  name: espn-nfl-mcp
spec:
  replicas: 1
  selector:
    matchLabels:
      app: espn-nfl-mcp
  template:
    metadata:
      labels:
        app: espn-nfl-mcp
    spec:
      containers:
      - name: espn-nfl-mcp
        image: espn-nfl-mcp:latest
        resources:
          limits:
            memory: "512Mi"
            cpu: "1"
          requests:
            memory: "256Mi"
            cpu: "0.5"
```

### Docker Swarm

```bash
# Deploy to swarm
docker stack deploy -c docker-compose.yml espn-nfl-mcp

# View services
docker service ls

# View logs
docker service logs espn-nfl-mcp_espn-nfl-mcp
```

---

## 🔄 Updates & Maintenance

### Update Container

```bash
# Pull latest code
git pull

# Rebuild and restart
make build
make down
make up
```

### Clean Up

```bash
# Remove containers and volumes
make clean

# Deep clean (removes all unused Docker resources)
make prune
```

---

## 📝 Environment-Specific Configurations

### Development

Use `docker-compose.dev.yml`:
- Source code mounted as volumes
- Dev dependencies included
- Debug logging enabled

### Production

Use `docker-compose.yml`:
- Optimized image size
- Production dependencies only
- Health checks enabled
- Resource limits configured

### CI/CD

Example GitHub Actions:

```yaml
- name: Build Docker image
  run: docker-compose build

- name: Run tests
  run: docker-compose -f docker-compose.dev.yml --profile testing up --abort-on-container-exit

- name: Push to registry
  run: docker push your-registry/espn-nfl-mcp:latest
```

---

## 📚 Additional Resources

- [Docker Documentation](https://docs.docker.com/)
- [Docker Compose Documentation](https://docs.docker.com/compose/)
- [MCP Protocol Specification](https://modelcontextprotocol.io/)
- [Project README](../README.md)

---

## ✅ Quick Reference

```bash
# Start production
make up

# Start development
make up-dev

# View logs
make logs

# Open shell
make shell

# Run tests
make test

# Health check
make health

# Stop everything
make down
make down-dev

# Clean up
make clean
```

---

**For issues or questions, refer to the main README.md or create an issue in the repository.**

