"""Disk-image, Windows event-log, and registry triage helpers.

These wrap the SleuthKit tools (``mmls``/``fls``/``icat``), the pure-Python
``python-evtx`` parser, and RegRipper. They return structured findings instead
of raw console dumps and never modify the image.
"""

from __future__ import annotations

import logging
import re
import shutil
import subprocess
import time
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

from .analyzer_sandbox import run_analyzer_command

LOG = logging.getLogger(__name__)

FLAG_RE = re.compile(r"[A-Za-z0-9_]{2,}\{[^}\r\n]{1,300}\}")
INTERESTING_SUFFIXES = {
    ".txt", ".log", ".csv", ".json", ".xml", ".html", ".htm", ".php", ".py",
    ".sh", ".conf", ".ini", ".yml", ".yaml", ".md", ".sql", ".eml", ".bat",
    ".ps1", ".cmd", ".cfg", ".env", ".bak",
}
INTERESTING_NAMES = re.compile(
    r"(flag|secret|password|passwd|credential|token|config|readme|note|backup|history|key)",
    re.I,
)


def _run(command: list[str], timeout: float = 120.0) -> dict[str, Any]:
    result = run_analyzer_command(
        command,
        timeout=max(1.0, min(float(timeout), 900.0)),
        text=False,
    )
    return {
        "returncode": result["returncode"],
        "stdout": result["stdout"] or b"",
        "stderr": result["stderr"] or b"",
        "elapsed": result["elapsed"],
        "timed_out": bool(result.get("timed_out")),
        "mode": result.get("mode", ""),
        "sandboxed": bool(result.get("sandboxed")),
    }


def _text(value: Any) -> str:
    if isinstance(value, bytes):
        return value.decode("utf-8", errors="replace")
    return str(value or "")


# ---------------------------------------------------------------------------
# Disk images


def parse_mmls(output: str) -> list[dict[str, Any]]:
    partitions = []
    for line in output.splitlines():
        match = re.match(r"^\s*(\d+):\s+(\S+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(.*)$", line)
        if not match:
            continue
        slot, kind, start, end, length, description = match.groups()
        partitions.append({
            "slot": int(slot),
            "type": kind,
            "start": int(start),
            "end": int(end),
            "length": int(length),
            "description": description.strip(),
        })
    return partitions


def _filesystem_offset(partition: dict[str, Any]) -> int | None:
    description = partition.get("description", "").lower()
    if partition["type"] in {"Meta", "Unallocated"} or partition["start"] == 0:
        return None
    if "primary table" in description or "extended" in description:
        return None
    return int(partition["start"])


def _parse_fls(output: str) -> list[dict[str, str]]:
    files = []
    for line in output.splitlines():
        match = re.match(r"^\s*[rd]/[rd]\s+(\S+):\s+(.*)$", line)
        if not match:
            continue
        inode_field, name = match.groups()
        inode = inode_field.split("-")[0]
        files.append({"inode": inode, "path": name.strip()})
    return files


