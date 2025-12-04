#!/bin/bash

# Load Testing Setup Script
# Installs dependencies and prepares the environment

echo "========================================"
echo "Load Testing Tool - Setup"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed"
    exit 1
fi

echo "✓ Python $(python3 --version | cut -d' ' -f2) found"
echo ""

# Create virtual environment
echo "Creating virtual environment..."
python3 -m venv venv
source venv/bin/activate

echo "✓ Virtual environment created and activated"
echo ""

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

echo "✓ Dependencies installed successfully"
echo ""

# Make scripts executable
chmod +x load_test.py

echo "========================================"
echo "Setup Complete!"
echo "========================================"
echo ""
echo "To activate the virtual environment, run:"
echo "  source venv/bin/activate"
echo ""
echo "Then try a test with:"
echo "  python load_test.py http://localhost:8000 --users 5"
echo ""
echo "For help, run:"
echo "  python load_test.py --help"
echo ""
