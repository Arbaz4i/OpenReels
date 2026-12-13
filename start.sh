#!/usr/bin/env sh
set -eu
cd "$(dirname "$0")"
if ! command -v docker >/dev/null 2>&1; then
  echo "Docker was not found. Install Docker Engine/Desktop and the Compose plugin." >&2
  exit 1
fi
if ! docker compose version >/dev/null 2>&1; then
  echo "Docker Compose v2 was not found. Install the Compose plugin." >&2
  exit 1
fi
echo "Starting OpenShorts Studio. Press Ctrl+C to stop the services."
docker compose up --build