def disk_triage(path: Path, *, max_files: int = 20000, max_extract: int = 30, timeout: float = 180.0) -> dict[str, Any]:
    mmls = shutil.which("mmls")
    fls = shutil.which("fls")
    icat = shutil.which("icat")
    if not all((mmls, fls, icat)):
        raise ValueError("SleuthKit tools (mmls/fls/icat) are not installed")
    table = _run([mmls, str(path)], min(timeout, 120))
    partitions = parse_mmls(_text(table["stdout"]))
    scans = []
    targets: list[tuple[int | None, str]] = []
    for partition in partitions:
        offset = _filesystem_offset(partition)
        if offset is not None:
            targets.append((offset, partition.get("description", "")))
    if not targets:
        targets.append((None, "raw filesystem"))

    extracted = []
    total_files = 0
    remaining = max(0, min(int(max_extract), 200))
    for offset, label in targets[:8]:
        command = [fls, "-r", "-p"]
        if offset is not None:
            command.extend(["-o", str(offset)])
        command.append(str(path))
        listing = _run(command, timeout)
        files = _parse_fls(_text(listing["stdout"]))
        total_files += len(files)
        interesting = [
            item for item in files
            if Path(item["path"]).suffix.lower() in INTERESTING_SUFFIXES
            or INTERESTING_NAMES.search(item["path"])
        ][:max_files]
        scans.append({
            "offset": offset,
            "label": label,
            "files": len(files),
            "interesting": len(interesting),
            "timed_out": listing["timed_out"],
        })
        for item in interesting:
            if remaining <= 0:
                break
            command = [icat]
            if offset is not None:
                command.extend(["-o", str(offset)])
            command.extend([str(path), item["inode"]])
            content = _run(command, 30)
            raw = content["stdout"] or b""
            if not raw or len(raw) > 2_000_000:
                continue
            text = raw.decode("utf-8", errors="replace")
            flags = list(dict.fromkeys(FLAG_RE.findall(text)))
            if not flags and not INTERESTING_NAMES.search(item["path"]):
                continue
            extracted.append({
                "path": item["path"],
                "inode": item["inode"],
                "bytes": len(raw),
                "flags": flags[:10],
                "preview": text[:1500],
            })
            remaining -= 1
        if remaining <= 0:
            break

    return {
        "ok": True,
        "image": str(path),
        "partitions": partitions,
        "scans": scans,
        "total_files": total_files,
        "extracted": extracted,
        "timed_out": bool(table["timed_out"]),
        "stderr_tail": _text(table["stderr"])[-1000:],
    }


# ---------------------------------------------------------------------------
# EVTX


def _flatten(element: ET.Element, prefix: str = "") -> dict[str, str]:
    flat: dict[str, str] = {}
    for child in element:
        tag = child.tag.split("}")[-1]
        key = f"{prefix}{tag}"
        if len(child):
            for nested_key, nested_value in _flatten(child, key + ".").items():
                if nested_key in flat:
                    flat[nested_key] = f"{flat[nested_key]} | {nested_value}"
                else:
                    flat[nested_key] = nested_value
        else:
            text = (child.text or "").strip()
            if text:
                if key in flat:
                    flat[key] = f"{flat[key]} | {text}"
                else:
                    flat[key] = text
            for attr_name, attr_value in child.attrib.items():
                attr_key = f"{key}.@{attr_name}"
                if attr_key in flat:
                    flat[attr_key] = f"{flat[attr_key]} | {attr_value}"
                else:
                    flat[attr_key] = attr_value
    return flat


def evtx_triage(
    path: Path,
    *,
    event_ids: list[int] | None = None,
    query: str = "",
    limit: int = 200,
    max_records: int = 200_000,
) -> dict[str, Any]:
    try:
        from Evtx.Evtx import Evtx
    except ImportError as exc:
        raise ValueError(f"python-evtx is not installed: {exc}") from exc
    wanted = {int(item) for item in (event_ids or [])}
    needle = (query or "").lower().strip()
    records: list[dict[str, Any]] = []
    counts: dict[str, int] = {}
    flags: list[str] = []
    total = 0
    with Evtx(str(path)) as log:
        for record in log.records():
            total += 1
            if total > max_records:
                break
            try:
                root = ET.fromstring(record.xml())
            except ET.ParseError:
                continue
            flat = _flatten(root)
            event_id = ""
            for key, value in flat.items():
                if key.endswith("EventID"):
                    event_id = value
                    break
            if event_id:
                counts[event_id] = counts.get(event_id, 0) + 1
            if wanted and event_id not in {str(item) for item in wanted}:
                continue
            blob = " ".join(flat.values())
            if needle and needle not in blob.lower():
                continue
            for value in flat.values():
                for flag in FLAG_RE.findall(value):
                    if flag not in flags:
                        flags.append(flag)
            if len(records) < max(1, min(int(limit), 2000)):
                wanted_fields = {
                    "EventID", "TimeCreated", "Computer", "Channel", "Provider",
                    "Level", "Task", "EventRecordID", "Data", "SubjectUserName",
                    "TargetUserName", "IpAddress", "Image", "CommandLine",
                    "SystemTime", "Name",
                }
                picked = {}
                for key, value in flat.items():
                    short = key.split(".")[-1]
                    if short in wanted_fields or short.startswith("@") or "EventData.Data" in key:
                        picked[key] = value
                records.append({"event_id": event_id, "fields": picked})
    return {
        "ok": True,
        "file": str(path),
        "total_records": min(total, max_records),
        "event_id_counts": dict(sorted(counts.items(), key=lambda item: item[1], reverse=True)[:50]),
        "matched": len(records),
        "records": records,
        "flags": flags[:20],
        "hint": "Filter with event_ids (4624 logon, 4688 process, 1102 log clear) or a query substring.",
    }


