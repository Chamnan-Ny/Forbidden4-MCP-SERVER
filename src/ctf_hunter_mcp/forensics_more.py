"""Additional forensic parsers: SQLite, USB HID, TLS keylogs, and LNK files."""

from __future__ import annotations

import logging
import re
import shutil
import sqlite3
import subprocess
import time
from pathlib import Path
from typing import Any
from urllib.parse import quote

from .analyzer_sandbox import run_analyzer_command

LOG = logging.getLogger(__name__)
FLAG_RE = re.compile(r"[A-Za-z0-9_]{2,}\{[^}\r\n]{1,300}\}")


def _run(
    command: list[str],
    timeout: float = 180.0,
    *,
    writable_paths: list[Path] | None = None,
) -> dict[str, Any]:
    result = run_analyzer_command(
        command,
        timeout=timeout,
        text=True,
        writable_paths=writable_paths or [],
    )
    return {
        "returncode": result["returncode"],
        "stdout": result["stdout"],
        "stderr": result["stderr"],
        "elapsed": result["elapsed"],
        "timed_out": bool(result.get("timed_out")),
        "mode": result.get("mode", ""),
        "sandboxed": bool(result.get("sandboxed")),
    }


def _safe_value(value: Any, limit: int = 2000) -> Any:
    if isinstance(value, bytes):
        return {"hex": value[:limit].hex(), "bytes": len(value)}
    if isinstance(value, str) and len(value) > limit:
        return value[:limit] + "...[truncated]"
    return value


def sqlite_triage(path: Path, *, limit: int = 50) -> dict[str, Any]:
    connection = sqlite3.connect(f"file:{quote(str(path))}?mode=ro", uri=True)
    connection.row_factory = sqlite3.Row
    try:
        tables = [
            row["name"] for row in connection.execute(
                "SELECT name FROM sqlite_master WHERE type IN ('table','view') ORDER BY name"
            )
        ]
        result: dict[str, Any] = {"ok": True, "file": str(path), "tables": [], "flags": []}
        flags: list[str] = []
        for name in tables[:80]:
            escaped = name.replace('"', '""')
            try:
                columns = [
                    {"name": row["name"], "type": row["type"]}
                    for row in connection.execute(f'PRAGMA table_info("{escaped}")')
                ]
                count_row = connection.execute(f'SELECT COUNT(*) AS n FROM "{escaped}"').fetchone()
                rows = connection.execute(
                    f'SELECT * FROM "{escaped}" LIMIT ?', (max(1, min(limit, 500)),)
                ).fetchall()
            except sqlite3.DatabaseError as exc:
                result["tables"].append({"name": name, "error": str(exc)})
                continue
            preview = []
            for row in rows:
                item = {}
                for key in row.keys():
                    value = _safe_value(row[key])
                    item[key] = value
                    if isinstance(value, str):
                        flags.extend(FLAG_RE.findall(value))
                preview.append(item)
            result["tables"].append({
                "name": name,
                "columns": columns,
                "rows": count_row["n"] if count_row else 0,
                "preview": preview,
            })
        result["flags"] = list(dict.fromkeys(flags))[:50]
        return result
    finally:
        connection.close()


# ---------------------------------------------------------------------------
# USB HID keyboard

HID_MAP = {
    0x04: "a", 0x05: "b", 0x06: "c", 0x07: "d", 0x08: "e", 0x09: "f",
    0x0A: "g", 0x0B: "h", 0x0C: "i", 0x0D: "j", 0x0E: "k", 0x0F: "l",
    0x10: "m", 0x11: "n", 0x12: "o", 0x13: "p", 0x14: "q", 0x15: "r",
    0x16: "s", 0x17: "t", 0x18: "u", 0x19: "v", 0x1A: "w", 0x1B: "x",
    0x1C: "y", 0x1D: "z", 0x1E: "1", 0x1F: "2", 0x20: "3", 0x21: "4",
    0x22: "5", 0x23: "6", 0x24: "7", 0x25: "8", 0x26: "9", 0x27: "0",
    0x28: "\n", 0x29: "<ESC>", 0x2A: "<BS>", 0x2B: "\t", 0x2C: " ",
    0x2D: "-", 0x2E: "=", 0x2F: "[", 0x30: "]", 0x31: "\\", 0x32: "#",
    0x33: ";", 0x34: "'", 0x35: "`", 0x36: ",", 0x37: ".", 0x38: "/",
    0x39: "<CAPS>",
}
HID_SHIFT = {
    "1": "!", "2": "@", "3": "#", "4": "$", "5": "%", "6": "^", "7": "&",
    "8": "*", "9": "(", "0": ")", "-": "_", "=": "+", "[": "{", "]": "}",
    "\\": "|", ";": ":", "'": '"', "`": "~", ",": "<", ".": ">", "/": "?",
}


