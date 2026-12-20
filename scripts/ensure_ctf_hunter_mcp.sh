#!/usr/bin/env bash
# Ensure the ctf-hunter MCP server is connected; restart it if the stdio
# session went stale after an AGENTS/config reload.
set -euo pipefail

ROOT="/root/ctf-hunter-mcp"
LOG_DIR="/root/.local/share/ctf-hunter-mcp"
LOG="$LOG_DIR/watchdog.log"
mkdir -p "$LOG_DIR"

stamp() { date -u +"%Y-%m-%dT%H:%M:%SZ"; }

OPENCODE_BIN="${OPENCODE_BIN:-$(command -v opencode || true)}"
if [[ -z "$OPENCODE_BIN" && -x /root/.opencode/bin/opencode ]]; then
  OPENCODE_BIN=/root/.opencode/bin/opencode
fi
if [[ -z "$OPENCODE_BIN" ]]; then
  echo "$(stamp) opencode binary not found" >>"$LOG"
  exit 2
fi

cd "$ROOT"
STATUS="$(HOME=/root "$OPENCODE_BIN" mcp list 2>/dev/null || true)"
if grep -q '✓ ctf-hunter' <<<"$STATUS" && grep -q '✓ neo4j' <<<"$STATUS"; then
  exit 0
fi

echo "$(stamp) ctf-hunter/neo4j disconnected; restarting" >>"$LOG"
if HOME=/root bash "$ROOT/scripts/restart_ctf_hunter_mcp.sh" >>"$LOG" 2>&1; then
  echo "$(stamp) ctf-hunter reconnected" >>"$LOG"
  exit 0
fi
echo "$(stamp) restart failed" >>"$LOG"
exit 1