# ---------------------------------------------------------------------------
# Registry


def registry_triage(path: Path, *, plugin: str = "", timeout: float = 180.0) -> dict[str, Any]:
    regripper = shutil.which("regripper") or shutil.which("rip")
    if not regripper:
        raise ValueError("regripper is not installed")
    guess = _run([regripper, "-r", str(path), "-g"], 30)
    command = [regripper, "-r", str(path)]
    if plugin:
        command.extend(["-p", plugin])
    else:
        command.append("-a")
    run = _run(command, timeout)
    text = _text(run["stdout"])
    keywords = re.compile(
        r"(password|passwd|secret|token|api[_-]?key|username|user name|last write|"
        r"run\\|runonce|service|usb|recent|typed|wifi|ssid|flag)",
        re.I,
    )
    hits = [line.strip() for line in text.splitlines() if line.strip() and keywords.search(line)]
    flags = list(dict.fromkeys(FLAG_RE.findall(text)))
    return {
        "ok": True,
        "file": str(path),
        "hive_guess": _text(guess["stdout"]).strip()[:1000],
        "plugin": plugin or "all",
        "lines": len(text.splitlines()),
        "highlights": list(dict.fromkeys(hits))[:200],
        "flags": flags[:20],
        "timed_out": run["timed_out"],
        "stderr_tail": _text(run["stderr"])[-1000:],
    }


# ---------------------------------------------------------------------------
# Browser SQLite


def _chrome_time(value: Any) -> str:
    try:
        import datetime as _dt
        stamp = _dt.datetime(1601, 1, 1, tzinfo=_dt.timezone.utc) + _dt.timedelta(microseconds=int(value))
        return stamp.isoformat()
    except Exception:
        return str(value)


def _firefox_time(value: Any) -> str:
    try:
        import datetime as _dt
        stamp = _dt.datetime(1970, 1, 1, tzinfo=_dt.timezone.utc) + _dt.timedelta(microseconds=int(value))
        return stamp.isoformat()
    except Exception:
        return str(value)


