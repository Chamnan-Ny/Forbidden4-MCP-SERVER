"""Artifact-chain techniques: layered crypto oracles, OSINT clue assembly, and office KDF pipelines."""

from __future__ import annotations

import base64
import binascii
import hashlib
import io
import json
import re
import shutil
import struct
import subprocess
import uuid
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from ..flags import compile_flag_regexes, flag_prefix_from_regex, find_flags
from .base import TechniqueContext, register, text_sources


# --------------------------------------------------------------------------- #
# Layered crypto oracle JSON (close-prime RSA + Wiener + LFSR + subset sum + AES)
# --------------------------------------------------------------------------- #


@register(
    id="reverse.crypto_chain_oracle",
    title="Layered RSA/LFSR/subset-sum/AES oracle inversion",
    categories=["reverse", "crypto", "misc"],
    priority=97,
    cost=3,
    description=(
        "Detect structured multi-phase crypto output (Fermat RSA, Wiener small "
        "private exponent, Berlekamp-Massey LFSR prediction, MITM subset-sum, "
        "SHA-256 KDF + AES-CBC) and invert the full chain."
    ),
)
def reverse_crypto_chain_oracle(ctx: TechniqueContext):
    from ..multistage_crypto import decrypt_multistage_payload, extract_multistage_payload

    reports: list[dict[str, Any]] = []
    candidates: list[dict] = []
    for attachment in ctx.all_files():
        path = ctx.attachment_path(attachment)
        if not path.is_file() or path.stat().st_size > 8 * 1024 * 1024:
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        if "phase_omega" not in text or "phase_sigma" not in text:
            continue
        payload = extract_multistage_payload(text)
        if not payload:
            continue
        try:
            result = decrypt_multistage_payload(payload)
        except Exception as exc:  # noqa: BLE001
            reports.append({
                "file": attachment["name"],
                "error": f"{type(exc).__name__}: {exc}"[:300],
            })
            continue
        for item in result.get("plaintexts", []):
            plaintext = str(item.get("plaintext") or "")
            source = f"multistage-crypto:{attachment['name']}:iv={item.get('iv_eigenvalue')}"
            found = ctx.scan_text(plaintext, source)
            candidates.extend(found)
            reports.append({
                "file": attachment["name"],
                "status": "decrypted",
                "iv_eigenvalue": item.get("iv_eigenvalue"),
                "subset_mask": item.get("subset_mask"),
                "plaintext_preview": plaintext[:240],
                "candidates": len(found),
                "fermat": result.get("fermat"),
                "wiener": result.get("wiener"),
                "lfsr": result.get("lfsr"),
                "subset_sum": result.get("subset_sum"),
            })
        if not result.get("plaintexts"):
            reports.append({"file": attachment["name"], "status": "no_valid_plaintext"})
    unique = {item["value"]: item for item in candidates}
    return ctx.result(
        "reverse.crypto_chain_oracle",
        status="ok" if unique else ("no_signal" if not reports else "no_signal"),
        summary=(
            f"Inverted {len(reports)} layered crypto payload(s); {len(unique)} candidate(s)."
            if reports
            else "No layered crypto oracle payload found."
        ),
        output={"payloads": reports[:10]},
        candidates=list(unique.values()),
    )


# --------------------------------------------------------------------------- #
# OSINT artifact clue assembly (text + archive + EXIF + OCR)
# --------------------------------------------------------------------------- #


_MONTHS = {
    "JANUARY": 1, "FEBRUARY": 2, "MARCH": 3, "APRIL": 4, "MAY": 5, "JUNE": 6,
    "JULY": 7, "AUGUST": 8, "SEPTEMBER": 9, "OCTOBER": 10, "NOVEMBER": 11,
    "DECEMBER": 12, "JAN": 1, "FEB": 2, "MAR": 3, "APR": 4, "JUN": 6,
    "JUL": 7, "AUG": 8, "SEP": 9, "SEPT": 9, "OCT": 10, "NOV": 11, "DEC": 12,
}


def _command_text(ctx: TechniqueContext, argv: list[str], *, timeout: float = 60) -> str:
    result = ctx.run_command(argv, timeout=timeout)
    if result.get("returncode") not in (0, None):
        return ""
    return str(result.get("stdout") or "")


def _extract_archives_for_triage(ctx: TechniqueContext, prefix: str) -> list[Path]:
    from ..workspace import safe_extract

    written: list[Path] = []
    root = ctx.workspace / "extracted" / prefix
    root.mkdir(parents=True, exist_ok=True)
    for attachment in ctx.all_files()[:12]:
        path = ctx.attachment_path(attachment)
        if not path.is_file():
            continue
        suffix = path.suffix.lower()
        target = root / re.sub(r"[^A-Za-z0-9_.-]+", "_", path.stem)[:60]
        try:
            if suffix in {".zip", ".tar", ".gz", ".tgz"} or zipfile.is_zipfile(path):
                target.mkdir(parents=True, exist_ok=True)
                written.extend(safe_extract(path, target))
            elif suffix == ".7z" and shutil.which("7z"):
                target.mkdir(parents=True, exist_ok=True)
                result = ctx.run_command(
                    ["7z", "x", "-y", f"-o{target}", str(path)],
                    timeout=90,
                    writable_paths=[target],
                )
                if result.get("returncode") == 0:
                    written.extend(item for item in target.rglob("*") if item.is_file())
        except Exception:  # noqa: BLE001
            continue
    return [path for path in written if path.is_file()]


