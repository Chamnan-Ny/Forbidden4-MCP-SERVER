"""Cross-source timeline reconstruction and identity attribution.

This module is deliberately dependency-light: it parses JSON chat exports,
HTML renders, CDN/access logs, and (when available) EXIF metadata, then
normalizes every timestamp to UTC and links handles to CDN UIDs, IPs, user
agents, and files.  It is the missing bridge between a forensic artifact pile
and a targeted key-material search.
"""

from __future__ import annotations

import html as html_module
import json
import logging
import re
import shutil
import subprocess
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Iterable

LOG = logging.getLogger(__name__)

MAX_TEXT_BYTES = 8 * 1024 * 1024
MAX_EVENTS = 2_000

OFFSET_RE = re.compile(r"^([+-])(\d{2}):?(\d{2})$")
EXIF_RE = re.compile(
    r"^(\d{4}):(\d{2}):(\d{2})[ T](\d{2}):(\d{2}):(\d{2})(?:\.\d+)?"
    r"(?:\s*([+-]\d{2}:?\d{2}))?$"
)
CHAT_TIME_RE = re.compile(
    r"^(\d{1,2})\s+([A-Za-z]{3})\s+(\d{2}):(\d{2})(?::(\d{2}))?"
    r"(?:\s+([A-Za-z0-9_+:/-]+))?$"
)
LOG_RE = re.compile(
    r'^(?P<ts>\S+)\s+(?P<edge>\S+)\s+(?P<method>[A-Z]+)\s+(?P<path>\S+)\s+'
    r'(?P<status>\d{3})\s+(?P<bytes>\d+)\s+(?P<ip>\S+)\s+'
    r'"(?P<ua>[^"]*)"\s+(?P<uid>\S+)'
)

MONTHS = {
    "jan": 1, "feb": 2, "mar": 3, "apr": 4, "may": 5, "jun": 6,
    "jul": 7, "aug": 8, "sep": 9, "oct": 10, "nov": 11, "dec": 12,
}

KNOWN_ZONE_OFFSETS = {
    "UTC": "+00:00",
    "GMT": "+00:00",
    "ICT": "+07:00",
    "JST": "+09:00",
    "NPT": "+05:45",
    "EST": "-05:00",
    "EDT": "-04:00",
    "CST": "-06:00",
    "CDT": "-05:00",
    "PST": "-08:00",
    "PDT": "-07:00",
}

INCRIMINATING_TERMS = (
    "export", "leak", "upload", "dump", "archive", "thread now",
    "live on the edge", "it's live", "done.", "delete", "deleted",
    "shopping the archive", "sold",
)

LEAK_PATH_TERMS = (
    "leak", "export", "dump", "archive", "monsoon", "verdict", "sealed",
    ".tar", ".tar.gz", ".tgz", ".zip", ".7z", ".rar",
)


def parse_offset(value: str | None) -> timezone | None:
    text = (value or "").strip()
    if not text:
        return None
    upper = text.upper()
    if upper in KNOWN_ZONE_OFFSETS:
        text = KNOWN_ZONE_OFFSETS[upper]
    match = OFFSET_RE.match(text)
    if not match:
        return None
    sign = 1 if match.group(1) == "+" else -1
    hours = int(match.group(2))
    minutes = int(match.group(3))
    if hours > 23 or minutes > 59:
        return None
    return timezone(sign * timedelta(hours=hours, minutes=minutes))


