#!/bin/bash
# MineFlow Portal Start Script (Port 8000 - No sudo required)

echo "======================================"
echo "  MineFlow - GPU Mining Portal"
echo "======================================"
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install/update requirements
echo "Installing dependencies..."
pip install -r requirements.txt --quiet

# Run migrations if needed
echo "Running database migrations..."
python manage.py migrate --noinput

# Check if .env exists
if [ ! -f ".env" ]; then
    echo ""
    echo "⚠️  WARNING: .env file not found!"
    echo "Creating .env from example..."
    cp env.example .env
    echo ""
    echo "Please edit .env and add your YEC dev wallet address:"
    echo "  nano .env"
    echo ""
    read -p "Press Enter to continue or Ctrl+C to exit..."
fi

# Start server
echo ""
echo "Starting MineFlow portal on port 4444..."
echo "Visit: http://127.0.0.1:4444"
echo ""
python manage.py runserver 4444

