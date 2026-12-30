#!/bin/bash
echo "Starting PQC Secure Distribution System..."
docker-compose -f config/docker-compose.yml up --build -d
echo "All services started."