def parse_timestamp(
    value: Any,
    *,
    default_offset: str | timezone | None = None,
    default_year: int | None = None,
) -> datetime | None:
    """Parse ISO-8601, EXIF, epoch, and common log/chat timestamps."""
    if isinstance(value, datetime):
        return value if value.tzinfo else value.replace(tzinfo=parse_offset(default_offset) or timezone.utc)
    if isinstance(value, (int, float)):
        stamp = float(value)
        if stamp > 10_000_000_000_000:
            stamp /= 1_000_000
        elif stamp > 10_000_000_000:
            stamp /= 1_000
        try:
            return datetime.fromtimestamp(stamp, tz=timezone.utc)
        except (OverflowError, OSError, ValueError):
            return None
    text = str(value or "").strip()
    if not text:
        return None
    # Unix epoch as digits.
    if re.fullmatch(r"\d{9,16}", text):
        return parse_timestamp(int(text), default_offset=default_offset)

    exif = EXIF_RE.match(text)
    if exif:
        year, month, day, hour, minute, second = map(int, exif.groups()[:6])
        offset = parse_offset(exif.group(7)) or parse_offset(default_offset) or timezone.utc
        try:
            return datetime(year, month, day, hour, minute, second, tzinfo=offset)
        except ValueError:
            return None

    iso = text.replace("Z", "+00:00")
    try:
        parsed = datetime.fromisoformat(iso)
        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=parse_offset(default_offset) or timezone.utc)
        return parsed
    except ValueError:
        pass

    chat = CHAT_TIME_RE.match(text)
    if chat:
        day = int(chat.group(1))
        month = MONTHS.get(chat.group(2).lower())
        hour = int(chat.group(3))
        minute = int(chat.group(4))
        second = int(chat.group(5) or 0)
        zone = chat.group(6)
        year = default_year or datetime.now(timezone.utc).year
        offset = (
            parse_offset(zone)
            or parse_offset(default_offset)
            or timezone.utc
        )
        if month:
            try:
                return datetime(year, month, day, hour, minute, second, tzinfo=offset)
            except ValueError:
                return None

    for fmt in (
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%dT%H:%M:%S",
        "%Y/%m/%d %H:%M:%S",
        "%d/%m/%Y %H:%M:%S",
        "%Y%m%d%H%M%S",
        "%Y-%m-%d",
    ):
        try:
            parsed = datetime.strptime(text, fmt)
            return parsed.replace(tzinfo=parse_offset(default_offset) or timezone.utc)
        except ValueError:
            continue
    return None


