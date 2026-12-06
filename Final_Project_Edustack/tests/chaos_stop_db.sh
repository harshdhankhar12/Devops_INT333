#!/usr/bin/env bash
set -euo pipefail

docker exec edustack-db service postgresql stop
sleep 2
curl -s -o /dev/null -w "Health HTTP status during DB outage: %{http_code}\n" http://localhost:8081/api/health
