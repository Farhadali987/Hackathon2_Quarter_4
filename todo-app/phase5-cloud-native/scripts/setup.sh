#!/bin/bash

# Phase V Local Development Setup Script

set -e

echo "=========================================="
echo "Phase V Todo App - Local Setup"
echo "=========================================="

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

print_success() {
    echo -e "${GREEN}✓ $1${NC}"
}

print_info() {
    echo -e "${YELLOW}ℹ $1${NC}"
}

# Check prerequisites
print_info "Checking prerequisites..."

if ! command -v python3 &> /dev/null; then
    echo "Python 3 is not installed. Please install Python 3.11+"
    exit 1
fi
print_success "Python 3 is installed"

if ! command -v docker &> /dev/null; then
    echo "Docker is not installed. Please install Docker"
    exit 1
fi
print_success "Docker is installed"

if ! command -v docker-compose &> /dev/null; then
    echo "Docker Compose is not installed. Please install Docker Compose"
    exit 1
fi
print_success "Docker Compose is installed"

# Create virtual environment
print_info "Creating Python virtual environment..."
cd backend
python3 -m venv venv
print_success "Virtual environment created"

# Activate virtual environment
print_info "Activating virtual environment..."
source venv/bin/activate || . venv/Scripts/activate
print_success "Virtual environment activated"

# Install dependencies
print_info "Installing Python dependencies..."
pip install --upgrade pip
pip install -r requirements.txt
print_success "Dependencies installed"

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    print_info "Creating .env file from template..."
    cp .env.example .env
    print_success ".env file created"
    print_info "Please edit .env file with your configuration"
else
    print_info ".env file already exists"
fi

# Go back to root directory
cd ..

# Start infrastructure services
print_info "Starting infrastructure services (PostgreSQL, Redis, Kafka)..."
docker-compose up -d postgres redis kafka
print_success "Infrastructure services started"

# Wait for services to be ready
print_info "Waiting for services to be ready..."
sleep 10

# Check if Dapr is installed
if command -v dapr &> /dev/null; then
    print_success "Dapr CLI is installed"

    # Initialize Dapr
    print_info "Initializing Dapr..."
    dapr init
    print_success "Dapr initialized"
else
    print_info "Dapr CLI is not installed. Install from: https://docs.dapr.io/getting-started/install-dapr-cli/"
fi

echo ""
echo "=========================================="
echo "Setup Complete!"
echo "=========================================="
echo ""
print_info "To start the backend API:"
echo "  cd backend"
echo "  source venv/bin/activate  # or . venv/Scripts/activate on Windows"
echo ""
print_info "With Dapr:"
echo "  dapr run --app-id todo-backend --app-port 8000 --dapr-http-port 3500 -- uvicorn src.main:app --reload"
echo ""
print_info "Without Dapr (for development):"
echo "  uvicorn src.main:app --reload"
echo ""
print_info "Access the API at: http://localhost:8000"
print_info "API Documentation: http://localhost:8000/docs"
echo ""
print_success "Happy coding!"
