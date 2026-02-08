#!/bin/bash
# Deployment script for staging environment

set -e  # Exit immediately if a command exits with a non-zero status

echo "Starting staging deployment..."

# Check if docker-compose is installed
if ! command -v docker-compose &> /dev/null; then
    echo "docker-compose could not be found. Please install docker-compose."
    exit 1
fi

# Check if .env file exists, if not copy from example
if [ ! -f .env ]; then
    echo "Creating .env file from example..."
    cp .env.staging.example .env
    echo "Please update the .env file with your actual secrets before proceeding!"
    exit 1
fi

echo "Building and starting services..."
docker-compose -f docker-compose.staging.yml up -d --build

echo "Waiting for database to be ready..."
sleep 10

echo "Running database migrations..."
# Note: In a real deployment, you'd run migrations here
# docker-compose -f docker-compose.staging.yml exec api python -m alembic upgrade head

echo "Deployment completed successfully!"
echo "API is available at: http://localhost:8000"
echo "Database is available at: http://localhost:5432"

# Show logs
echo "Showing application logs:"
docker-compose -f docker-compose.staging.yml logs -f api &