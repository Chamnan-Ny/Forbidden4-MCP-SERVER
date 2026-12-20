# Specialist MCP integrations

This document records what is installed, what was tested, and what is
deliberately not registered. Do not claim an untested integration works.

## Current OpenCode status

```text
✓ adstrike    connected
✓ ctf-hunter  connected
✓ ghidra-mcp  connected
✓ hexstrike   connected
✓ neo4j       connected
```

x64dbg is installed as an **optional** integration and is not registered in
the default OpenCode config (Windows PE only).

OpenCode configuration: `/root/.config/opencode/opencode.json`.

## Ghidra MCP — installed and live

- Upstream: <https://github.com/bethington/ghidra-mcp>
- Built from `main` at commit `8dbbb1f` with Gradle 9.9.1.
- Built extension: `GhidraMCP-7.1.0.zip`, stamped for **Ghidra 12.2**, Java 25.
- Installed to `~/.config/ghidra/ghidra_12.2_PUBLIC/Extensions/GhidraMCP/`.
- Bridge wheel `ghidra_mcp_bridge-7.1.0` installed in
  `/root/ctf-hunter-integrations/ghidra/venv`.
- Ghidra GUI is running on `DISPLAY=:0.0` with project
  `/root/ctf-hunter-integrations/ghidra/projects/Demo.gpr`.
- A `/bin/ls` program was imported through the MCP `import_file` tool:
  - `get_metadata` → 536 functions, 1950 symbols, x86-64.
  - `find_functions` → 15 internal/thunk functions.
  - `get_functions(function="_DT_INIT", fields="decompiled_code")` → real
    decompiled C.
- Health: `curl http://127.0.0.1:8089/check_connection` returns
  `{"status":"ok","server_kind":"gui","version":"7.1.0"}`.
- Ghidra runs in its own `ctf-ghidra.service` systemd cgroup, so restarting
  OpenCode does not kill it.
- The service is **enabled at graphical boot** and waits for `DISPLAY=:0.0`
  (up to 120s). A desktop autostart entry is a second fallback.
- `Restart=always` recreates Ghidra if the GUI window closes or the process
  exits.
- `ctf-ghidra-health.timer` checks port 8089 every 60s and restarts Ghidra if
  the plugin/port dies. Verified by killing the Ghidra process: systemd
  restarted it, the bridge reconnected, and `get_metadata`/decompilation
  succeeded again.
- Project/state persist at
  `/root/ctf-hunter-integrations/ghidra/projects/Demo.gpr`.
- Start/check manually:
  `systemctl start ctf-ghidra`, `systemctl status ctf-ghidra`,
  `/root/ctf-hunter-integrations/ghidra/start-ghidra.sh`.

Optional OpenCode entry (not active by default):

```json
"ghidra-mcp": {
  "type": "local",
  "command": ["/root/ctf-hunter-integrations/ghidra/venv/bin/bridge-mcp-ghidra"],
  "environment": {"GHIDRA_MCP_URL": "http://127.0.0.1:8089"}
}
```

To start Ghidra again (detached from the OpenCode session):

```bash
/root/ctf-hunter-integrations/ghidra/start-ghidra.sh
```

Then verify:

```bash
curl http://127.0.0.1:8089/check_connection
```

The 7.1.0 bridge defaults to lazy tool groups; use `search_tools` /
`load_tool_group` or the `get_functions` route shown above.

## AdStrike — installed, connected, no AD lab

- Upstream: <https://github.com/capture0x/AdStrike> v5.0.
- Installed at `/root/ctf-hunter-integrations/AdStrike` in a Python 3.13 venv.
- `mcp` was pinned to `<2` because AdStrike uses the 1.x `Server.list_tools`
  API. Its 53 tools enumerate successfully over MCP:
  `set_engagement` + 52 attack modules.
- A live `set_engagement` call succeeded with a dummy lab target; its session
  file was cleared afterward. No real Active Directory target was contacted.
  AD operations require an authorized DC, domain, and credentials.

OpenCode entry runs `AdStrike/venv/bin/python AdStrike/mcp_server.py`.

## HexStrike AI — installed, connected, API healthy

- Upstream: <https://github.com/0x4m4/hexstrike-ai> v6.0.
- Installed at `/root/ctf-hunter-integrations/HexStrike` in a Python 3.13 venv.
- `python3.13-dev` was required for the `msgpack` build.
- Flask API is a systemd service:

```bash
systemctl status hexstrike
curl http://127.0.0.1:8888/health
```

- MCP bridge exposes **150 tools**.
- Live `server_health` call returned `status=healthy`,
  `all_essential_tools_available=true`, version 6.0.0.
- HexStrike itself reports 60/127 external security tools available; missing
  tools fail rather than being faked.

OpenCode entry runs `HexStrike/run-mcp.sh` (wraps `hexstrike_mcp.py`).

## Neo4j MCP — installed and live

- Neo4j Server 5.26.33 in Docker container `ctf-neo4j`:
  - `127.0.0.1:7474` HTTP, `127.0.0.1:7687` Bolt.
  - APOC installed via `NEO4J_PLUGINS=["apoc"]`; `RETURN apoc.version()`
    returns `5.26.33`.
  - Credentials are in `/root/ctf-hunter-mcp/.env` (mode 0600), not in source.
