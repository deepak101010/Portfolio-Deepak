#!/bin/bash

# Portfolio Backend Startup Script
# This script sets up and starts the FastAPI backend server

echo "🚀 Starting Deepak Keshri Portfolio Backend..."
echo "=========================================="

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8+ and try again."
    exit 1
fi

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 is not installed. Please install pip and try again."
    exit 1
fi

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "⬆️ Upgrading pip..."
pip install --upgrade pip

# Install requirements
echo "📚 Installing dependencies..."
pip install -r requirements.txt

# Create .env file if it doesn't exist
if [ ! -f "../.env" ]; then
    echo "⚙️ Creating .env file..."
    cp ../.env.example ../.env
    echo "✅ .env file created. Please review and update as needed."
fi

# Start the server
echo "🌟 Starting FastAPI server..."
echo "📍 Server will be available at: http://127.0.0.1:8000"
echo "📖 API Documentation: http://127.0.0.1:8000/docs"
echo ""
echo "Press Ctrl+C to stop the server"
echo "=========================================="

cd app
python main.py