#!/bin/bash
set -e

echo "=== Running unit tests for wmongo inside Docker ==="

docker run --rm \
  -v "$(pwd):/app" \
  -w /app \
  python:3.11-slim \
  bash -c "pip install --no-cache-dir . pytest pydantic pymongo motor && PYTHONPATH=. pytest tests/"

echo "=== Docker tests completed successfully ==="
