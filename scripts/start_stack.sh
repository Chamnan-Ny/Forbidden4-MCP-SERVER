#!/usr/bin/env bash
set -euo pipefail

if ! docker start ctf-neo4j >/dev/null 2>&1; then
  echo "Neo4j container ctf-neo4j is missing. Recreate it with APOC before using the graph."
fi
docker start ctf-ctfd >/dev/null 2>&1 || true
systemctl start hexstrike.service
sleep 4
curl -fsS http://127.0.0.1:8888/health >/dev/null && echo "HexStrike API: healthy"

if [ "${ENABLE_X64DBG:-0}" = "1" ] && [ -n "${DISPLAY:-}" ] && [ -x /root/ctf-hunter-integrations/x64dbg/start-stack.sh ]; then
  /root/ctf-hunter-integrations/x64dbg/start-stack.sh || echo "optional x64dbg stack failed; check Wine/DISPLAY"
fi

if [ -x /root/ctf-hunter-integrations/ghidra/start-ghidra.sh ]; then
  /root/ctf-hunter-integrations/ghidra/start-ghidra.sh || echo "GhidraMCP failed to start; see /root/ctf-hunter-integrations/ghidra/ghidra.log"
fi

echo
echo "OpenCode MCP status:"
opencode mcp list
