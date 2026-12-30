#!/bin/bash
echo "Stopping all services..."
docker-compose -f config/docker-compose.yml down
echo "Done."
