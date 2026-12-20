"""External MCP/service discovery and routing. No fake capability claims."""

from __future__ import annotations

import json
import os
import shutil
import socket
import urllib.error
import urllib.request
from pathlib import Path

from .config import Settings
from .knowledge import neo4j_status


def _probe(url: str, timeout: int = 3) -> dict:
    if not url:
        return {"reachable": False, "reason": "not configured"}
    try:
        request = urllib.request.Request(url, headers={"User-Agent": "ctf-hunter-mcp/0.1"})
        with urllib.request.urlopen(request, timeout=timeout) as response:
            body = response.read(4096).decode("utf-8", errors="replace")
            return {"reachable": True, "status": response.status, "body": body[:1000]}
    except urllib.error.HTTPError as exc:
        return {"reachable": True, "status": exc.code, "body": exc.read(1000).decode("utf-8", "replace")}
    except (urllib.error.URLError, OSError) as exc:
        return {"reachable": False, "reason": str(exc)[:300]}


def _probe_brief(url: str, timeout: int = 3) -> dict:
    result = _probe(url, timeout=timeout)
    result.pop("body", None)
    return result


def _tcp_open(host: str, port: int, timeout: float = 1.5) -> bool:
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return True
    except OSError:
        return False


def _opencode_servers() -> dict:
    candidates = [
        Path.home() / ".config" / "opencode" / "opencode.json",
        Path.home() / ".config" / "opencode" / "opencode.jsonc",
        Path.cwd() / "opencode.json",
    ]
    merged: dict = {}
    for path in candidates:
        if not path.is_file():
            continue
        try:
            text = path.read_text(encoding="utf-8")
            # JSONC is close enough for a status view; strip // comments.
            lines = [line for line in text.splitlines() if not line.strip().startswith("//")]
            data = json.loads("\n".join(lines))
        except (OSError, json.JSONDecodeError):
            continue
        servers = (data.get("mcp") or {}).get("servers") or {}
        merged.update(servers)
    return merged


def status(settings: Settings, db=None) -> dict:
    servers = _opencode_servers()
    adstrike_path = Path("/root/ctf-hunter-integrations/AdStrike/mcp_server.py")
    ida_installed = bool(
        shutil.which("ida64") or shutil.which("idat64") or shutil.which("idalib")
        or list(Path("/opt").glob("ida*"))
    )
    x64dbg_exe = Path("/root/ctf-hunter-integrations/x64dbg/app/release/x64/x64dbg.exe")
    x64dbg_installed = bool(shutil.which("wine") and x64dbg_exe.is_file())
    x64dbg_connected = _tcp_open("127.0.0.1", 50000) and _tcp_open("127.0.0.1", 50001)
    result = {
        "opencode_servers": {
            name: {
                "type": cfg.get("type", "local" if cfg.get("command") else "remote"),
                "configured": True,
            }
            for name, cfg in servers.items()
        },
        "ctf-hunter": {"configured": True, "running": True},
        "ghidra-mcp": {
            "configured": "ghidra-mcp" in servers,
            "probe": _probe(settings.ghidra_mcp_url.rstrip("/") + "/check_connection"),
            "note": "GhidraMCP v7 targets Ghidra 12.2 and Java 25; start Ghidra with the project open.",
        },
        "ida-pro-mcp": {
            "configured": "ida-pro-mcp" in servers,
            "installed": ida_installed,
            "note": "IDA Pro is not installed on this host" if not ida_installed else "IDA Pro detected.",
            "successor": "https://github.com/HexRaysSA/ida-mcp (official Hex-Rays IDA MCP)",
        },
        "x64dbg": {
            "configured": "x64dbg" in servers,
            "installed": x64dbg_installed,
            "relay_connected": x64dbg_connected,
            "note": "Wine + x64dbg Automate relay is live."
            if x64dbg_connected else "Run /root/ctf-hunter-integrations/x64dbg/start-stack.sh.",
        },
        "adstrike": {
            "configured": "adstrike" in servers,
            "installed": adstrike_path.is_file(),
            "path": str(adstrike_path),
            "note": "AD tooling must already be installed for individual modules.",
        },
        "hexstrike": {
            "configured": "hexstrike" in servers,
            "probe": _probe_brief(settings.hexstrike_url.rstrip("/") + "/health"),
        },
        "neo4j": neo4j_status(settings),
        "ctfd": {
            "configured": bool(settings.ctfd_url and settings.ctfd_token),
            "probe": _probe_brief(settings.ctfd_url or ""),
            "auto_submit": settings.ctfd_auto_submit,
        },
        "local_tools": settings.tool_status(),
        "docker": bool(shutil.which("docker")),
    }
    return result


