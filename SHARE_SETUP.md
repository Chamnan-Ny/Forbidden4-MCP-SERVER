# CTF Hunter MCP — Friend Setup Guide

This repository is a clean full snapshot containing the server source, tests,
skills, evaluation suite, Docker configuration, and the complete knowledge
corpus (playbooks + writeups). It intentionally excludes:

- `.env` and any account credentials/tokens
- `challenges/` (personal challenge workspaces and flags)
- `reports/` (generated solve reports)
- local databases (`hunter.db`, `knowledge.db`)
- `.venv/`, caches, and machine-specific build artifacts

## 1. Requirements

- Linux (Kali/Ubuntu recommended) or WSL2 on Windows
- Python 3.12+ (3.13 recommended)
- Docker Engine + Compose plugin
- ~15 GB free disk for base images; more if building optional solver profiles
- 8 GB+ RAM recommended (browser + solver + Neo4j can be memory-heavy)

## 2. Clone and install

```bash
git clone <private-repo-url> ctf-hunter-mcp
cd ctf-hunter-mcp

python3 -m venv .venv
.venv/bin/python -m pip install --upgrade pip
.venv/bin/pip install -e '.[dev]'
```

## 3. Configure environment

```bash
cp .env.example .env
chmod 600 .env
```

For offline/local solving, the defaults are sufficient. Leave optional
integrations (CTFd, Neo4j, Burp, geolocation/VLM keys) empty unless you have
your own credentials. Never commit `.env`.

## 4. Build Docker images

```bash
sh docker/solver/build.sh
docker build -t ctf-hunter-browser:latest docker/browser
docker build -t ctf-hunter-sandbox:latest docker/sandbox
```

Optional heavy profiles (each roughly 4 GB):

```bash
sh docker/solver/build.sh blockchain audio forensics mobile sage
```

## 5. Build the local knowledge database

The full knowledge corpus is included, but the searchable SQLite index is
created on your machine. This is a one-time step and needs roughly 2 GB free
under `~/.local/share/ctf-hunter-mcp/`.

```bash
.venv/bin/python scripts/ingest_knowledge.py
.venv/bin/python scripts/sync_skills.py
```

## 6. Verify

```bash
.venv/bin/python -m pytest -q
.venv/bin/python scripts/run_evaluation.py --tier smoke --report-dir /tmp/ctf-eval
```

## 7. Connect to OpenCode

Install OpenCode on your own machine and authenticate with your own account or
API key:

```bash
opencode auth login
```

Copy `config/opencode.example.json` to `~/.config/opencode/opencode.json`,
replace `/home/YOUR_USER/ctf-hunter-mcp` with your actual clone path, and set
file permissions:

```bash
mkdir -p ~/.config/opencode
cp config/opencode.example.json ~/.config/opencode/opencode.json
chmod 600 ~/.config/opencode/opencode.json
opencode mcp list
```

The example config registers `ctf-hunter` only. Additional specialist servers
(GhidraMCP, HexStrike, AdStrike, Neo4j) are optional and must be installed and
configured separately; `config/specialists.json` contains paths from the
original machine and can be edited or left as-is (missing servers simply show
as unavailable).

## 8. Notes

- `AGENTS.md` and some docs contain original paths such as `/root/ctf-hunter-mcp`;
  update them to your own path if you want the same agent instructions.
- The base solver image does not include every optional profile toolchain; build
  only the profiles you need.
- Keep the repository private if it contains imported third-party writeups or
  skills whose licenses require it.
- Never store API keys in `opencode.json` or commit `.env`.
