#!/bin/bash
set -e

echo "=== Running coverage analysis for wmongo ==="
PYTHONPATH=. pytest --cov=wmongo --cov-report=term-missing tests/