def browser_triage(path: Path, *, limit: int = 200) -> dict[str, Any]:
    import sqlite3

    connection = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    connection.row_factory = sqlite3.Row
    try:
        tables = [row[0] for row in connection.execute(
            "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name"
        )]
        result: dict[str, Any] = {"ok": True, "file": str(path), "tables": tables,
                                  "browser": "unknown", "history": [], "downloads": [],
                                  "cookies": [], "flags": []}
        if "urls" in tables:  # Chrome/Edge/Brave
            result["browser"] = "chromium"
            rows = connection.execute(
                "SELECT url, title, visit_count, last_visit_time FROM urls "
                "ORDER BY last_visit_time DESC LIMIT ?", (max(1, min(limit, 2000)),)
            ).fetchall()
            result["history"] = [
                {"url": row["url"], "title": row["title"], "visits": row["visit_count"],
                 "last_visit": _chrome_time(row["last_visit_time"])}
                for row in rows
            ]
            if "downloads" in tables:
                rows = connection.execute(
                    "SELECT target_path, tab_url, total_bytes, start_time FROM downloads "
                    "ORDER BY start_time DESC LIMIT ?", (max(1, min(limit, 500)),)
                ).fetchall()
                result["downloads"] = [
                    {"path": row["target_path"], "url": row["tab_url"], "bytes": row["total_bytes"],
                     "start": _chrome_time(row["start_time"])}
                    for row in rows
                ]
            if "cookies" in tables:
                rows = connection.execute(
                    "SELECT host_key, name, path, expires_utc, is_secure FROM cookies LIMIT ?",
                    (max(1, min(limit, 1000)),)
                ).fetchall()
                result["cookies"] = [dict(row) for row in rows]
        elif "moz_places" in tables:  # Firefox
            result["browser"] = "firefox"
            rows = connection.execute(
                "SELECT url, title, visit_count, last_visit_date FROM moz_places "
                "ORDER BY last_visit_date DESC LIMIT ?", (max(1, min(limit, 2000)),)
            ).fetchall()
            result["history"] = [
                {"url": row["url"], "title": row["title"], "visits": row["visit_count"],
                 "last_visit": _firefox_time(row["last_visit_date"])}
                for row in rows
            ]
            if "moz_cookies" in tables:
                rows = connection.execute(
                    "SELECT host, name, path, expiry, is_secure FROM moz_cookies LIMIT ?",
                    (max(1, min(limit, 1000)),)
                ).fetchall()
                result["cookies"] = [dict(row) for row in rows]
        blob = " ".join(
            [item.get("url", "") + " " + item.get("title", "") for item in result["history"]]
            + [item.get("path", "") + " " + item.get("url", "") for item in result["downloads"]]
        )
        result["flags"] = list(dict.fromkeys(FLAG_RE.findall(blob)))[:20]
        return result
    finally:
        connection.close()


# ---------------------------------------------------------------------------
# Email


def email_triage(path: Path, output_dir: Path, *, max_attachment: int = 5_000_000) -> dict[str, Any]:
    import email
    import email.policy
    import hashlib

    output_dir.mkdir(parents=True, exist_ok=True)
    with path.open("rb") as handle:
        message = email.message_from_binary_file(handle, policy=email.policy.default)
    headers = {
        key: str(message.get(key, ""))
        for key in ("From", "To", "Cc", "Subject", "Date", "Message-ID", "Reply-To", "Return-Path")
    }
    body_parts: list[str] = []
    attachments: list[dict[str, Any]] = []
    urls: list[str] = []
    for part in message.walk():
        content_type = part.get_content_type()
        disposition = part.get_content_disposition()
        if disposition == "attachment" or part.get_filename():
            filename = part.get_filename() or f"attachment_{len(attachments)}"
            payload = part.get_payload(decode=True) or b""
            if len(payload) <= max_attachment:
                target = output_dir / Path(filename).name
                target.write_bytes(payload)
                attachments.append({
                    "filename": filename,
                    "bytes": len(payload),
                    "sha256": hashlib.sha256(payload).hexdigest(),
                    "saved": str(target),
                })
            continue
        if content_type.startswith("text/"):
            try:
                body_parts.append(part.get_content())
            except Exception:
                payload = part.get_payload(decode=True) or b""
                body_parts.append(payload.decode("utf-8", errors="replace"))
    body = "\n".join(body_parts)
    urls = list(dict.fromkeys(re.findall(r"https?://[^\s\"'<>]+", body)))[:100]
    flags = list(dict.fromkeys(FLAG_RE.findall(body + "\n" + str(headers))))[:20]
    return {
        "ok": True,
        "file": str(path),
        "headers": headers,
        "body_preview": body[:5000],
        "urls": urls,
        "attachments": attachments,
        "flags": flags,
    }