def _decode_hid_reports(reports: list[tuple[str, bytes]]) -> dict[str, Any]:
    devices: dict[str, list[str]] = {}
    last_key: dict[str, int] = {}
    for device, report in reports:
        if len(report) < 3:
            continue
        device = device or "unknown"
        modifier = report[0]
        key = report[2]
        if key == 0:
            last_key[device] = 0
            continue
        # A held key repeats the same report without a release report in
        # between; suppress those repeats but keep a deliberate double-letter
        # (which has a zero report between the two presses).
        if last_key.get(device) == key:
            continue
        last_key[device] = key
        if key == 0x2A:  # Backspace edits the decoded text.
            if devices.get(device):
                devices[device].pop()
            continue
        char = HID_MAP.get(key)
        if char is None:
            continue
        if modifier & 0x22:
            char = HID_SHIFT.get(char, char.upper() if len(char) == 1 else char)
        devices.setdefault(device, []).append(char)
    decoded = {device: "".join(chars) for device, chars in devices.items()}
    return {
        "devices": decoded,
        "text": "\n".join(f"[{device}] {text}" for device, text in decoded.items()),
        "flags": list(dict.fromkeys(flag for text in decoded.values() for flag in FLAG_RE.findall(text)))[:20],
    }


def usb_hid_decode(path: Path, *, timeout: float = 120.0) -> dict[str, Any]:
    tshark = shutil.which("tshark")
    if not tshark:
        raise ValueError("tshark is not installed")
    command = [
        tshark, "-r", str(path), "-T", "fields",
        "-e", "frame.number", "-e", "usb.src", "-e", "usb.dst",
        "-e", "usb.transfer_type", "-e", "usb.capdata", "-e", "usbhid.data",
    ]
    run = _run(command, timeout)
    reports: list[tuple[str, bytes]] = []
    for line in run["stdout"].splitlines():
        fields = line.split("\t")
        if len(fields) < 6:
            continue
        payload = (fields[5] or fields[4] or "").strip()
        if not payload:
            continue
        clean = re.sub(r"[^0-9a-fA-F]", "", payload)
        if len(clean) % 2:
            continue
        try:
            raw = bytes.fromhex(clean)
        except ValueError:
            continue
        device = fields[1] if fields[1] != "host" else fields[2]
        reports.append((device, raw))
    decoded = _decode_hid_reports(reports)
    return {
        "ok": bool(decoded["devices"]),
        "file": str(path),
        "reports": len(reports),
        **decoded,
        "timed_out": run["timed_out"],
        "stderr_tail": run["stderr"][-1000:],
        "hint": "" if decoded["devices"] else "No 8-byte keyboard reports found; try usb.capdata filters or a different interface.",
    }


# ---------------------------------------------------------------------------
# TLS keylog decryption


def pcap_tls_decrypt(path: Path, keylog: Path, output_dir: Path, *, timeout: float = 180.0) -> dict[str, Any]:
    tshark = shutil.which("tshark")
    if not tshark:
        raise ValueError("tshark is not installed")
    if not keylog.is_file():
        raise ValueError(f"keylog not found: {keylog}")
    output_dir.mkdir(parents=True, exist_ok=True)
    base = [tshark, "-r", str(path)]
    run = None
    for option in ("tls.keylog_file", "ssl.keylog_file"):
        run = _run([*base, "-o", f"{option}:{keylog}", "-Y", "http.request", "-T", "fields",
                    "-e", "frame.number", "-e", "http.request.method", "-e", "http.request.uri",
                    "-e", "http.host", "-e", "http.user_agent", "-e", "http.cookie"], timeout)
        if run["returncode"] == 0:
            break
    requests = []
    for line in (run["stdout"] if run else "").splitlines():
        fields = line.split("\t")
        if len(fields) >= 4:
            requests.append({
                "frame": fields[0], "method": fields[1], "uri": fields[2],
                "host": fields[3], "user_agent": fields[4] if len(fields) > 4 else "",
                "cookie": fields[5] if len(fields) > 5 else "",
            })
    export = _run([*base, "-o", f"tls.keylog_file:{keylog}",
                   "--export-objects", f"http,{output_dir}"], timeout,
                  writable_paths=[output_dir])
    files = sorted(str(item) for item in output_dir.rglob("*") if item.is_file())
    flags = []
    for item in files[:100]:
        try:
            flags.extend(FLAG_RE.findall(Path(item).read_text(encoding="utf-8", errors="replace")[:100_000]))
        except OSError:
            continue
    return {
        "ok": bool(requests or files),
        "pcap": str(path),
        "keylog": str(keylog),
        "requests": requests[:500],
        "exported": files[:200],
        "flags": list(dict.fromkeys(flags))[:20],
        "stderr_tail": (run["stderr"] if run else "")[-1200:],
        "export_stderr_tail": export["stderr"][-800:],
    }


