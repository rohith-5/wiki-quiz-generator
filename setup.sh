#!/bin/bash

echo "========================================"
echo "Wiki Quiz Generator - Setup Script"
echo "========================================"
echo ""

echo "[1/6] Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python is not installed"
    echo "Please install Python 3.9+ from https://www.python.org/"
    exit 1
fi
echo "Python found!"
echo ""

echo "[2/6] Checking Node.js installation..."
if ! command -v node &> /dev/null; then
    echo "ERROR: Node.js is not installed"
    echo "Please install Node.js 18+ from https://nodejs.org/"
    exit 1
fi
echo "Node.js found!"
echo ""

echo "[3/6] Setting up Backend..."
cd backend

if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

echo "Activating virtual environment..."
source venv/bin/activate

echo "Installing Python dependencies..."
pip install -r requirements.txt

if [ ! -f ".env" ]; then
    echo "Creating .env file..."
    cp .env.example .env
    echo ""
    echo "IMPORTANT: Please edit backend/.env and add your:"
    echo "  - PostgreSQL DATABASE_URL"
    echo "  - GEMINI_API_KEY"
    echo ""
fi

cd ..
echo ""

echo "[4/6] Setting up Frontend..."
cd frontend

if [ ! -d "node_modules" ]; then
    echo "Installing Node.js dependencies..."
    npm install
fi

if [ ! -f ".env" ]; then
    echo "Creating .env file..."
    cp .env.example .env
fi

cd ..
echo ""

echo "[5/6] Database Setup Instructions..."
echo ""
echo "Please run these commands in PostgreSQL:"
echo "  psql -U postgres"
echo "  CREATE DATABASE wiki_quiz_db;"
echo "  \q"
echo ""

echo "[6/6] Setup Complete!"
echo ""
echo "========================================"
echo "Next Steps:"
echo "========================================"
echo ""
echo "1. Configure backend/.env with your credentials:"
echo "   - DATABASE_URL (PostgreSQL connection string)"
echo "   - GEMINI_API_KEY (Get from https://makersuite.google.com/app/apikey)"
echo ""
echo "2. Create the PostgreSQL database:"
echo "   psql -U postgres"
echo "   CREATE DATABASE wiki_quiz_db;"
echo ""
echo "3. Start the Backend (Terminal 1):"
echo "   cd backend"
echo "   source venv/bin/activate"
echo "   python -m uvicorn app.main:app --reload"
echo ""
echo "4. Start the Frontend (Terminal 2):"
echo "   cd frontend"
echo "   npm run dev"
echo ""
echo "5. Open browser: http://localhost:3000"
echo ""
echo "========================================"