def _ocr_cli(ctx: TechniqueContext, path: Path, *, psm: int = 3, tsv: bool = False) -> str:
    if not shutil.which("tesseract"):
        return ""
    cmd = ["tesseract", str(path), "stdout", "--psm", str(psm)]
    if tsv:
        cmd.append("tsv")
    return _command_text(ctx, cmd, timeout=90)


def _month_bbox_from_tsv(tsv: str) -> tuple[str, tuple[int, int, int, int]] | None:
    lines = [line for line in tsv.splitlines() if line.strip()]
    if not lines:
        return None
    header = lines[0].split("\t")
    try:
        left_idx = header.index("left")
        top_idx = header.index("top")
        width_idx = header.index("width")
        height_idx = header.index("height")
        text_idx = header.index("text")
    except ValueError:
        return None
    for line in lines[1:]:
        cells = line.split("\t")
        if len(cells) <= max(left_idx, top_idx, width_idx, height_idx, text_idx):
            continue
        word = cells[text_idx].strip().upper()
        if word in _MONTHS:
            try:
                box = (
                    int(cells[left_idx]),
                    int(cells[top_idx]),
                    int(cells[width_idx]),
                    int(cells[height_idx]),
                )
            except ValueError:
                continue
            return word, box
    return None


def _ocr_day_candidates(text: str) -> list[int]:
    found: list[int] = []
    for pattern in (
        r"(\d{1,2})\s*[\)\]\}]",
        r"[\(\[]\s*(\d{1,2})\s*[\)\]]",
        r"\b(\d{1,2})\s*[\)\]]",
    ):
        for value in re.findall(pattern, text):
            day = int(value)
            if 1 <= day <= 31 and day not in found:
                found.append(day)
    return found


def _ocr_red_circled_day(
    ctx: TechniqueContext, image: Any, box: tuple[int, int, int, int]
) -> int | None:
    try:
        import numpy as np
        from PIL import Image

        arr = np.array(image)
        r, g, b = arr[:, :, 0].astype(int), arr[:, :, 1].astype(int), arr[:, :, 2].astype(int)
        red = (r > 130) & (r > g * 1.25) & (r > b * 1.25)
        x0, y0, x1, y1 = box
        mask = np.zeros_like(red)
        mask[max(0, y0 - 250):min(arr.shape[0], y1 + 250), max(0, x0 - 150):min(arr.shape[1], x1 + 150)] = red[
            max(0, y0 - 250):min(arr.shape[0], y1 + 250), max(0, x0 - 150):min(arr.shape[1], x1 + 150)
        ]
        ys, xs = np.where(mask)
        if len(xs) < 5:
            return None
        points = set(zip(xs.tolist(), ys.tolist()))
        components: list[list[tuple[int, int]]] = []
        seen_points: set[tuple[int, int]] = set()
        for point in points:
            if point in seen_points:
                continue
            queue = [point]
            seen_points.add(point)
            component: list[tuple[int, int]] = []
            while queue:
                cx, cy = queue.pop()
                component.append((cx, cy))
                for dx in range(-4, 5):
                    for dy in range(-4, 5):
                        neighbor = (cx + dx, cy + dy)
                        if neighbor in points and neighbor not in seen_points:
                            seen_points.add(neighbor)
                            queue.append(neighbor)
            components.append(component)
        best: tuple[int, np.ndarray, np.ndarray] | None = None
        for component in components:
            if not (20 <= len(component) <= 800):
                continue
            cxs = np.array([item[0] for item in component])
            cys = np.array([item[1] for item in component])
            width = int(cxs.max() - cxs.min())
            height = int(cys.max() - cys.min())
            if 8 <= width <= 60 and 8 <= height <= 60:
                if best is None or len(component) > best[0]:
                    best = (len(component), cxs, cys)
        if best is None:
            return None
        _count, cxs, cys = best
        bx0, by0 = max(0, int(cxs.min()) - 2), max(0, int(cys.min()) - 2)
        bx1, by1 = min(arr.shape[1], int(cxs.max()) + 3), min(arr.shape[0], int(cys.max()) + 3)
        sub = arr[by0:by1, bx0:bx1].copy()
        sub_mask = mask[by0:by1, bx0:bx1]
        sub[sub_mask] = [255, 255, 255]
        gray = sub.mean(axis=2)
        bw = np.where(gray < 180, 0, 255).astype("uint8")
        ocr_dir = ctx.workspace / "extracted" / "ocr"
        ocr_dir.mkdir(parents=True, exist_ok=True)
        digit_path = ocr_dir / "calendar-circled-day.png"
        Image.fromarray(bw).resize(((bx1 - bx0) * 10, (by1 - by0) * 10)).save(digit_path)
        for psm in (10, 8, 13, 6):
            text = _ocr_cli(ctx, digit_path, psm=psm)
            for match in re.finditer(r"(\d{1,2})\s*[\)\]\}]", text):
                day = int(match.group(1))
                if 1 <= day <= 31:
                    return day
            for value in re.findall(r"\d{1,2}", text):
                day = int(value)
                if 10 <= day <= 31:
                    return day
    except Exception:  # noqa: BLE001
        return None
    return None