- Official Neo4j MCP: `neo4j-mcp-server` package in
  `/root/ctf-hunter-integrations/neo4j/venv`.
- MCP tools: `get-schema`, `read-cypher`, `write-cypher`.
- Live `read-cypher` through OpenCode returned the challenge name written by the
  hunter's graph sync.
- `ctf-hunter` also uses the official `neo4j` Python driver directly for
  optional graph sync and `search_ctf_knowledge`.

Start/check:

```bash
docker start ctf-neo4j
docker exec ctf-neo4j cypher-shell -u neo4j -p ctf-hunter-local \
  'RETURN apoc.version();'
```

## x64dbg Automate MCP — installed and live under Wine

- Upstream: <https://github.com/dariushoule/x64dbg-automate> /
  <https://dariushoule.github.io/x64dbg-automate-pyclient/mcp-server/>.
- Wine 10 is installed. x64dbg snapshot `2026.05.27` is unpacked at
  `/root/ctf-hunter-integrations/x64dbg/app`; the x64dbg-automate plugin
  `v0.8.1-ghost_fungus` is installed in `release/x64/plugins`.
- x64dbg is running under Wine on `DISPLAY=:0.0` with `notepad.exe` loaded.
- The plugin's ZMQ ports are dynamically allocated. A socat relay exposes stable
  `127.0.0.1:50000` (REQ) and `50001` (PUB).
- The MCP wrapper `run-mcp.py` auto-connects to the relay, so the model does not
  need to call `connect_remote` first.
- Live MCP calls through OpenCode returned:
  - `get_debugger_status`: paused, PID 364, 64-bit, elevated.
  - `get_all_registers`: full RAX..RIP/EFLAGS register set.
  - `get_register(rip)`: `0x6FFFFE175890`.
- 48 MCP tools are available when enabled.
- Start/rebuild the stack after a reboot:

```bash
/root/ctf-hunter-integrations/x64dbg/start-stack.sh
```

Optional OpenCode entry (not active by default):

```json
"x64dbg": {
  "type": "local",
  "command": [
    "/root/ctf-hunter-integrations/x64dbg/venv/bin/python",
    "/root/ctf-hunter-integrations/x64dbg/run-mcp.py"
  ],
  "environment": {
    "X64DBG_PATH": "/root/ctf-hunter-integrations/x64dbg/app/release/x64/x64dbg.exe"
  }
}
```

Limitation: Wine x64dbg debugs Windows PE targets inside the Wine prefix. It
cannot debug native Linux ELF; use GDB/pwntools/HexStrike for those.

## Local CTFd verifier — installed and live

A CTFd 3.x instance is running in Docker for real verification testing:

```bash
docker ps --filter name=ctf-ctfd
# 127.0.0.1:8001, restart unless-stopped
```

- Admin: `admin@ctf.local` (local lab only; password is not stored in the repo).
- Hypothesis challenge: `CTFd live verification` (platform ID `1`).
- Static flag: `CTF{ctfd_live_verified}`.
- API token and URL are in `/root/ctf-hunter-mcp/.env` (mode 0600) and are
  deliberately not committed.
- Live `submit_flag_ctfd(confirm=true)` returned:
  `status=verified, platform_status=correct`.
- Replace `CTF_HUNTER_CTFD_URL` and `CTF_HUNTER_CTFD_TOKEN` with your event's
  CTFd. `CTF_HUNTER_CTFD_AUTO_SUBMIT=false` keeps automatic solving from
  spending real attempts; a confirmed call is required.

## IDA Pro MCP — license-blocked on this host

- Upstream: <https://github.com/mrexodia/ida-pro-mcp>
- Official successor: <https://github.com/HexRaysSA/ida-mcp>.
- IDA Pro is commercial and is not installed. Per Hex-Rays' own edition table,
  **IDA Free does not include IDAPython, idalib, or IDA MCP**; the official
  server requires IDA 9.4+ (Pro/Home/Classroom/OEM) with idalib.
- Installing an IDA server here would only create a disconnected or fake
  capability, so it is **not registered**.
- When a licensed IDA 9.4+ is available, install `ida-hcli`/the official
  server, activate idalib, and add it under `mcp.servers`. The hunter already
  emits IDA as an alternative reverse-engineering route.

## Adding a specialist MCP

The main server now has a central specialist proxy for the sixteen modern CTF
servers documented in [SPECIALISTS.md](SPECIALISTS.md). Add those through
`config/specialists.json` and use the seven proxy tools, so ~1,324 tools do not
flood the OpenCode catalog.

For the separate infrastructure specialists (Ghidra, x64dbg, AdStrike,
HexStrike, Neo4j), use OpenCode-native configuration when appropriate.

```bash
opencode mcp add <name> --global -- /absolute/path/to/server
opencode mcp list
```

For local servers with many tools, prefer a wrapper script that loads secrets
from a 0600 env file rather than putting credentials in JSON.