# ---------------------------------------------------------------------------
# Windows LNK


def lnk_triage(path: Path, *, limit: int = 200) -> dict[str, Any]:
    try:
        import pylnk3
    except ImportError as exc:
        raise ValueError(f"pylnk3 is not installed: {exc}") from exc
    files = [path] if path.is_file() else sorted(path.rglob("*.lnk"))[:max(1, min(limit, 1000))]
    records = []
    flags = []
    for item in files:
        try:
            link = pylnk3.Lnk(str(item))
        except Exception as exc:  # noqa: BLE001
            records.append({"file": str(item), "error": str(exc)})
            continue
        info = link.link_info
        record = {
            "file": str(item),
            "target": getattr(link, "path", "") or getattr(info, "local_base_path", ""),
            "relative_path": getattr(link, "relative_path", ""),
            "arguments": getattr(link, "arguments", ""),
            "working_dir": getattr(link, "working_dir", ""),
            "description": getattr(link, "description", ""),
            "icon": getattr(link, "icon", ""),
            "creation_time": str(getattr(link, "creation_time", "")),
            "access_time": str(getattr(link, "access_time", "")),
            "modification_time": str(getattr(link, "modification_time", "")),
            "file_size": getattr(link, "file_size", 0),
            "drive_type": getattr(info, "drive_type", ""),
            "volume_label": getattr(info, "volume_label", ""),
            "network_share": getattr(info, "network_share_name", ""),
        }
        records.append(record)
        blob = " ".join(str(value) for value in record.values())
        flags.extend(FLAG_RE.findall(blob))
    return {
        "ok": bool(records),
        "path": str(path),
        "count": len(records),
        "records": records,
        "flags": list(dict.fromkeys(flags))[:20],
    }


# ---------------------------------------------------------------------------
# Windows Prefetch


def prefetch_triage(path: Path, *, limit: int = 200) -> dict[str, Any]:
    try:
        import pyscca
    except ImportError as exc:
        raise ValueError(f"libscca-python is not installed: {exc}") from exc
    files = [path] if path.is_file() else sorted(path.rglob("*.pf"))[:max(1, min(limit, 1000))]
    records = []
    flags = []
    for item in files:
        try:
            if not pyscca.check_file_signature(str(item)):
                records.append({"file": str(item), "error": "not a prefetch file"})
                continue
            handle = pyscca.open(str(item))
        except Exception as exc:  # noqa: BLE001
            records.append({"file": str(item), "error": str(exc)})
            continue
        try:
            run_count = handle.get_run_count()
            last_runs = []
            for index in range(min(max(1, run_count), 8)):
                try:
                    last_runs.append(str(handle.get_last_run_time(index)))
                except OSError:
                    break
            filenames = []
            for index in range(handle.get_number_of_filenames()):
                try:
                    filenames.append(handle.get_filename(index))
                except OSError:
                    break
            volumes = []
            for index in range(handle.get_number_of_volumes()):
                try:
                    volume = handle.get_volume_information(index)
                    volumes.append({
                        "device": volume.get_device_path(),
                        "serial": volume.get_serial_number(),
                        "creation": str(volume.get_creation_time()),
                    })
                except OSError:
                    break
            record = {
                "file": str(item),
                "executable": handle.get_executable_filename(),
                "format_version": handle.get_format_version(),
                "run_count": run_count,
                "prefetch_hash": handle.get_prefetch_hash(),
                "last_run_times": last_runs,
                "filenames": filenames,
                "volumes": volumes,
            }
            records.append(record)
            blob = " ".join(str(value) for value in record.values())
            flags.extend(FLAG_RE.findall(blob))
        finally:
            handle.close()
    return {
        "ok": bool(records),
        "path": str(path),
        "count": len(records),
        "records": records,
        "flags": list(dict.fromkeys(flags))[:20],
    }