def routes(category: str, signals: list[str] | None = None) -> list[dict]:
    signals = signals or []
    joined = " ".join(signals).lower()
    routes: list[dict] = []
    if category == "reverse" or "binary" in joined:
        routes.append({
            "mcp": "ghidra-mcp",
            "why": "static decompilation, function/xref investigation",
            "actions": ["list_functions", "decompile_function(main/check)", "get_xrefs_to(success_string)"],
        })
        routes.append({
            "mcp": "ida-pro-mcp",
            "why": "alternative decompiler if IDA Pro is licensed/installed",
            "actions": ["decompile selected function", "inspect cross-references"],
            "available": False,
        })
    if category == "pwn" or "buffer overflow" in joined or "rop" in joined:
        routes.append({
            "mcp": "hexstrike",
            "why": "GDB/pwntools/ROPgadget/checksec orchestration",
            "actions": ["checksec", "cyclic offset", "ROP gadget search", "local exploit test"],
        })
        routes.append({
            "mcp": "x64dbg",
            "why": "Windows runtime debugging (only on a Windows analysis host)",
            "available": False,
        })
    if category == "web":
        routes.append({
            "mcp": "hexstrike",
            "why": "authorized web recon and exploitation tools",
            "actions": ["ffuf content discovery", "sqlmap/nuclei only within target scope", "HTTP request replay"],
        })
    if any(word in joined for word in ("active directory", "ldap", "kerberos", "adcs", "bloodhound", "domain controller")):
        routes.append({
            "mcp": "adstrike",
            "why": "AD enumeration, roasting, ACL/ADCS paths, BloodHound",
            "actions": ["set_engagement", "nmap_scan", "enumerate_ldap", "collect_bloodhound"],
        })
    if category == "osint" or any(
        word in joined
        for word in ("geolocation", "photo", "coordinates", "exif", "location", "billboard")
    ):
        routes.append({
            "mcp": "ctf-hunter",
            "why": "local geolocation toolkit (EXIF, OCR, OSM corridor scan, satellite tiles)",
            "actions": [
                "geo_scene_report",
                "geo_ocr(rectify=[...], langs='khm')",
                "geo_corridor_scan",
                "geo_tile_mosaic",
                "geo_streetview",
                "geo_format_flag",
            ],
        })
        routes.append({
            "mcp": "ctf-hunter",
            "why": "reverse-image pivots (Google Vision/Bing when keys are set)",
            "actions": ["geo_reverse_image", "geo_vlm"],
        })
    if category in ("forensics", "stego", "crypto", "misc"):
        routes.append({
            "mcp": "hexstrike",
            "why": "optional specialist tool automation (volatility, binwalk, zsteg, hashcat)",
            "actions": ["run a single evidence-relevant tool, not a full scan"],
        })
    routes.append({
        "mcp": "neo4j",
        "why": "reuse technique outcomes and findings from previous challenges",
        "actions": ["search_ctf_knowledge", "sync_challenge_to_neo4j"],
    })
    return routes


def install_paths() -> dict:
    return {
        "integrations_root": str(Path("/root/ctf-hunter-integrations")),
        "opencode_global_config": str(Path.home() / ".config" / "opencode" / "opencode.json"),
        "notes": {
            "ghidra": "Ghidra 12.2 installed at /root/ghidra; GhidraMCP extension/bridge require a GUI/headless server.",
            "ida": "Requires licensed IDA Pro; not installed.",
            "x64dbg": "Requires Windows or Wine + x64dbg; not installed.",
            "adstrike": "Python 3.10+; install requirements and run mcp_server.py over stdio.",
            "hexstrike": "Flask API + MCP bridge; start hexstrike_server.py then hexstrike_mcp.py.",
            "neo4j": "Official neo4j-mcp-server package plus a running Neo4j instance.",
        },
    }