def _ocr_calendar(ctx: TechniqueContext, image_path: Path) -> dict[str, Any]:
    """OCR the calendar region and return month/day plus raw text snippets."""
    from PIL import Image

    try:
        with Image.open(image_path) as opened:
            image = opened.convert("RGB")
    except Exception as exc:  # noqa: BLE001
        return {"error": str(exc)[:200]}
    texts: list[str] = []
    psm3 = _ocr_cli(ctx, image_path, psm=3)
    texts.append(psm3)
    month = ""
    for name in _MONTHS:
        if re.search(rf"\b{name}\b", psm3.upper()):
            month = name
            break
    bbox_info = _month_bbox_from_tsv(_ocr_cli(ctx, image_path, psm=3, tsv=True)) if month else None
    month_name = bbox_info[0] if bbox_info else month
    crop_box: tuple[int, int, int, int] | None = None
    if bbox_info:
        _name, (x, y, _w, _h) = bbox_info
        crop_box = (
            max(0, x - 70),
            max(0, y - 20),
            min(image.width, x + 330),
            min(image.height, y + 290),
        )
    elif month:
        crop_box = (
            int(image.width * 0.15), int(image.height * 0.30),
            int(image.width * 0.75), int(image.height * 0.95),
        )
    ocr_dir = ctx.workspace / "extracted" / "ocr"
    ocr_dir.mkdir(parents=True, exist_ok=True)
    day_votes: dict[int, int] = {}
    circled_day: int | None = None
    if crop_box:
        circled_day = _ocr_red_circled_day(ctx, image, crop_box)
        region = image.crop(crop_box)
        for scale, psm in ((3, 6), (4, 6), (4, 4)):
            enlarged = region.resize((region.width * scale, region.height * scale))
            crop_path = ocr_dir / f"calendar-{crop_box[0]}-{crop_box[1]}-{scale}.png"
            enlarged.save(crop_path)
            text = _ocr_cli(ctx, crop_path, psm=psm)
            if not text:
                continue
            if not month:
                for name in _MONTHS:
                    if re.search(rf"\b{name}\b", text.upper()):
                        month = name
                        break
            texts.append(text)
            for day in _ocr_day_candidates(text):
                day_votes[day] = day_votes.get(day, 0) + 1
            if circled_day is not None and day_votes.get(circled_day, 0) >= 1:
                break
    days = sorted(day_votes, key=lambda item: (-day_votes[item], item))
    if circled_day is not None:
        day_chosen = circled_day
    elif days:
        day_chosen = days[0]
    else:
        day_chosen = None
    return {
        "month": month_name if month_name in _MONTHS else (month if month in _MONTHS else ""),
        "day": day_chosen,
        "day_candidates": ([day_chosen] if day_chosen and day_chosen not in days else days)[:6],
        "day_votes": day_votes,
        "texts": [text[:3000] for text in texts if text][:6],
    }


def _collect_extracted_texts(ctx: TechniqueContext, files: list[Path]) -> list[tuple[str, str]]:
    records: list[tuple[str, str]] = []
    for source, text in text_sources(ctx)[:8]:
        if source == "description":
            continue
        sample = text[:4000]
        control = sum(
            1 for char in sample
            if (ord(char) < 32 and char not in "\r\n\t") or 127 <= ord(char) <= 159
        )
        if sample and control / len(sample) > 0.12:
            continue
        records.append((source, text))
    for path in files[:100]:
        suffix = path.suffix.lower()
        if suffix in {".txt", ".md", ".csv", ".log", ".json", ".html", ".htm", ".xml", ".yml", ".yaml"}:
            try:
                records.append((str(path.name), path.read_text(encoding="utf-8", errors="replace")[:1_000_000]))
            except OSError:
                continue
    return records


def _parse_vendor_table(texts: list[tuple[str, str]]) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    header: dict[str, int] | None = None
    for _source, text in texts:
        for line in text.splitlines():
            if line.count("|") < 3:
                continue
            cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
            lowered = [cell.lower() for cell in cells]
            if any("vendor" in cell or "supplier" in cell for cell in lowered) and any(
                "id" in cell or "code" in cell for cell in lowered
            ):
                header = {}
                for index, cell in enumerate(lowered):
                    if "status" in cell or "state" in cell:
                        header.setdefault("status", index)
                    elif "id" in cell or "code" in cell:
                        header.setdefault("id", index)
                    elif "zone" in cell or "area" in cell or "region" in cell:
                        header.setdefault("zone", index)
                    elif "vendor" in cell or "supplier" in cell or "name" in cell:
                        header.setdefault("name", index)
                continue
            if header and len(cells) >= len(header):
                row = {key: cells[index] for key, index in header.items() if index < len(cells)}
                if row.get("id"):
                    rows.append(row)
    return rows


