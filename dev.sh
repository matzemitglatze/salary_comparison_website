#!/bin/bash

# Development server script for salary comparison website
# Starts backend in Docker and frontend as npm dev server

set -e

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$PROJECT_DIR"

echo "🚀 Starting Salary Comparison Website in Development Mode..."

# Function to cleanup on exit
cleanup() {
    echo ""
    echo "🛑 Stopping development servers..."
    
    # Stop Docker containers
    docker compose down
    
    # Kill frontend process if it's running
    if [ ! -z "$FRONTEND_PID" ]; then
        kill $FRONTEND_PID 2>/dev/null || true
    fi
    
    echo "✅ Cleanup completed"
    exit 0
}

# Setup trap for cleanup
trap cleanup SIGINT SIGTERM

# Check if .env files exist
if [ ! -f .env ]; then
    echo "⚠️  Warning: .env file not found. Please create one based on .env.example"
fi

if [ ! -f ../mysql_server/.env.salary ]; then
    echo "⚠️  Warning: ../mysql_server/.env.salary file not found"
fi

# Start backend with Docker
echo "🐳 Starting backend in Docker..."
docker compose up -d backend

# Wait for backend to be ready
echo "⏳ Waiting for backend to be ready..."
sleep 5

# Check if backend is responding
if curl -s http://localhost:8002/api/health/ > /dev/null 2>&1; then
    echo "✅ Backend is ready on http://localhost:8002"
else
    echo "⚠️  Backend might still be starting up..."
fi

# Install frontend dependencies if node_modules doesn't exist
if [ ! -d "frontend/node_modules" ]; then
    echo "📦 Installing frontend dependencies..."
    cd frontend
    npm install
    cd ..
fi

# Start frontend dev server
echo "🌐 Starting frontend dev server..."
cd frontend

# Start frontend in background and capture PID
npm run dev &
FRONTEND_PID=$!

cd ..

echo ""
echo "🎉 Development servers are running:"
echo "   🖥️  Frontend: http://localhost:3002"
echo "   🔧 Backend:  http://localhost:8002"
echo "   📚 API Docs: http://localhost:8002/api/"
echo ""
echo "Press Ctrl+C to stop all servers"
echo ""

# Wait for frontend process
wait $FRONTEND_PID