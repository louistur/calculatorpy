#!/bin/bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
echo "=== Calculator quality gate ==="
python3 -m pytest .. -v
echo "QUALITY GATE PASSED"
echo "=== Building with Docker ==="
podman build .. -t calculator:1.0
echo "DOCKER IMAGE BUILT SUCCESSFULLY"
