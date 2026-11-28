#!/usr/bin/env bash
set -euo pipefail

# This script is intentionally credential-free. Put the actual query in a
# project-owned file and run it through the configured WRDS MCP or psql route.
request_file="${1:?usage: run_pilot.sh path/to/request.md}"
test -f "$request_file"

echo "Pilot request: $request_file"
echo "Next: execute a bounded query through WRDS MCP or psql."
echo "Required evidence: SQL/program, output path, row count, date range, nulls, and join checks."
