#!/usr/bin/env python3
"""Resumable CTFtime 2020 enrichment.

Fetches pages for records marked `page_not_fetched`, replaces the metadata-only
step with real article text, and updates the existing playbook in place.

Designed to be run repeatedly by an automation/scheduler in small batches.
"""

from __future__ import annotations

import argparse
import fcntl
import hashlib
import html
import json
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from bs4 import BeautifulSoup

from ctf_hunter_mcp.config import get_settings
from ctf_hunter_mcp.documents import extract_html
from ctf_hunter_mcp.ingestion import sanitize_playbook_record, validate_playbook
from ctf_hunter_mcp.playbooks import PlaybookStore, redact_flags, redact_sensitive

CLEAN_DIR = Path("/root/ctf-audit-archive/ctftime2020-clean")
CACHE_DIR = Path("/root/ctf-audit-archive/ctftime2020-writeups")
LOG_PREFIX = "[ctftime2020-enrich]"


def deep_apply(value, func):
    if isinstance(value, str):
        return func(value)
    if isinstance(value, list):
        return [deep_apply(item, func) for item in value]
    if isinstance(value, dict):
        return {key: deep_apply(item, func) for key, item in value.items()}
    return value


def parse_tags(soup: BeautifulSoup) -> list[str]:
    for bold in soup.find_all(["b", "strong"]):
        if bold.get_text(strip=True).lower().startswith("tags"):
            parent = bold.find_parent("p")
            if parent:
                return [
                    span.get_text(" ", strip=True)
                    for span in parent.find_all("span", class_="label-info")
                ]
    return []


def split_steps(markdown: str) -> list[dict]:
    sections: list[tuple[str, str]] = []
    title = "Writeup"
    buffer: list[str] = []
    for line in markdown.splitlines():
        heading = re.match(r"^#{1,4}\s+(.+?)\s*$", line)
        if heading:
            if any(part.strip() for part in buffer):
                sections.append((title, "\n".join(buffer).strip()))
            title = heading.group(1).strip()
            buffer = []
        else:
            buffer.append(line)
    if any(part.strip() for part in buffer):
        sections.append((title, "\n".join(buffer).strip()))
    return [
        {
            "id": f"step-{index}",
            "order": index,
            "phase": "analysis",
            "title": step_title[:200],
            "action": body[:5000],
            "command": "",
            "code": "",
            "expected": "",
            "fallback": "",
            "tools": [],
        }
        for index, (step_title, body) in enumerate(sections[:40], start=1)
        if body.strip()
    ]


def fetch_page(wid: str, timeout: int = 45) -> tuple[int, str]:
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    path = CACHE_DIR / f"{wid}.html"
    last_code = 0
    for attempt in range(3):
        proc = subprocess.run(
            [
                "curl",
                "-sL",
                "--max-time",
                str(timeout),
                "-A",
                "Mozilla/5.0",
                "-o",
                str(path),
                "-w",
                "%{http_code}",
                f"https://ctftime.org/writeup/{wid}",
            ],
            capture_output=True,
            text=True,
        )
        last_code = int(proc.stdout.strip() or "0")
        if last_code == 200 and path.exists() and path.stat().st_size > 5000:
            return 200, path.read_text(encoding="utf-8", errors="replace")
        time.sleep(3 * (attempt + 1))
    raw = path.read_text(encoding="utf-8", errors="replace") if path.exists() else ""
    return last_code, raw


