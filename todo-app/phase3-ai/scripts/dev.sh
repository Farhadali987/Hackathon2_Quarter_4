#!/bin/bash
# Development startup script for Phase III Todo AI Chatbot

set -e

echo "🚀 Starting Phase III Todo AI Chatbot Development Environment"
echo ""

# Check prerequisites
echo "📋 Checking prerequisites..."
command -v python3 >/dev/null 2>&1 || { echo "❌ Python 3 is required but not installed."; exit 1; }
command -v node >/dev/null 2>&1 || { echo "❌ Node.js is required but not installed."; exit 1; }
echo "✅ Prerequisites check passed"
echo ""

# Start backend
echo "🔧 Starting backend server..."
cd backend
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi
source venv/bin/activate
pip install -q -r requirements.txt
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000 &
BACKEND_PID=$!
cd ..
echo "✅ Backend started (PID: $BACKEND_PID)"
echo ""

# Start MCP server
echo "🔧 Starting MCP server..."
cd mcp
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi
source venv/bin/activate
pip install -q -r requirements.txt
python mcp_server.py &
MCP_PID=$!
cd ..
echo "✅ MCP server started (PID: $MCP_PID)"
echo ""

# Start frontend
echo "🔧 Starting frontend server..."
cd frontend
if [ ! -d "node_modules" ]; then
    echo "Installing dependencies..."
    npm install
fi
npm run dev &
FRONTEND_PID=$!
cd ..
echo "✅ Frontend started (PID: $FRONTEND_PID)"
echo ""

echo "🎉 All services started successfully!"
echo ""
echo "📍 Service URLs:"
echo "   - Backend:  http://localhost:8000"
echo "   - MCP:      http://localhost:8001"
echo "   - Frontend: http://localhost:3000"
echo ""
echo "Press Ctrl+C to stop all services"

# Trap Ctrl+C and cleanup
trap "echo ''; echo '🛑 Stopping all services...'; kill $BACKEND_PID $MCP_PID $FRONTEND_PID 2>/dev/null; echo '✅ All services stopped'; exit 0" INT

# Wait for all processes
wait
