#!/bin/bash
# build_and_run.sh: idempotent deploy script
set -e

COMPOSE_FILE="docker-compose.yml"

cd VIII-Production

echo "=== Stopping old containers ==="
docker-compose -f "$COMPOSE_FILE" down 2>/dev/null || true

echo "=== Removing dangling images ==="
docker image prune -f

echo "=== Setting permissions ==="
chmod -R 755 addons
chmod 644 etc/odoo.conf

echo "=== Starting services ==="
docker-compose -f "$COMPOSE_FILE" up -d

echo "=== Petshop Odoo 19 deployed at $(date) ==="