@register(
    id="osint.artifact_clue_assembly",
    title="Cross-artifact clue extraction and flag assembly",
    categories=["osint", "forensics", "all"],
    priority=95,
    cost=2,
    description=(
        "Extract aliases, EXIF comments/GPS, OCR calendars/signage, and leaked "
        "registry rows from archives, then assemble the structured flag."
    ),
)
def osint_artifact_clue_assembly(ctx: TechniqueContext):
    from .. import geolocation as geo

    prefix = flag_prefix_from_regex(ctx.flag_regex)
    patterns = compile_flag_regexes(ctx.flag_regex, ctx.extra_flag_patterns)
    extracted_files = _extract_archives_for_triage(ctx, "osint-triage")
    texts = _collect_extracted_texts(ctx, extracted_files)
    report: dict[str, Any] = {
        "prefix": prefix,
        "sources": [source for source, _ in texts][:30],
        "extracted_files": [str(path.name) for path in extracted_files][:30],
    }
    candidates: list[dict] = []
    locale_values: list[dict[str, Any]] = []
    alias_values: list[str] = []
    zone_values: list[str] = []
    for _source, text in texts:
        for match in re.finditer(
            r"(?im)^\s*(?:posted\s+by|author|alias|handle|username|user)\s*[:\-]\s*([A-Za-z0-9_.-]{3,40})",
            text,
        ):
            alias = match.group(1).strip(".,;:")
            if alias and alias.lower() not in {"unknown", "admin", "moderator"} and alias not in alias_values:
                alias_values.append(alias)
        for match in re.finditer(r"\bZONE\s*[:=]\s*([A-Za-z0-9_-]{2,16})", text, re.I):
            zone = match.group(1)
            if zone not in zone_values:
                zone_values.append(zone)

    image_paths: list[Path] = []
    for attachment in ctx.all_files():
        path = ctx.attachment_path(attachment)
        if path.is_file() and path.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".tif", ".tiff"}:
            image_paths.append(path)
    for path in extracted_files:
        if path.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".tif", ".tiff"}:
            image_paths.append(path)

    for image_path in image_paths[:4]:
        try:
            exif = geo.exif_report(image_path)
        except Exception as exc:  # noqa: BLE001
            exif = {"error": f"{type(exc).__name__}: {exc}"}
        decoded = str(exif.get("user_comment_decoded") or "")
        for match in re.finditer(r"\bZONE\s*[:=]\s*([A-Za-z0-9_-]{2,16})", decoded, re.I):
            zone = match.group(1)
            if zone not in zone_values:
                zone_values.append(zone)
        calendar = _ocr_calendar(ctx, image_path) if shutil.which("tesseract") else {}
        ocr_blob = "\n".join(calendar.get("texts") or [])
        for match in re.finditer(r"\bZONE\s*[:=]\s*([A-Za-z0-9_-]{2,16})", ocr_blob, re.I):
            zone = match.group(1)
            if zone not in zone_values:
                zone_values.append(zone)
        if calendar.get("month") or calendar.get("day"):
            locale_values.append({
                "image": image_path.name,
                "month": calendar.get("month"),
                "day": calendar.get("day"),
                "day_candidates": calendar.get("day_candidates"),
            })
        report.setdefault("images", []).append({
            "image": image_path.name,
            "gps": exif.get("gps"),
            "user_comment": exif.get("user_comment"),
            "user_comment_decoded": decoded,
            "calendar": calendar,
        })

    rows = _parse_vendor_table(texts)
    sign_text = ""
    # Include all calendar OCR snippets for vendor-name matching.
    for entry in report.get("images", []):
        for text in (entry.get("calendar") or {}).get("texts") or []:
            sign_text += " " + str(text).upper()
    best_row: dict[str, str] = {}
    best_score = -1
    for row in rows:
        score = 0
        row_zone = str(row.get("zone", ""))
        status = str(row.get("status", "")).lower()
        name = str(row.get("name", "")).upper()
        if any(zone.upper() == row_zone.upper() for zone in zone_values):
            score += 6
        if any(word in status for word in ("flagged", "unlicensed", "revoked", "terminated")):
            score += 5
        elif "suspend" in status:
            score += 2
        words = [word for word in re.split(r"[^A-Z0-9]+", name) if len(word) >= 4]
        if words and all(word in sign_text for word in words[:4]):
            score += 4
        if score > best_score:
            best_score, best_row = score, row
    vendor_id = ""
    if best_row:
        vendor_id = str(
            best_row.get("id")
            or next((value for value in best_row.values() if re.match(r"^[A-Z]{2,}-\d+$", value)), "")
        )
    alias = alias_values[0] if alias_values else ""
    calendar = locale_values[0] if locale_values else {}
    month = str(calendar.get("month") or "")
    day = calendar.get("day")
    now = datetime.now(timezone.utc)
    year = now.year
    if month in _MONTHS and day:
        month_number = _MONTHS[month]
        if (month_number, int(day)) > (now.month, now.day):
            year -= 1
    date_text = (
        f"{int(day):02d}-{_MONTHS[month]:02d}-{year}"
        if month in _MONTHS and isinstance(day, int)
        else ""
    )
    report["clues"] = {
        "alias": alias,
        "aliases": alias_values[:5],
        "zone": zone_values[0] if zone_values else "",
        "zones": zone_values[:5],
        "vendor_id": vendor_id,
        "vendor_row": best_row,
        "month": month,
        "day": day,
        "date": date_text,
        "year": year,
    }
    if prefix and vendor_id and date_text and alias:
        value = f"{prefix}{{{vendor_id}_{date_text}_{alias}}}"
        if any(pattern.fullmatch(value) for pattern in patterns):
            found = ctx.scan_text(value, f"osint:artifact_clue_assembly:{alias}")
            candidates.extend(found)
            ctx.add_finding(
                "artifact_clue_assembly",
                value[:200],
                "osint.artifact_clue_assembly",
                confidence=0.9,
                metadata=report["clues"],
            )
    unique = {item["value"]: item for item in candidates}
    return ctx.result(
        "osint.artifact_clue_assembly",
        status="ok" if unique else "no_signal",
        summary=(
            f"Assembled {len(unique)} cross-artifact candidate(s) "
            f"(alias={alias or '-'}, vendor={vendor_id or '-'}, date={date_text or '-'})."
            if unique
            else f"Collected OSINT clues from {len(texts)} text source(s); incomplete assembly."
        ),
        output={"report": report},
        candidates=list(unique.values()),
    )


