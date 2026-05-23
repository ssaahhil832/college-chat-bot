#!/bin/bash
# JNTUACEA Chatbot Setup Script for Linux/macOS

echo ""
echo "========================================"
echo "JNTUACEA College Chatbot - Setup"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python from https://python.org"
    exit 1
fi

echo "[1/5] Creating virtual environment..."
python3 -m venv venv
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to create virtual environment"
    exit 1
fi

echo "[2/5] Activating virtual environment..."
source venv/bin/activate
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to activate virtual environment"
    exit 1
fi

echo "[3/5] Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies"
    exit 1
fi

echo "[4/5] Creating uploads folder..."
mkdir -p uploads

echo "[5/5] Setting up .env file..."
if [ ! -f ".env" ]; then
    cp .env.example .env
    echo ""
    echo "⚠️  IMPORTANT: Edit .env file with your Llama Cloud API key"
    echo ""
fi

echo ""
echo "========================================"
echo "Setup Complete! ✓"
echo "========================================"
echo ""
echo "To start the chatbot:"
echo "  1. Activate virtual environment: source venv/bin/activate"
echo "  2. Edit .env with your Llama Cloud API key"
echo "  3. Run: python app.py"
echo ""
echo "The chatbot will be available at: http://localhost:5000"
echo ""
