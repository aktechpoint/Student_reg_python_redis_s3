#!/bin/bash

# Setup script for Abhisekit Student Registration System

echo "======================================"
echo "Abhisekit Student Registration System"
echo "Setup Script"
echo "======================================"

# Create virtual environment
echo "Creating virtual environment..."
python -m venv venv
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Copy environment file
echo "Setting up environment configuration..."
if [ ! -f .env ]; then
    cp .env.example .env
    echo "✓ Created .env file. Please configure it before running."
fi

# Create directories
echo "Creating directories..."
mkdir -p logs
mkdir -p media
mkdir -p staticfiles
mkdir -p /home/ubuntu/alldocs 2>/dev/null || echo "Note: /home/ubuntu/alldocs directory requires manual creation with sudo"

# Run migrations
echo "Running database migrations..."
python manage.py migrate

# Collect static files
echo "Collecting static files..."
python manage.py collectstatic --noinput

echo ""
echo "======================================"
echo "Setup Complete!"
echo "======================================"
echo ""
echo "Next steps:"
echo "1. Configure .env file with your settings"
echo "2. Create superuser: python manage.py createsuperuser"
echo "3. Run server: python manage.py runserver"
echo "4. Visit: http://localhost:8000"
echo ""