# --------------------------------------------------------------------------- #
# OOXML + email + LNK KDF/AEAD pipeline
# --------------------------------------------------------------------------- #


def _extract_msg_text(path: Path) -> str:
    parts: list[str] = []
    try:
        import olefile  # type: ignore

        with olefile.OleFileIO(str(path)) as ole:
            for entry in ole.listdir():
                try:
                    data = ole.openstream(entry).read()
                except Exception:  # noqa: BLE001
                    continue
                for encoding in ("utf-16le", "latin-1"):
                    try:
                        text = data.decode(encoding, errors="ignore")
                    except Exception:  # noqa: BLE001
                        continue
                    if sum(char.isprintable() for char in text) / max(1, len(text)) > 0.85:
                        parts.append(text)
    except Exception:  # noqa: BLE001
        pass
    if not parts:
        raw = path.read_bytes()
        for encoding in ("utf-16le", "latin-1"):
            try:
                parts.append(raw.decode(encoding, errors="ignore"))
            except Exception:  # noqa: BLE001
                pass
    return "\n".join(parts)


def _extract_lnk_guids(path: Path) -> dict[str, Any]:
    raw = path.read_bytes()
    info: dict[str, Any] = {"path": "", "machine": "", "guids": []}
    try:
        import pylnk3  # type: ignore

        link = pylnk3.Lnk(str(path))
        info["path"] = str(getattr(link, "path", "") or "")
        extra = getattr(link, "extra_data", None)
        extra_bytes = b""
        if extra is not None:
            for attr in ("bytes", "data"):
                try:
                    value = getattr(extra, attr)
                except Exception:  # noqa: BLE001
                    value = None
                if callable(value):
                    value = value()
                if isinstance(value, (bytes, bytearray)):
                    extra_bytes = bytes(value)
                    break
            if not extra_bytes:
                try:
                    extra_bytes = bytes(extra)
                except Exception:  # noqa: BLE001
                    extra_bytes = b""
        if extra_bytes:
            raw = extra_bytes
    except Exception:  # noqa: BLE001
        pass
    # Find a printable machine name followed by 4 zero bytes and 16-byte GUIDs.
    for match in re.finditer(rb"[A-Za-z][A-Za-z0-9_-]{3,31}", raw):
        end = match.end()
        if end + 36 > len(raw):
            continue
        padded = raw[end:end + 4]
        if any(padded):
            continue
        window = raw[end + 4:end + 36]
        if len(window) < 32 or len(set(window)) < 12:
            continue
        info["machine"] = match.group(0).decode("latin-1", "ignore")
        for offset in (0, 16):
            guid_bytes = window[offset:offset + 16]
            if len(guid_bytes) != 16 or not any(guid_bytes):
                continue
            forms = {
                str(uuid.UUID(bytes_le=guid_bytes)),
                str(uuid.UUID(bytes=guid_bytes)),
            }
            for form in forms:
                if form not in info["guids"]:
                    info["guids"].append(form)
        break
    if not info["guids"]:
        # Fallback: pylnk3 link_info volume serial / raw 16-byte aligned GUID
        # candidates that look like RFC 4122 version/variant values.
        for offset in range(0, max(0, len(raw) - 16), 4):
            chunk = raw[offset:offset + 16]
            if not any(chunk) or len(set(chunk)) < 10:
                continue
            if (chunk[7] & 0xF0) not in (0x40, 0x50) and (chunk[8] & 0xC0) not in (0x80, 0xC0):
                continue
            for form in (str(uuid.UUID(bytes_le=chunk)), str(uuid.UUID(bytes=chunk))):
                if form not in info["guids"]:
                    info["guids"].append(form)
            if len(info["guids"]) >= 8:
                break
    return info


