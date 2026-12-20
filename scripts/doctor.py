#!/usr/bin/env python3
"""Read-only health check for the CTF Hunter stack."""

from __future__ import annotations

import json
import shutil
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from ctf_hunter_mcp.config import get_settings  # noqa: E402
from ctf_hunter_mcp.knowledge import neo4j_status  # noqa: E402
from ctf_hunter_mcp.db import Database  # noqa: E402
from ctf_hunter_mcp.techniques import REGISTRY  # noqa: E402


def probe(url: str, timeout: int = 4) -> dict:
    if not url:
        return {"ok": False, "reason": "not configured"}
    try:
        with urllib.request.urlopen(url, timeout=timeout) as response:
            return {"ok": True, "status": response.status, "body": response.read(500).decode("utf-8", "replace")}
    except Exception as exc:
        return {"ok": False, "reason": str(exc)[:200]}


def main() -> int:
    settings = get_settings()
    settings.ensure_directories()
    db = Database(settings.db_path)
    required = True
    checks: dict[str, object] = {}
    checks["python"] = sys.version.split()[0]
    checks["package"] = "ok"
    checks["database"] = str(settings.db_path)
    checks["challenge_count"] = len(db.list_challenges(limit=500))
    checks["techniques"] = len(REGISTRY)
    checks["docker"] = bool(shutil.which("docker"))
    checks["docker_image"] = bool(
        shutil.which("docker")
        and __import__("subprocess").run(
            ["docker", "image", "inspect", settings.docker_image],
            capture_output=True, check=False,
        ).returncode == 0
    )
    checks["ghidra_mcp"] = probe(settings.ghidra_mcp_url.rstrip("/") + "/check_connection")
    checks["hexstrike"] = probe(settings.hexstrike_url.rstrip("/") + "/health")
    checks["neo4j"] = neo4j_status(settings)
    checks["ctfd"] = {
        "configured": bool(settings.ctfd_url and settings.ctfd_token),
        "probe": probe(settings.ctfd_url or ""),
    }
    import socket
    def tcp(port: int) -> bool:
        try:
            with socket.create_connection(("127.0.0.1", port), timeout=1.5):
                return True
        except OSError:
            return False
    checks["x64dbg"] = {
        "installed": Path("/root/ctf-hunter-integrations/x64dbg/app/release/x64/x64dbg.exe").is_file(),
        "relay": tcp(50000) and tcp(50001),
    }
    checks["local_tools"] = {name: path for name, path in settings.tool_status().items() if path}
    config_path = Path.home() / ".config" / "opencode" / "opencode.json"
    try:
        config = json.loads(config_path.read_text())
        checks["opencode_servers"] = sorted((config.get("mcp") or {}).get("servers", {}))
    except Exception as exc:
        checks["opencode_servers"] = f"unreadable: {exc}"
        required = False

    if not checks["ghidra_mcp"].get("ok"):
        print("WARN: GhidraMCP is not answering; start Ghidra with the project open.", file=sys.stderr)
    if not checks["hexstrike"].get("ok"):
        print("WARN: HexStrike API is not answering; systemctl start hexstrike.", file=sys.stderr)
    if not checks["neo4j"].get("reachable"):
        print("WARN: Neo4j is not reachable; docker start ctf-neo4j.", file=sys.stderr)

    print(json.dumps(checks, indent=2, default=str))
    return 0 if required else 1


if __name__ == "__main__":
    raise SystemExit(main())