def mark_attempt(store: PlaybookStore, playbook: dict, reason: str) -> None:
    """Record a failed attempt and rotate the record to the back of the queue."""
    source = playbook.setdefault("source", {})
    source["last_enrich_attempt"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    source["enrich_attempts"] = int(source.get("enrich_attempts") or 0) + 1
    flags = [flag for flag in (playbook.get("quality_flags") or []) if flag != "enrich_retry"]
    flags.append("enrich_retry")
    if int(source.get("enrich_attempts") or 0) >= 5:
        flags = [flag for flag in flags if flag != "page_not_fetched"]
        flags.append("ctftime_unavailable")
    playbook["quality_flags"] = flags
    note = f"Enrichment attempt failed: {reason}."
    if note not in str(playbook.get("validation_notes") or ""):
        playbook["validation_notes"] = (
            str(playbook.get("validation_notes") or "") + " " + note
        ).strip()
    store.save_playbook(playbook)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=500)
    parser.add_argument("--delay", type=float, default=1.0)
    args = parser.parse_args()

    lock_path = Path("/root/ctf-audit-archive/ctftime2020-enrich.lock")
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    lock_file = lock_path.open("w")
    try:
        fcntl.flock(lock_file, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        print(f"{LOG_PREFIX} another instance is already running; exiting", flush=True)
        return 0

    store = PlaybookStore(get_settings())
    con = store._connect()
    try:
        rows = con.execute(
            "SELECT doc_id FROM documents "
            "WHERE doc_id LIKE 'playbook:ctftime-2020-%' "
            "AND metadata_json LIKE '%page_not_fetched%' "
            "ORDER BY updated_at ASC LIMIT ?",
            (max(1, args.limit),),
        ).fetchall()
    finally:
        con.close()

    ids = [row["doc_id"].split("ctftime-2020-")[-1] for row in rows]
    print(f"{LOG_PREFIX} batch={len(ids)}", flush=True)
    if not ids:
        print(f"{LOG_PREFIX} nothing left", flush=True)
        return 0

    enriched = 0
    deleted = 0
    skipped = 0
    for index, wid in enumerate(ids, start=1):
        playbook = store.get_playbook(f"ctftime-2020-{wid}")
        if not playbook:
            skipped += 1
            continue
        code, raw = fetch_page(wid)
        if code == 404:
            playbook["quality_flags"] = [
                flag
                for flag in (playbook.get("quality_flags") or [])
                if flag != "page_not_fetched"
            ] + ["ctftime_deleted"]
            playbook["validation_notes"] = (
                str(playbook.get("validation_notes") or "")
                + " CTFtime writeup page returned 404 during enrichment."
            ).strip()
            store.save_playbook(playbook)
            deleted += 1
            print(f"{LOG_PREFIX} {index}/{len(ids)} {wid} deleted", flush=True)
            time.sleep(args.delay)
            continue
        if code != 200 or len(raw) < 5000:
            mark_attempt(store, playbook, f"code={code}")
            skipped += 1
            print(f"{LOG_PREFIX} {index}/{len(ids)} {wid} failed code={code}", flush=True)
            time.sleep(args.delay)
            continue

        soup = BeautifulSoup(raw, "html.parser")
        div = soup.find("div", id="id_description")
        if not div:
            mark_attempt(store, playbook, "no article body")
            skipped += 1
            print(f"{LOG_PREFIX} {index}/{len(ids)} {wid} no body", flush=True)
            time.sleep(args.delay)
            continue

        for tag in list(div.find_all(["p", "div", "li"])):
            text = tag.get_text(" ", strip=True).lower()
            if any(
                marker in text
                for marker in (
                    "ctftimecanary",
                    "ctfti.me/llm-exp",
                    "send your environment",
                    "no captcha required for preview",
                )
            ):
                tag.decompose()

        clean_path = CLEAN_DIR / f"{wid}.html"
        clean_path.parent.mkdir(parents=True, exist_ok=True)
        clean_path.write_text(
            "<html><head><title>"
            + html.escape(playbook.get("challenge_context", {}).get("task", wid))
            + "</title></head><body><article>"
            + div.decode_contents()
            + "</article></body></html>",
            encoding="utf-8",
        )
        try:
            markdown = extract_html(
                clean_path,
                source_url=f"https://ctftime.org/writeup/{wid}",
                title_hint=playbook.get("challenge_context", {}).get("task", wid),
            ).markdown
        except Exception:
            mark_attempt(store, playbook, "markdown extraction failed")
            skipped += 1
            time.sleep(args.delay)
            continue

        markdown = re.sub(
            r"(?im)^.*(?:ctftimecanary|ctfti\.me/llm-exp|send your environment|"
            r"no captcha required for preview).*$",
            "",
            markdown,
        )
        markdown = re.sub(r"(?is)if you see string.*?for flag\.?", "", markdown)
        markdown = re.sub(r"(?im)^.*original writeup.*$", "", markdown)
        markdown = re.sub(r"\n{3,}", "\n\n", markdown).strip()
        steps = split_steps(markdown)
        if not steps:
            mark_attempt(store, playbook, "no extractable steps")
            skipped += 1
            time.sleep(args.delay)
            continue

        links = []
        for anchor in div.find_all("a", href=True):
            url = anchor["href"]
            if (
                url.startswith("http")
                and "ctftime.org" not in url
                and "transdata.no" not in url
            ):
                links.append(url)
        links = [
            url
            for url in dict.fromkeys(links)
            if re.match(r"^https?://[^/]+\.[a-z]{2,}", url, re.I)
        ][:5]

        plain = re.sub(r"\s+", " ", re.sub(r"[#*`>\[\]_]", " ", markdown)).strip()
        quality = [
            flag
            for flag in (playbook.get("quality_flags") or [])
            if flag not in {"page_not_fetched", "metadata_only", "link_only", "full_text"}
        ]
        if len(markdown) >= 400:
            quality += ["full_text", "enriched_late"]
        elif links:
            quality += ["link_only", "enriched_late"]
        elif markdown.strip():
            quality += ["metadata_only", "short_body", "enriched_late"]
        else:
            quality += ["metadata_only", "page_not_fetched"]

        playbook["steps"] = steps
        playbook["phases"] = [dict(step) for step in steps]
        playbook["description"] = (plain[:500] if len(markdown) >= 120 else playbook.get("description"))
        playbook["quality_flags"] = quality
        source = playbook.setdefault("source", {})
        source["content_sha256"] = hashlib.sha256(raw.encode()).hexdigest()
        source["enriched_at"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        playbook["source_urls"] = list(
            dict.fromkeys((playbook.get("source_urls") or []) + links)
        )
        playbook["validation_notes"] = (
            str(playbook.get("validation_notes") or "")
            + " Late enrichment fetched the CTFtime page; not independently executed."
        ).strip()
        playbook = deep_apply(playbook, redact_sensitive)
        playbook = sanitize_playbook_record(playbook)
        playbook = deep_apply(playbook, redact_flags)
        playbook["steps"] = [
            step for step in playbook.get("steps", []) if str(step.get("action") or "").strip()
        ]
        playbook["phases"] = [dict(step) for step in playbook["steps"]]
        if not playbook["steps"]:
            mark_attempt(store, playbook, "empty steps after redaction")
            skipped += 1
            time.sleep(args.delay)
            continue
        result = validate_playbook(playbook)
        if not result["ok"]:
            mark_attempt(store, playbook, f"invalid: {result['errors'][:1]}")
            skipped += 1
            print(f"{LOG_PREFIX} {wid} invalid {result['errors'][:1]}", flush=True)
            time.sleep(args.delay)
            continue
        store.save_playbook(playbook)
        enriched += 1
        print(f"{LOG_PREFIX} {index}/{len(ids)} {wid} enriched", flush=True)
        time.sleep(args.delay)

    print(
        f"{LOG_PREFIX} done enriched={enriched} deleted={deleted} skipped={skipped}",
        flush=True,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