def _extract_office_macro_and_embeddings(path: Path) -> dict[str, Any]:
    result: dict[str, Any] = {
        "text": "",
        "macro": "",
        "info_strings": [],
        "embeddings": {},
        "sheets": [],
    }
    try:
        with zipfile.ZipFile(path) as archive:
            xml_parts: list[str] = []
            for info in archive.infolist():
                if info.is_dir() or info.file_size > 8 * 1024 * 1024:
                    continue
                name = info.filename
                data = archive.read(info)
                if name.endswith(".xml") and (
                    "worksheets/" in name or "sharedStrings" in name or "workbook" in name
                ):
                    xml_parts.append(data.decode("utf-8", errors="replace"))
                if "embeddings/" in name or "oleObject" in name:
                    result["embeddings"][name] = data
            result["text"] = "\n".join(xml_parts)
    except (OSError, zipfile.BadZipFile):
        return result
    try:
        from oletools.olevba import VBA_Parser  # type: ignore

        parser = VBA_Parser(str(path))
        macros = []
        for _filename, _stream, _vba_filename, code in parser.extract_macros():
            if isinstance(code, bytes):
                code = code.decode("utf-8", errors="ignore")
            macros.append(str(code))
        result["macro"] = "\n".join(macros)
    except Exception:  # noqa: BLE001
        pass
    blob = result["macro"] + "\n" + result["text"]
    info_values: list[str] = []
    for pattern in (
        r'GetAuditContext\s*=\s*"([^"]{4,120})"',
        r'(?im)^[^\n]{0,40}\bInfo\s*=\s*"([^"]{4,120})"',
        r'\bInfo\s*=\s*"([^"]{4,120})"',
    ):
        for value in re.findall(pattern, blob):
            if value not in info_values:
                info_values.append(value)
    # Also collect constant string assignments in macro comments/code.
    for value in re.findall(r'"([A-Z][A-Z0-9_]{7,80})"', result["macro"]):
        if value not in info_values and not value.startswith(("SHA", "HKDF", "AES")):
            info_values.append(value)
    result["info_strings"] = info_values[:20]
    for value in re.findall(r"<t[^>]*>([^<]{2,200})</t>", result["text"]):
        cleaned = value.strip()
        if cleaned and cleaned not in result["sheets"]:
            result["sheets"].append(cleaned)
    return result


def _try_decrypt_embedded(
    blob: bytes,
    *,
    gateways: list[str],
    body_hashes: list[str],
    guids: list[str],
    infos: list[str],
) -> dict[str, Any] | None:
    """Try documented HKDF-SHA256 + AES-256-GCM layouts with bounded variants."""
    try:
        from cryptography.hazmat.primitives import hashes
        from cryptography.hazmat.primitives.ciphers.aead import AESGCM
        from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    except Exception:  # noqa: BLE001
        return None
    if len(blob) < 29:
        return None
    layouts = [
        (blob[:12], blob[12:28], blob[28:]),
        (blob[:12], blob[-16:], blob[12:-16]),
    ]
    if len(blob) >= 32:
        layouts.append((blob[:12], blob[12:28], blob[28:]))

    def decrypt(key: bytes) -> bytes | None:
        for nonce, tag, ciphertext in layouts:
            for data in (ciphertext + tag, tag + ciphertext):
                try:
                    plaintext = AESGCM(key).decrypt(nonce, data, None)
                    if plaintext:
                        return plaintext
                except Exception:  # noqa: BLE001
                    continue
        return None

    seen_keys: set[bytes] = set()
    for gateway in gateways[:4]:
        for body_hash in body_hashes[:4]:
            for guid in guids[:12]:
                for info in infos[:8]:
                    for salt_input in (
                        f"{gateway}:{body_hash}",
                        f"{gateway}|{body_hash}",
                        f"{gateway}{body_hash}",
                    ):
                        salt = hashlib.sha256(salt_input.encode()).digest()
                        for ikm_input in (
                            guid,
                            guid.replace("-", ""),
                            guid.upper(),
                            guid.upper().replace("-", ""),
                        ):
                            ikm = hashlib.sha256(ikm_input.encode()).digest()
                            key = HKDF(
                                algorithm=hashes.SHA256(),
                                length=32,
                                salt=salt,
                                info=str(info).encode(),
                            ).derive(ikm)
                            if key in seen_keys:
                                continue
                            seen_keys.add(key)
                            plaintext = decrypt(key)
                            if plaintext:
                                return {
                                    "key_hex": key.hex(),
                                    "salt_input": salt_input,
                                    "guid": guid,
                                    "info": info,
                                    "plaintext": plaintext,
                                }
    return None


