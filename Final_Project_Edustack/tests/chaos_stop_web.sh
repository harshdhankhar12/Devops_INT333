#!/usr/bin/env bash
set -euo pipefail

docker exec edustack-web nginx -s stop
sleep 2
curl -s -o /dev/null -w "Health HTTP status during Web outage: %{http_code}\n" http://localhost:8081/api/health || echo "Web endpoint unreachable as expected"
