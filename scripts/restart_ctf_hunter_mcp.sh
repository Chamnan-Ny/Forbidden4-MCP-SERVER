#!/usr/bin/env bash
# Force OpenCode to respawn the ctf-hunter MCP server and wait for "connected".
#
# Use when `opencode mcp list` shows:
#   ctf-hunter  failed: Connection closed: MCP server process exited ...
# or right after AGENTS.md / opencode.json changes.
set -euo pipefail

CONFIG="${OPENCODE_CONFIG:-$HOME/.config/opencode/opencode.json}"
if [[ ! -f "$CONFIG" ]]; then
  echo "config not found: $CONFIG" >&2
  exit 2
fi

python3 - "$CONFIG" <<'PY'
import json
import sys
from pathlib import Path

path = Path(sys.argv[1])
data = json.loads(path.read_text())
server = data.get("mcp", {}).get("servers", {}).get("ctf-hunter")
if not server:
    raise SystemExit("ctf-hunter is not configured in " + str(path))
env = server.setdefault("environment", {})
try:
    current = int(env.get("CTF_HUNTER_MCP_REV", "0"))
except ValueError:
    current = 0
env["CTF_HUNTER_MCP_REV"] = str(current + 1)
path.write_text(json.dumps(data, indent=2) + "\n")
print(f"ctf-hunter MCP revision -> {env['CTF_HUNTER_MCP_REV']}")
PY

for attempt in $(seq 1 30); do
  line="$(opencode mcp list 2>/dev/null | grep -E 'ctf-hunter' || true)"
  if grep -q '✓' <<<"$line"; then
    echo "$line"
    exit 0
  fi
  sleep 1
done

echo "ctf-hunter did not reconnect within 30s; last status:" >&2
opencode mcp list 2>&1 | grep -A12 -E 'ctf-hunter' >&2 || true
exit 1
