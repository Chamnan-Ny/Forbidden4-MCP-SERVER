# IDA Pro MCP setup (licensed IDA required)

IDA has no honest way to be enabled on this host without a license. The
following is the exact handoff for when a licensed IDA installation is
available.

## Inspection of `/mnt/hgfs/CTF/ida-pro-mcp-main`

The shared directory is the **community `ida-pro-mcp` source tree**, not an
IDA installation:

- `LICENSE` is the MIT license for the MCP code (Copyright Duncan Ogilvie).
- There is no `ida64`/`idat64`, no `libidalib.so`, no `ida.key`/`.hexlic`,
  and no IDA installer in the directory or elsewhere on the mounted share.
- The source was copied to `/root/ctf-hunter-integrations/ida-pro-mcp` and
  installed in a venv. Its protocol starts, but `tools/list` spawns the worker
  and fails with `idalib worker exited early` because `libidalib.so` and a
  licensed IDA runtime are absent.

Exact failure:

```text
ImportError: Cannot load IDA library file libidalib.so.
Please make sure you are using IDA version 9.0 or newer and
the IDADIR environment variable is set ...
```

## Why it is not registered now

Hex-Rays' edition table is explicit:

| Feature | IDA Free | IDA Home / Classroom / Pro |
| --- | --- | --- |
| IDAPython | ✗ | ✓ |
| idalib | ✗ | ✓ |
| IDA MCP | ✗ | ✓ |

The community `ida-pro-mcp` server and the official Hex-Rays `ida-mcp` server
both require `idalib` (or a running GUI with IDAPython). IDA Free does not
include either. Registering a non-starting server would be a false capability
claim, so it is deliberately absent from OpenCode.

## Recommended: official Hex-Rays IDA MCP (IDA 9.4+)

Requirements:

- Licensed IDA Pro / Home / Classroom / OEM 9.4 or newer
- `idalib` activated for the Python environment
- Python 3.11+
- `uv` on PATH
- Git

Install:

```bash
# official server
git clone https://github.com/HexRaysSA/ida-mcp.git
cd ida-mcp
uv sync
uv run ida-hcli mcp install
```

Or use the upstream one-command installer documented by Hex-Rays:

```bash
uvx ida-hcli mcp install
```

Verify the license and idalib:

```bash
uv run python -c "import idapro; print(idapro.__file__)"
```

Then register the official server in OpenCode (use the absolute UUID/command
printed by the installer; the shape is):

```json
"ida-pro-mcp": {
  "type": "local",
  "command": ["/absolute/path/to/ida-mcp/.venv/bin/python", "-m", "ida_pro_mcp"]
}
```

Or, for the community server:

```bash
pip install git+https://github.com/mrexodia/ida-pro-mcp.git
ida-pro-mcp --config
```

Add its printed command under `mcp.servers` in
`~/.config/opencode/opencode.json`, then:

```bash
opencode mcp list
```

## What the hunter will do once IDA is present

`generate_solving_strategy` already emits an IDA route for reverse challenges.
Feed IDA decompilation/function output into:

```text
analyze_tool_results(challenge_id, text=..., source="ida-mcp")
```

The hunter will extract flags, record evidence, and link the function to the
knowledge graph.

## If you have a Windows IDA install

Register the server on the Windows host as an MCP remote/HTTP endpoint, or run
the same local stdio server inside that Windows environment. Point OpenCode at
it with `opencode mcp add`. Do not expose IDA RPC/HTTP without authentication
and network isolation.


## Using the prepared source once IDA exists

The community server from the share is already installed at:

```text
/root/ctf-hunter-integrations/ida-pro-mcp
```

After installing a licensed IDA Pro 9.4+ (Linux) with idalib:

```bash
export IDADIR=/path/to/IDA/installation
export LD_LIBRARY_PATH="$IDADIR:$LD_LIBRARY_PATH"
/root/ctf-hunter-integrations/ida-pro-mcp/venv/bin/python \
  -c "import idapro; print('idalib ready')"
```

Then merge `opencode.optional.json` into the global OpenCode config and set
`IDADIR` to the real path. Do not register it before that check passes.

If you have a Windows IDA GUI instead, run x64dbg-style remote bridging or
install the IDA MCP plugin there; a license alone is not enough — the IDA
binaries and `idalib` must be installed.
