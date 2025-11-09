#!/bin/bash

# AgriDetect - Launch Script
# This script starts both the backend API and frontend Streamlit app

echo "🌾 Starting AgriDetect System..."
echo ""

# Check if .env exists
if [ ! -f .env ]; then
    echo "⚠️  .env file not found. Creating from .env.example..."
    cp .env.example .env
    echo "📝 Please update .env with your OpenWeather API key"
fi

# Create necessary directories
mkdir -p uploads
mkdir -p models

# Start backend in background
echo "🚀 Starting Backend API (FastAPI) on http://localhost:8000..."
(cd backend && python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000) &
BACKEND_PID=$!

# Wait for backend to start
sleep 3

# Start frontend
echo "🚀 Starting Frontend (Streamlit) on http://localhost:8501..."
streamlit run frontend/app.py --server.port 8501 --server.address 0.0.0.0

# Cleanup on exit
trap "kill $BACKEND_PID 2>/dev/null" EXIT

