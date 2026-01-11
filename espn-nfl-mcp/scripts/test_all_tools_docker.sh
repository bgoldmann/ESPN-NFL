#!/bin/bash
# Test all 31 tools in Docker container with real ESPN API data

set -e

echo "=========================================="
echo "ESPN NFL MCP Server - Docker Test Script"
echo "=========================================="
echo ""

# Check if Docker is running
if ! docker info > /dev/null 2>&1; then
    echo "❌ Docker is not running!"
    echo "Please start Docker Desktop and try again."
    exit 1
fi

echo "✅ Docker is running"
echo ""

# Build image if needed
echo "📦 Building Docker image..."
docker-compose build

echo ""
echo "🚀 Starting container..."
docker-compose up -d

echo ""
echo "⏳ Waiting for container to be ready..."
sleep 5

echo ""
echo "🧪 Testing all 31 tools with REAL ESPN API data..."
echo "This will take several minutes due to rate limiting..."
echo ""

# Run the comprehensive test
docker-compose exec -T espn-nfl-mcp python3 scripts/test_tools_real_data.py

echo ""
echo "📊 Test complete! Check results above."
echo ""
echo "To view logs: docker-compose logs -f"
echo "To stop: docker-compose down"