def _json_record_context_scores(
    text: str,
    candidate_values: set[str],
    clue_text: str,
) -> dict[str, dict[str, Any]]:
    """Rank flag candidates inside JSON records by overlap with artifact clues.

    Decrypted packages often contain several flag-shaped authorization codes and
    require selecting the record that matches the workbook/message clues (for
    example an entity name, transaction reference, or amount). Returns the best
    matching record values per candidate so callers can promote only candidates
    supported by independent artifact context.
    """
    try:
        parsed = json.loads(text)
    except Exception:  # noqa: BLE001
        return {}
    lowered_clues = clue_text.lower()
    if not lowered_clues.strip():
        return {}

    def string_values(value: Any) -> list[str]:
        out: list[str] = []
        if isinstance(value, str):
            cleaned = value.strip()
            if len(cleaned) >= 4:
                out.append(cleaned)
        elif isinstance(value, (int, float)) and not isinstance(value, bool):
            number = float(value)
            out.append(f"{number:.2f}")
            if number.is_integer():
                out.append(str(int(number)))
        return out

    best: dict[str, dict[str, Any]] = {}

    def walk(node: Any) -> None:
        if isinstance(node, dict):
            for value in node.values():
                if isinstance(value, str) and value in candidate_values:
                    matches: list[str] = []
                    for key, other in node.items():
                        if other == value:
                            continue
                        for candidate_text in string_values(other):
                            if candidate_text.lower() in lowered_clues:
                                if candidate_text not in matches:
                                    matches.append(candidate_text)
                    current = best.get(value)
                    if current is None or len(matches) > len(current.get("matches", [])):
                        best[value] = {"matches": matches, "score": len(matches)}
            for value in node.values():
                walk(value)
        elif isinstance(node, list):
            for item in node:
                walk(item)

    walk(parsed)
    return {key: value for key, value in best.items() if value.get("matches")}


