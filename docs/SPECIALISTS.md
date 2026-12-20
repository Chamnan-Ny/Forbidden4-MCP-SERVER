# Central specialist proxy

The main `ctf-hunter` server now acts as a small **MCP client hub** for sixteen
specialist CTF servers. Their implementations are not copied or rewritten.

## Why a proxy instead of sixteen OpenCode registrations

Registering all sixteen directly would add roughly **1,324 tools** to the agent's
catalog. That is expensive in context and makes tool selection noisy. Instead:

```text
OpenCode
  └── ctf-hunter
        ├── 84 native tools
        └── specialist proxy: 7 tools
              ├── ctf-mcp             184 tools
              ├── steganography       128 tools
              ├── reverselab          131 tools
              ├── lotus                24 tools
              ├── pcap                 63 tools
              ├── volpilot             96 tools (image-gated)
              ├── openosint            20 tools
              ├── osint-mcp            15 tools
              ├── ptai                 52 tools
              ├── playwright           25 tools
              ├── nuclei                3 tools
              ├── praetor             509 tools
              ├── burp-ultra          150 tools (SSE)
              ├── wireshark            10 tools
              ├── file-scanner         13 tools
              └── aynops               13 tools
```

The central agent discovers specialist tools, then invokes them by name through
one stable set of proxy tools.

## Proxy tools

| Tool | Purpose |
|---|---|
| `list_specialists(category?, refresh?)` | List configured specialists, status, category, and tool counts. `refresh=true` initializes all servers. |
| `specialist_health(server?, refresh?)` | Start/check one server or all. Failures are returned per server. |
| `refresh_specialist_registry(server?)` | Reconnect and rebuild the tool cache. |
| `search_specialist_tools(query?, category?, server?, limit?, refresh?)` | Search the centralized registry by name, description, and CTF category. |
| `call_specialist_tool(tool, arguments?, server?, timeout_seconds?)` | Invoke a tool through its original MCP server and return its result. |
| `recommend_specialists(category?, query?, limit?)` | Rank servers by category and cached tools. |
| `orchestrate_specialists(...)` | Discover tools, infer required arguments from the challenge, then invoke up to `max_tools` sequentially under `max_total_seconds`. Dry run by default. |
| `specialist_cache_stats()` | Report fresh/expired specialist result-cache entries. |
| `clear_specialist_cache()` | Clear cached specialist results. |
| `stop_specialist(server)` | Stop one live specialist process to free RAM; it restarts on demand. |

The planner also adds `specialist_recommendations` to
`generate_solving_strategy` and `analyze_challenge`, based on the classification
and the retrieved playbooks' `tools` fields.

### Orchestration and caching

`orchestrate_specialists` is a bounded helper, not a replacement for explicit
tool calls. It builds context from the stored challenge (description,
classification signals, attachment names, target), ranks cached tools, fills
required arguments only when a value can be inferred safely, skips tools with
missing required arguments, and records each result. It never retries a failed
tool indefinitely; the total wall-clock budget stops the loop.

Identical `(server, tool, arguments)` calls return a cached result while
`specialist_cache_ttl_seconds` has not expired and the output is under 200 KB.
Cache entries are capped by `specialist_cache_max_entries`; the oldest entries
are evicted first. Cache hits include `cached=true` and `cache_age_seconds`.
Caching is process-local and never hides a specialist crash: errors are not
cached.

## Configured servers

| ID | Category | Install | Status |
|---|---|---|---|
| `ctf-mcp` | crypto/web/pwn/reverse/forensics/misc | Python venv + SDK 1.x compatibility launcher | connected |
| `steganography` | stego/forensics | Node build in isolated directory | connected |
| `reverselab` | reverse/pwn/forensics/web | Python venv from repo | connected |
| `lotus` | misc/evidence/case management | Python venv, SDK pinned <2 | connected |
| `pcap` | forensics | Python venv; official-SDK adapter for upstream's custom loop | connected |
| `volpilot` | Windows memory forensics | Python venv + Volatility3 | requires `VOL_IMAGE_PATH` |
| `openosint` | OSINT | Python venv | connected; passive tools |
| `osint-mcp` | OSINT | Python venv | connected |
| `ptai` | web/pwn/forensics/OSINT | Python 3.13 venv + AUP env | connected |
| `playwright` | web | Node + system Chromium | connected |
| `nuclei` | web | Node build + `/usr/bin/nuclei` + templates | connected |
| `praetor` | web/network/AD | Python 3.13 venv; web lane needs Burp | connected |
| `burp-ultra` | web | Kotlin JAR in Burp Pro/Community + SSE token | connected (Community, feature-limited) |
| `wireshark` | forensics | Python venv + tshark | connected (10 unique tools) |
| `file-scanner` | reverse/forensics | prebuilt Rust binary | connected (13 unique tools) |
| `aynops` | OSINT/web | Python venv | connected (13 unique tools) |

