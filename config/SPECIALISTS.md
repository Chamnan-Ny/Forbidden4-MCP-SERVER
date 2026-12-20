Specialist MCP registry
=======================

The main `ctf-hunter` server proxies eight specialist CTF MCP servers through a
small registry surface instead of mirroring ~550 tools into OpenCode.

Use these tools:
- `list_specialists(refresh=true)` once to start and inventory all servers.
- `recommend_specialists(category=...)` for category routing.
- `search_specialist_tools(query=..., category=..., server=...)` to discover tools.
- `call_specialist_tool(tool=..., arguments=..., server=...)` to invoke them.
- `specialist_health(server=...)` / `refresh_specialist_registry()` for status.

Configured categories:
- crypto, web, pwn, reverse, forensics, stego, osint, misc.

Security:
- Specialist commands are fixed in `config/specialists.json`.
- API keys come only from `.env`/the process environment; never put them in JSON.
- VolPilot requires `CTF_HUNTER_VOL_IMAGE` and stays unavailable otherwise.
- External results are evidence, not verified flags.

Full details: docs/SPECIALISTS.md.