def iso_utc(value: datetime | None) -> str:
    if value is None:
        return ""
    return value.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _event(
    *,
    kind: str,
    source: str,
    timestamp: Any,
    default_offset: str | timezone | None = None,
    default_year: int | None = None,
    actor: str = "",
    text: str = "",
    metadata: dict[str, Any] | None = None,
) -> dict | None:
    parsed = parse_timestamp(timestamp, default_offset=default_offset, default_year=default_year)
    if parsed is None:
        return None
    utc = parsed.astimezone(timezone.utc)
    offset = parsed.utcoffset() or timedelta(0)
    total_minutes = int(offset.total_seconds() // 60)
    sign = "+" if total_minutes >= 0 else "-"
    total_minutes = abs(total_minutes)
    offset_text = f"{sign}{total_minutes // 60:02d}:{total_minutes % 60:02d}"
    return {
        "kind": kind,
        "source": source,
        "actor": (actor or "").lstrip("@").strip(),
        "timestamp_raw": str(timestamp or ""),
        "utc": iso_utc(utc),
        "local": parsed.isoformat(),
        "offset": offset_text,
        "text": (text or "")[:8_000],
        "metadata": metadata or {},
    }


def _read_text(path: Path, max_bytes: int = MAX_TEXT_BYTES) -> str:
    try:
        data = path.read_bytes()[:max_bytes]
    except OSError:
        return ""
    if b"\x00" in data[:4096]:
        return ""
    return data.decode("utf-8", errors="replace")


def _default_year(data: Any) -> int | None:
    """Derive a year from _meta.exported_at so rendered times without a year work."""
    if isinstance(data, dict):
        for key in ("exported_at", "created_at", "timestamp"):
            value = data.get(key)
            if isinstance(value, str) and re.match(r"\d{4}", value):
                try:
                    return int(value[:4])
                except ValueError:
                    pass
        meta = data.get("_meta")
        if isinstance(meta, dict):
            return _default_year(meta)
    return None


def extract_json(data: Any, source: str) -> tuple[list[dict], list[dict]]:
    """Extract messages, edits, deletions, and metadata from a chat export."""
    events: list[dict] = []
    members: list[dict] = []
    if not isinstance(data, dict):
        return events, members
    year = _default_year(data)
    meta = data.get("_meta") if isinstance(data.get("_meta"), dict) else {}
    home_tz = meta.get("home_timezone_display") or "+00:00"
    raw_members = data.get("members")
    if isinstance(raw_members, list):
        for item in raw_members:
            if not isinstance(item, dict):
                continue
            member = {
                "handle": str(item.get("handle") or item.get("name") or "").lstrip("@").strip(),
                "uid": str(item.get("cdn_uid") or item.get("uid") or "").strip(),
                "tz": str(item.get("tz") or home_tz),
                "loc": str(item.get("loc") or item.get("location") or ""),
                "role": str(item.get("role") or ""),
                "raw": item,
            }
            if member["handle"]:
                members.append(member)
    tz_by_handle = {item["handle"]: item["tz"] for item in members}
    uid_by_handle = {item["handle"]: item["uid"] for item in members}

    exported = meta.get("exported_at")
    if exported:
        ev = _event(kind="export_meta", source=source, timestamp=exported, actor="", metadata=dict(meta))
        if ev:
            events.append(ev)

    messages = data.get("messages")
    if isinstance(messages, list):
        for item in messages:
            if not isinstance(item, dict):
                continue
            actor = str(item.get("author") or item.get("user") or "").lstrip("@").strip()
            tz = tz_by_handle.get(actor, home_tz)
            text = str(item.get("text") or "")
            deleted = bool(item.get("deleted"))
            edited = bool(item.get("edited") or item.get("edit_history"))
            base_meta = {
                "message_id": item.get("id"),
                "tz": tz,
                "deleted": deleted,
                "edited": edited,
                "uid": uid_by_handle.get(actor, ""),
            }
            ev = _event(
                kind="message", source=source, timestamp=item.get("ts") or item.get("timestamp"),
                default_offset=tz, default_year=year, actor=actor, text=text,
                metadata={**base_meta, "shadow": False},
            )
            if ev:
                events.append(ev)
            shadow = item.get("deleted_shadow")
            if shadow:
                ev = _event(
                    kind="deleted_shadow", source=source,
                    timestamp=item.get("ts") or item.get("timestamp"),
                    default_offset=tz, default_year=year, actor=actor, text=str(shadow),
                    metadata={**base_meta, "shadow": True},
                )
                if ev:
                    events.append(ev)
            for edit in item.get("edit_history") or []:
                if not isinstance(edit, dict):
                    continue
                ev = _event(
                    kind="edit", source=source, timestamp=edit.get("ts") or edit.get("timestamp"),
                    default_offset=tz, default_year=year, actor=actor, text=str(edit.get("text") or ""),
                    metadata={**base_meta, "shadow": False, "edit_of": item.get("id")},
                )
                if ev:
                    events.append(ev)
    return events, members


def extract_log(text: str, source: str) -> tuple[list[dict], list[dict]]:
    events: list[dict] = []
    for line in text.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        match = LOG_RE.match(line.strip())
        if not match:
            continue
        uid = match.group("uid")
        if uid == "-":
            uid = ""
        elif uid.startswith("uid="):
            uid = uid[4:]
        ev = _event(
            kind="http", source=source, timestamp=match.group("ts"),
            default_offset="+00:00", actor="",
            metadata={
                "edge": match.group("edge"),
                "method": match.group("method"),
                "path": match.group("path"),
                "status": int(match.group("status")),
                "bytes": int(match.group("bytes")),
                "client_ip": match.group("ip"),
                "user_agent": match.group("ua"),
                "uid": uid,
            },
        )
        if ev:
            events.append(ev)
    return events, []


def extract_html(text: str, source: str, *, default_year: int | None = None) -> tuple[list[dict], list[dict]]:
    events: list[dict] = []
    for match in re.finditer(r'<div class="msg">(.*?)</div>', text, re.S | re.I):
        block = match.group(1)
        time_match = re.search(r'<span class="t">(.*?)</span>', block, re.S | re.I)
        actor_match = re.search(r'<span class="a">(.*?)</span>', block, re.S | re.I)
        body_match = re.search(r'<span class="b">(.*)</span>', block, re.S | re.I)
        if not (time_match and actor_match and body_match):
            continue
        actor = re.sub(r"<[^>]+>", "", actor_match.group(1)).strip().lstrip("@")
        body = html_module.unescape(re.sub(r"<[^>]+>", "", body_match.group(1))).strip()
        body = re.sub(r"\s*\(edited\)\s*$", "", body, flags=re.I).strip()
        if not body or body == "[message deleted]":
            continue
        timestamp = html_module.unescape(re.sub(r"<[^>]+>", "", time_match.group(1))).strip()
        ev = _event(
            kind="message", source=source, timestamp=timestamp,
            default_offset="+07:00", default_year=default_year, actor=actor, text=body,
            metadata={"rendered": True, "deleted": False},
        )
        if ev:
            events.append(ev)
    return events, []


def _exif_events(path: Path) -> list[dict]:
    if shutil.which("exiftool"):
        from .analyzer_sandbox import run_analyzer_command

        try:
            proc = run_analyzer_command(
                [
                    "exiftool", "-j", "-a", "-u",
                    "-DateTimeOriginal", "-CreateDate", "-OffsetTime",
                    "-OffsetTimeOriginal", "-Artist", "-ImageDescription",
                    "-Software", "-FileName", str(path),
                ],
                timeout=30,
                text=True,
            )
            payload = json.loads(str(proc.get("stdout") or "[]"))
        except (OSError, ValueError, json.JSONDecodeError):
            payload = []
        events: list[dict] = []
        for item in payload if isinstance(payload, list) else []:
            if not isinstance(item, dict):
                continue
            stamp = item.get("DateTimeOriginal") or item.get("CreateDate")
            offset = item.get("OffsetTimeOriginal") or item.get("OffsetTime") or "+00:00"
            ev = _event(
                kind="exif", source=f"exif:{path.name}", timestamp=stamp,
                default_offset=offset, actor=str(item.get("Artist") or ""),
                text=str(item.get("ImageDescription") or ""),
                metadata={
                    "software": str(item.get("Software") or ""),
                    "file": path.name,
                    "path": str(path),
                },
            )
            if ev:
                events.append(ev)
        if events:
            return events
    # Pillow fallback.
    try:
        from PIL import Image

        with Image.open(path) as image:
            exif = image.getexif()
            values: dict[int, Any] = dict(exif)
            try:
                values.update(dict(exif.get_ifd(0x8769)))
            except Exception:  # noqa: BLE001
                pass
            stamp = values.get(36867) or values.get(306)
            offset = values.get(36881) or values.get(36880) or "+00:00"
            ev = _event(
                kind="exif", source=f"exif:{path.name}", timestamp=stamp,
                default_offset=offset, actor=str(values.get(315) or ""),
                text=str(values.get(270) or ""),
                metadata={
                    "software": str(values.get(305) or ""),
                    "file": path.name,
                    "path": str(path),
                },
            )
            return [ev] if ev else []
    except Exception:  # noqa: BLE001
        return []


def _decode_json_or_html(
    path: Path,
    text: str,
    *,
    default_year: int | None = None,
) -> tuple[list[dict], list[dict]]:
    suffix = path.suffix.lower()
    if suffix == ".json" or text.lstrip().startswith("{"):
        try:
            data = json.loads(text)
            return extract_json(data, f"json:{path.name}")
        except json.JSONDecodeError:
            pass
    if suffix in {".html", ".htm"} or "<html" in text[:2000].lower():
        year = default_year
        match = re.search(r"20\d{2}", text)
        if match:
            try:
                year = int(match.group(0))
            except ValueError:
                pass
        return extract_html(text, f"html:{path.name}", default_year=year)
    return [], []


def reconstruct(
    paths: Iterable[str | Path],
    *,
    challenge_name: str = "",
    max_events: int = MAX_EVENTS,
) -> dict:
    """Build a UTC timeline, identity graph, and leak-suspect ranking."""
    unique_paths: list[Path] = []
    seen: set[str] = set()
    for raw in paths:
        path = Path(raw).expanduser()
        if not path.exists() or not path.is_file():
            continue
        key = str(path.resolve())
        if key in seen:
            continue
        seen.add(key)
        unique_paths.append(path)

    all_events: list[dict] = []
    all_members: list[dict] = []
    sources: list[dict] = []
    warnings: list[str] = []
    fallback_year: int | None = None
    for raw_path in unique_paths:
        if raw_path.suffix.lower() == ".json":
            try:
                probe = json.loads(_read_text(raw_path))
                if isinstance(probe, dict):
                    fallback_year = _default_year(probe) or fallback_year
            except (OSError, json.JSONDecodeError):
                pass
            if fallback_year:
                break

    # JSON/HTML first so rendered HTML duplicates are dropped in favour of the raw export.
    def priority(path: Path) -> int:
        suffix = path.suffix.lower()
        name = path.name.lower()
        if suffix == ".json":
            return 0
        if "log" in name or suffix == ".log":
            return 1
        if suffix in {".html", ".htm"}:
            return 2
        if suffix in {".jpg", ".jpeg", ".png", ".tif", ".tiff", ".webp"}:
            return 3
        return 4

    for path in sorted(unique_paths, key=priority):
        suffix = path.suffix.lower()
        text = ""
        if suffix in {".json", ".html", ".htm", ".log", ".txt", ".csv"} or path.stat().st_size <= 2 * 1024 * 1024:
            text = _read_text(path)
        events: list[dict] = []
        members: list[dict] = []
        if text:
            if suffix in {".log"} or "access" in path.name.lower() and "log" in path.name.lower():
                events, members = extract_log(text, f"log:{path.name}")
            else:
                events, members = _decode_json_or_html(path, text, default_year=fallback_year)
                if not events and ("access" in path.name.lower() or re.search(r"^\S+\s+\S+\s+(GET|PUT|POST)\s+", text, re.M)):
                    events, members = extract_log(text, f"log:{path.name}")
        if not events and suffix in {".jpg", ".jpeg", ".png", ".tif", ".tiff", ".webp"}:
            events = _exif_events(path)
        if events or members:
            sources.append({"path": str(path), "events": len(events), "members": len(members)})
            all_events.extend(events)
            all_members.extend(members)

    raw_message_keys = {
        (event.get("utc"), event.get("actor"))
        for event in all_events
        if event.get("kind") == "message"
        and not (event.get("metadata") or {}).get("rendered")
    }
    all_events = [
        event for event in all_events
        if not (
            (event.get("metadata") or {}).get("rendered")
            and (event.get("utc"), event.get("actor")) in raw_message_keys
        )
    ]
    deduped: list[dict] = []
    seen_events: set[tuple] = set()
    for event in all_events:
        key = (
            event.get("kind"), event.get("utc"), event.get("actor"),
            event.get("text", "")[:120], event.get("metadata", {}).get("deleted"),
        )
        if key in seen_events:
            continue
        seen_events.add(key)
        deduped.append(event)
    deduped.sort(key=lambda item: (item.get("utc", ""), item.get("kind", "")))
    if len(deduped) > max_events:
        warnings.append(f"timeline truncated to {max_events} events")
        deduped = deduped[:max_events]
    if not deduped:
        warnings.append("no timestamped events found")

    identity_graph = build_identities(all_members, deduped)
    ranking = rank_leak_candidates(deduped, identity_graph)
    return {
        "events": deduped,
        "event_count": len(deduped),
        "sources": sources,
        "members": all_members,
        "identities": identity_graph["identities"],
        "uid_index": identity_graph["uid_index"],
        "ip_index": identity_graph["ip_index"],
        "user_agent_index": identity_graph["user_agent_index"],
        "suspects": ranking["suspects"],
        "leak_events": ranking["leak_events"],
        "likely_leaker": ranking["likely_leaker"],
        "likely_event_time": ranking["likely_event_time"],
        "primary_event": ranking["primary_event"],
        "warnings": warnings,
    }


def build_identities(members: list[dict], events: list[dict]) -> dict:
    identities: dict[str, dict] = {}
    uid_to_handle: dict[str, str] = {}

    def ensure(handle: str) -> dict:
        handle = (handle or "").lstrip("@").strip()
        if not handle:
            handle = "unknown"
        item = identities.setdefault(handle, {
            "handle": handle, "uids": set(), "ips": set(), "user_agents": set(),
            "files": set(), "roles": set(), "locations": set(), "timezones": set(),
            "message_count": 0, "first_seen": "", "last_seen": "", "links": set(),
        })
        return item

    for member in members:
        item = ensure(member["handle"])
        if member.get("uid"):
            item["uids"].add(member["uid"])
            uid_to_handle[member["uid"]] = member["handle"]
        if member.get("tz"):
            item["timezones"].add(member["tz"])
        if member.get("loc"):
            item["locations"].add(member["loc"])
        if member.get("role"):
            item["roles"].add(member["role"])
        item["links"].add("member_export")

    for event in events:
        actor = (event.get("actor") or "").lstrip("@").strip()
        metadata = event.get("metadata") or {}
        if event["kind"] in {"message", "edit", "deleted_shadow"}:
            item = ensure(actor)
            item["message_count"] += 1
            if not item["first_seen"] or event["utc"] < item["first_seen"]:
                item["first_seen"] = event["utc"]
            if not item["last_seen"] or event["utc"] > item["last_seen"]:
                item["last_seen"] = event["utc"]
            item["links"].add(event["kind"])
        elif event["kind"] == "http":
            uid = str(metadata.get("uid") or "")
            ip = str(metadata.get("client_ip") or "")
            ua = str(metadata.get("user_agent") or "")
            handle = uid_to_handle.get(uid)
            if not handle and actor:
                handle = actor
            if not handle:
                handle = f"uid:{uid}" if uid else (f"ip:{ip}" if ip else "unknown")
            item = ensure(handle)
            if uid:
                item["uids"].add(uid)
                uid_to_handle.setdefault(uid, handle)
            if ip:
                item["ips"].add(ip)
            if ua:
                item["user_agents"].add(ua)
            item["links"].add("http")
            if metadata.get("path"):
                item["files"].add(str(metadata["path"]))
        elif event["kind"] == "exif":
            item = ensure(actor)
            if metadata.get("file"):
                item["files"].add(str(metadata["file"]))
            if metadata.get("software"):
                item["user_agents"].add(str(metadata["software"]))
            item["links"].add("exif")

    # Attribute unauthenticated HTTP rows by shared IP/UA when unambiguous.
    for event in events:
        if event["kind"] != "http":
            continue
        metadata = event.get("metadata") or {}
        if metadata.get("uid"):
            continue
        ip = str(metadata.get("client_ip") or "")
        ua = str(metadata.get("user_agent") or "")
        candidates = [
            item["handle"] for item in identities.values()
            if (ip and ip in item["ips"]) or (ua and ua in item["user_agents"])
        ]
        candidates = sorted(set(candidates))
        if len(candidates) == 1:
            item = identities[candidates[0]]
            item["links"].add("http_by_ip_or_ua")
            if ip:
                item["ips"].add(ip)
            if ua:
                item["user_agents"].add(ua)

    # Drop synthetic ip:/uid: identities once a real handle owns the same IP/UA.
    real_ips: set[str] = set()
    real_uas: set[str] = set()
    for item in identities.values():
        if not item["handle"].startswith(("ip:", "uid:")):
            real_ips |= item["ips"]
            real_uas |= item["user_agents"]
    for key, item in list(identities.items()):
        if item["handle"].startswith(("ip:", "uid:")) and item["ips"] <= real_ips and item["user_agents"] <= real_uas:
            del identities[key]

    uid_index: dict[str, list[str]] = {}
    ip_index: dict[str, list[str]] = {}
    ua_index: dict[str, list[str]] = {}
    output = []
    for item in identities.values():
        handles = item["handle"]
        for uid in item["uids"]:
            uid_index.setdefault(uid, []).append(handles)
        for ip in item["ips"]:
            ip_index.setdefault(ip, []).append(handles)
        for ua in item["user_agents"]:
            ua_index.setdefault(ua, []).append(handles)
        output.append({
            "handle": item["handle"],
            "uids": sorted(item["uids"]),
            "ips": sorted(item["ips"]),
            "user_agents": sorted(item["user_agents"]),
            "files": sorted(item["files"]),
            "roles": sorted(item["roles"]),
            "locations": sorted(item["locations"]),
            "timezones": sorted(item["timezones"]),
            "message_count": item["message_count"],
            "first_seen": item["first_seen"],
            "last_seen": item["last_seen"],
            "links": sorted(item["links"]),
        })
    output.sort(key=lambda item: (-len(item["links"]), -item["message_count"], item["handle"]))
    return {
        "identities": output,
        "uid_index": {key: sorted(set(value)) for key, value in uid_index.items()},
        "ip_index": {key: sorted(set(value)) for key, value in ip_index.items()},
        "user_agent_index": {key: sorted(set(value)) for key, value in ua_index.items()},
    }


def _parse_event_dt(event: dict) -> datetime | None:
    try:
        return datetime.strptime(event.get("utc", ""), "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    except ValueError:
        return None


def rank_leak_candidates(events: list[dict], graph: dict) -> dict:
    leak_events: list[dict] = []
    for event in events:
        metadata = event.get("metadata") or {}
        if event["kind"] == "http":
            path = str(metadata.get("path") or "")
            method = str(metadata.get("method") or "")
            size = int(metadata.get("bytes") or 0)
            if (
                method in {"PUT", "POST", "PATCH"}
                or any(term in path.lower() for term in LEAK_PATH_TERMS)
            ):
                leak_events.append(event)
        elif event["kind"] in {"message", "edit", "deleted_shadow"}:
            text = event.get("text", "").lower()
            if any(term in text for term in INCRIMINATING_TERMS):
                leak_events.append(event)

    primary = None
    http_leaks = [item for item in leak_events if item["kind"] == "http"]
    if http_leaks:
        primary = max(
            http_leaks,
            key=lambda item: (
                str((item.get("metadata") or {}).get("method") or "") in {"PUT", "POST", "PATCH"},
                int((item.get("metadata") or {}).get("bytes") or 0),
                sum(term in str((item.get("metadata") or {}).get("path") or "").lower() for term in LEAK_PATH_TERMS),
            ),
        )
    elif leak_events:
        primary = max(leak_events, key=lambda item: item.get("utc", ""))

    if not primary:
        return {
            "leak_events": [], "suspects": [], "likely_leaker": "",
            "likely_event_time": "", "primary_event": None,
        }

    metadata = primary.get("metadata") or {}
    primary_uid = str(metadata.get("uid") or "")
    primary_ip = str(metadata.get("client_ip") or "")
    primary_ua = str(metadata.get("user_agent") or "")
    path = str(metadata.get("path") or "")
    path_uid = ""
    match = re.search(r"/u/([0-9a-fA-F]+)/", path)
    if match:
        path_uid = match.group(1)
    primary_dt = _parse_event_dt(primary)

    identities = graph.get("identities", [])
    suspects: list[dict] = []
    for identity in identities:
        handle = identity["handle"]
        score = 0.0
        evidence: list[dict] = []
        if primary_uid and primary_uid in identity.get("uids", []):
            score += 6
            evidence.append({"signal": "authenticated_uid_match", "value": primary_uid})
        if path_uid and path_uid in identity.get("uids", []):
            score += 2
            evidence.append({"signal": "path_owner_uid_match", "value": path_uid})
        if primary_ip and primary_ip in identity.get("ips", []):
            score += 4
            evidence.append({"signal": "client_ip_match", "value": primary_ip})
        if primary_ua and primary_ua in identity.get("user_agents", []):
            score += 3
            evidence.append({"signal": "user_agent_match", "value": primary_ua})

        near_messages = []
        incriminating = []
        for event in events:
            if event["kind"] not in {"message", "edit", "deleted_shadow"}:
                continue
            if (event.get("actor") or "").lstrip("@") != handle.lstrip("@"):
                continue
            event_dt = _parse_event_dt(event)
            if primary_dt and event_dt:
                delta = abs((event_dt - primary_dt).total_seconds())
            else:
                delta = 10**9
            if delta <= 900:
                near_messages.append(event)
                if any(term in event.get("text", "").lower() for term in INCRIMINATING_TERMS):
                    incriminating.append(event)
        if near_messages:
            score += min(4, len(near_messages))
            evidence.append({"signal": "messages_near_event", "count": len(near_messages)})
        if incriminating:
            score += 5
            evidence.append({
                "signal": "incriminating_message",
                "text": incriminating[-1].get("text", "")[:300],
                "kind": incriminating[-1].get("kind"),
            })
        if any(item.get("kind") in {"edit", "deleted_shadow"} for item in incriminating):
            score += 2
            evidence.append({"signal": "edited_or_deleted_incriminating_message"})
        if identity.get("message_count") == 0 and score == 0:
            score -= 1
        if score <= 0:
            continue
        suspects.append({
            "handle": handle,
            "score": round(score, 2),
            "confidence": round(min(0.98, 0.35 + score / 25), 3),
            "evidence": evidence,
            "uids": identity.get("uids", []),
            "ips": identity.get("ips", []),
            "user_agents": identity.get("user_agents", []),
        })

    suspects.sort(key=lambda item: (-item["score"], item["handle"]))
    likely = suspects[0]["handle"] if suspects else ""
    return {
        "leak_events": leak_events[:50],
        "suspects": suspects[:20],
        "likely_leaker": likely,
        "likely_event_time": primary.get("utc", ""),
        "primary_event": primary,
    }