Start Burp with the extension using: `scripts/start_burp_mcp.sh`. The SSE token is generated by the extension and belongs in `.env` as `BURP_MCP_TOKEN`; set `BURP_MCP_URL=http://127.0.0.1:9876/`.

## Transports and adapters

- All except BurpMCP-Ultra use **stdio**; BurpMCP-Ultra uses token-secured **SSE** at the root path.
- CTF-MCP needed a small launcher because its upstream server calls
  `stdio_server` with the wrong API for the installed SDK. The launcher imports
  its existing tool registry; no tools were rewritten.
- PCAP Analysis MCP exposes a custom JSON-RPC loop without MCP input schemas.
  `adapter.py` keeps its 63 analysis methods and exposes them through the
  official SDK with schemas.
- VolPilot is intentionally not started without `VOL_IMAGE_PATH`; its memory
  image is fixed per process. Set it in `.env` and refresh.
- No API keys are placed in `config/specialists.json`. The manager inherits
  `.env`/process environment and maps `CTF_HUNTER_VOL_IMAGE` to VolPilot's
  `VOL_IMAGE_PATH`.

## Configuration

`config/specialists.json` contains only server commands, working directories,
categories, and non-secret environment mappings. Credentials belong in `.env`:

```env
CTF_HUNTER_VOL_IMAGE=/path/to/memory.img
# Optional OpenOSINT keys
# SHODAN_API_KEY=
# HIBP_API_KEY=
```

ReverseLab's file tools are restricted to its own workspace by default. The
central config now passes:

```env
REVERSELAB_EXTRA_ROOTS=/root/ctf-hunter-mcp/challenges
```

so a tool such as `hash_file` can read the challenge workspace without exposing
the whole home directory.

## Normal workflow

```text
list_specialists(refresh=true)
  -> 7 connected, volpilot missing_env

recommend_specialists(category="stego")
  -> steganography, ctf-mcp

search_specialist_tools(category="stego", query="lsb")
  -> steganography::img_lsb_extract
  -> ...

call_specialist_tool(
  server="steganography",
  tool="img_lsb_extract",
  arguments={"file_path": "/challenge/image.png"}
)
```

The main agent should use `search_specialist_tools` before calling; the registry
marks duplicate tool names and requires `server=...` for ambiguous calls.

## Failure handling

- Connection failures are isolated per server; other specialists still work.
- Every call returns `ok: false` plus a short error instead of crashing the
  main server.
- `refresh_specialist_registry` reports each failure independently.
- Registry metadata is cached in
  `~/.local/share/ctf-hunter-mcp/specialists_registry.json`.
- Missing environment variables produce `missing_env`; they do not stop the
  central server.

## Administrator profiles (v0.5)

Set `CTF_HUNTER_SPECIALIST_PROFILE_FILE` to a JSON file of profiles keyed by
specialist id. Profile entries are authoritative for `command`, `args`, `env`,
`env_from`, `cwd`, `enabled`, `startup_timeout`, and `call_timeout`, and are
re-applied on `reload_config()`. Profile env/env_from targets matching
`*_KEY`, `*_TOKEN`, `*_PASSWORD`, `*_PASSWD`, `*_SECRET`, or `CTF_HUNTER_*`
are refused; a malformed or unsafe profile disables that specialist and
surfaces `status="profile_error"` with the reason via `list_specialists` and
`specialist_health` instead of falling back to the config-file command.
`list_specialists` includes `profile` status (`profile_file`,
`profiles_applied`, `errors`).

## Limits

- OpenOSINT is passive by default; active tools require opt-in.
- VolPilot is Windows-memory-only and image-gated.
- LotusMCP is case/scope-gated; some execution tools fail closed without a
  signed scope.
- x64dbg/IDA remain separate from this eight-server proxy and are optional or
  license-blocked as documented elsewhere.