@register(
    id="forensics.ooxml_kdf_pipeline",
    title="OOXML/email/LNK clue extraction and HKDF-GCM decrypt",
    categories=["forensics", "misc", "crypto"],
    priority=94,
    cost=3,
    description=(
        "Triage archives containing Office macros, .msg headers, and .lnk "
        "tracker GUIDs; derive HKDF-SHA256 keys from artifact clues and decrypt "
        "embedded AES-GCM payloads."
    ),
)
def forensics_ooxml_kdf_pipeline(ctx: TechniqueContext):
    extracted = _extract_archives_for_triage(ctx, "office-triage")
    candidates_files: list[Path] = []
    for attachment in ctx.all_files():
        path = ctx.attachment_path(attachment)
        if path.is_file():
            candidates_files.append(path)
    for root in (ctx.workspace / "extracted",):
        if root.is_dir():
            for item in list(root.rglob("*"))[:300]:
                if item.is_file() and item.suffix.lower() in {
                    ".xlsm", ".xlsx", ".docm", ".docx", ".msg", ".lnk", ".bin",
                }:
                    candidates_files.append(item)
    candidates_files.extend(
        path for path in extracted
        if path.suffix.lower() in {".xlsm", ".xlsx", ".docm", ".docx", ".msg", ".lnk", ".bin"}
    )
    seen: set[str] = set()
    unique_files: list[Path] = []
    for path in candidates_files:
        key = str(path.resolve()) if path.exists() else str(path)
        if key not in seen:
            seen.add(key)
            unique_files.append(path)

    gateways: list[str] = []
    body_hashes: list[str] = []
    guids: list[str] = []
    infos: list[str] = []
    embeddings: list[tuple[str, bytes]] = []
    reports: list[dict[str, Any]] = []
    clue_text_parts: list[str] = []
    for path in unique_files[:30]:
        suffix = path.suffix.lower()
        if suffix == ".msg":
            text = _extract_msg_text(path)
            clue_text_parts.append(text)
            found_gateways = re.findall(
                r"(?im)^X-[A-Za-z0-9-]*Gateway-ID:\s*([A-Za-z0-9._-]{3,80})", text
            )
            if not found_gateways:
                found_gateways = re.findall(
                    r"(?i)\b(?:Gateway[_-]?ID|X-[A-Za-z0-9-]*Gateway-ID)\s*[:=]\s*([A-Za-z0-9._-]{3,80})",
                    text,
                )
            found_hashes = re.findall(r"(?i)\bbh=([A-Za-z0-9+/=]{8,128})", text)
            for value in found_gateways:
                if value not in gateways:
                    gateways.append(value)
            for value in found_hashes:
                if value not in body_hashes:
                    body_hashes.append(value)
            reports.append({
                "file": path.name, "kind": "msg",
                "gateways": found_gateways[:5], "body_hashes": found_hashes[:5],
                "text_preview": text[:1200],
            })
        elif suffix == ".lnk":
            lnk = _extract_lnk_guids(path)
            for value in lnk.get("guids", []):
                if value not in guids:
                    guids.append(value)
            reports.append({"file": path.name, "kind": "lnk", **lnk})
        elif suffix in {".xlsm", ".xlsx", ".docm", ".docx"}:
            office = _extract_office_macro_and_embeddings(path)
            clue_text_parts.extend([
                office.get("text", ""),
                office.get("macro", ""),
                "\n".join(office.get("sheets", [])),
            ])
            for value in office.get("info_strings", []):
                if value not in infos:
                    infos.append(value)
            for name, data in office.get("embeddings", {}).items():
                embeddings.append((f"{path.name}:{name}", data))
            reports.append({
                "file": path.name,
                "kind": "office",
                "macro_length": len(office.get("macro", "")),
                "embeddings": {name: len(data) for name, data in office.get("embeddings", {}).items()},
                "info_strings": office.get("info_strings", [])[:10],
                "sheet_values": office.get("sheets", [])[:40],
                "recipe_hints": [
                    word for word in ("HKDF", "AES-GCM", "Gateway_ID", "DKIM_Body_Hash", "Droid_GUID")
                    if word.lower() in (office.get("macro", "") + office.get("text", "")).lower()
                ],
            })

    # Expand body hash prefixes/representations. Challenge generators sometimes
    # truncate the DKIM body hash to an arbitrary byte-aligned or even odd length
    # (for example the first 7 bytes = 14 hex chars), so probe common prefix
    # lengths rather than only 8/16/32-byte boundaries.
    hash_variants: list[str] = []
    for value in body_hashes:
        lengths = [16, 14, 12, 10, 8, 18, 20, 22, 24, 28, 32, 40, 48, 64, len(value)]
        for length in lengths:
            if 0 < length <= len(value):
                variant = value[:length]
                if variant not in hash_variants:
                    hash_variants.append(variant)
        if value not in hash_variants:
            hash_variants.append(value)
    clue_text = "\n".join(clue_text_parts)
    decrypted: list[dict[str, Any]] = []
    decrypted_candidates: list[dict] = []
    for name, blob in embeddings[:10]:
        result = _try_decrypt_embedded(
            blob,
            gateways=gateways,
            body_hashes=hash_variants[:20],
            guids=guids,
            infos=infos,
        )
        if not result:
            continue
        plaintext = result.get("plaintext") or b""
        text = plaintext.decode("utf-8", errors="replace")
        source_name = name.replace(":", "!")
        found = ctx.scan_text(text, f"ooxml-kdf:{source_name}")
        decrypted_candidates.extend(found)
        context_scores = _json_record_context_scores(
            text,
            {item["value"] for item in found},
            clue_text,
        )
        if context_scores:
            ranked = sorted(
                context_scores.items(),
                key=lambda pair: len(pair[1].get("matches", [])),
                reverse=True,
            )
            top_score = len(ranked[0][1].get("matches", []))
            leaders = [
                value for value, info in ranked
                if len(info.get("matches", [])) == top_score
            ]
            if len(leaders) == 1:
                winner = leaders[0]
                matches = context_scores[winner].get("matches", [])
                ctx.add_candidate(
                    winner,
                    source=f"ooxml-kdf:{source_name}",
                    method="ooxml-context-match",
                    confidence=0.94,
                    evidence=[{
                        "source": source_name,
                        "method": "json-record-context-match",
                        "matched_values": matches[:10],
                    }],
                )
                for item in found:
                    if item["value"] == winner:
                        item["confidence"] = max(float(item.get("confidence", 0.8)), 0.94)
                        item["method"] = "ooxml-context-match"
        decrypted.append({
            "embedding": name,
            "key_hex": result.get("key_hex"),
            "guid": result.get("guid"),
            "info": result.get("info"),
            "plaintext_preview": text[:1200],
            "candidates": len(found),
            "context_ranked": {
                key: value.get("matches", []) for key, value in context_scores.items()
            },
        })
        ctx.add_finding(
            "ooxml_kdf_decrypted",
            source_name,
            "forensics.ooxml_kdf_pipeline",
            confidence=0.9,
            metadata={"keys": result.get("key_hex", "")[:16], "preview": text[:500]},
        )
    unique = {item["value"]: item for item in decrypted_candidates}
    ranked_candidates = sorted(
        unique.values(),
        key=lambda item: float(item.get("confidence", 0) or 0),
        reverse=True,
    )
    return ctx.result(
        "forensics.ooxml_kdf_pipeline",
        status="ok" if decrypted else "no_signal",
        summary=(
            f"Decrypted {len(decrypted)} OOXML embedded payload(s); {len(unique)} candidate(s)."
            if decrypted
            else f"Triaged {len(unique_files)} office/mail/lnk file(s); no AEAD payload decrypted."
        ),
        output={
            "files": reports[:20],
            "clues": {
                "gateways": gateways[:5],
                "body_hashes": hash_variants[:8],
                "guids": guids[:8],
                "info_strings": infos[:8],
            },
            "decrypted": decrypted[:5],
        },
        candidates=ranked_candidates,
    )
