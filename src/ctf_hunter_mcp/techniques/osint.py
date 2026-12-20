"""Public-source intelligence techniques with strict network gating."""

from __future__ import annotations

import json
import re
import shutil
import socket
import urllib.error
import urllib.parse
import urllib.request

from ..flags import extract_clues
from .base import TechniqueContext, register, text_sources


@register(
    id="osint.indicators",
    title="Extract investigation indicators",
    categories=["osint", "forensics", "web", "all"],
    priority=78,
    cost=1,
    always=True,
    description="Collect usernames, emails, domains, IPs, URLs, hashes, and metadata seeds.",
)
def osint_indicators(ctx: TechniqueContext):
    combined = "\n".join(text for _, text in text_sources(ctx)[:8])
    clues = extract_clues(combined)
    # Challenge names and filenames are often intentional seeds.
    names = [ctx.challenge["name"]] + [item.get("name", "") for item in ctx.all_files()]
    handles = []
    for name in names:
        handles.extend(re.findall(r"[A-Za-z0-9_.-]{3,32}", name))
    clues["handles"] = list(dict.fromkeys(handles))[:30]
    for kind, values in clues.items():
        for value in values:
            ctx.add_clue(kind, value, "osint.indicators")
    return ctx.result(
        "osint.indicators",
        summary=f"Extracted {sum(len(v) for v in clues.values())} indicator(s).",
        output=clues,
    )


@register(
    id="osint.dns_whois",
    title="DNS and WHOIS lookup",
    categories=["osint"],
    priority=72,
    cost=2,
    requires_network=True,
    description="Resolve domains discovered in the challenge and query public WHOIS when allowed.",
)
def osint_dns(ctx: TechniqueContext):
    if not ctx.budget.get("allow_network"):
        return ctx.result("osint.dns_whois", status="skipped", summary="Network access is disabled for this run.")
    combined = "\n".join(text for _, text in text_sources(ctx)[:4])
    domains = extract_clues(combined)["domains"]
    target = (ctx.challenge.get("target") or "").strip()
    if target:
        parsed = urllib.parse.urlparse(target)
        if parsed.hostname and not re.fullmatch(r"\d+\.\d+\.\d+\.\d+", parsed.hostname):
            domains.append(parsed.hostname)
    domains = [domain for domain in dict.fromkeys(domains) if not domain.endswith((".png", ".jpg", ".txt", ".js"))][:10]
    if not domains:
        return ctx.result("osint.dns_whois", status="no_signal", summary="No domains found.")
    results = []
    candidates = []
    for domain in domains:
        entry = {"domain": domain}
        try:
            entry["addresses"] = sorted({item[4][0] for item in socket.getaddrinfo(domain, None)})
        except socket.gaierror as exc:
            entry["error"] = str(exc)
        if shutil.which("whois"):
            result = ctx.run_command(["whois", domain], timeout=30)
            text = result.get("stdout", "")[:20_000]
            entry["whois"] = text[:5000]
            candidates.extend(ctx.scan_text(text, f"whois:{domain}"))
        results.append(entry)
        ctx.add_finding("dns", domain, "osint.dns_whois", confidence=0.6, metadata=entry)
    unique = {item["value"]: item for item in candidates}
    return ctx.result(
        "osint.dns_whois",
        summary=f"Resolved/queried {len(results)} domain(s); {len(unique)} candidate(s).",
        output={"domains": results},
        candidates=list(unique.values()),
    )


@register(
    id="osint.github",
    title="GitHub public search",
    categories=["osint", "reverse", "web"],
    priority=64,
    cost=2,
    requires_network=True,
    description="Search public GitHub repositories for distinctive challenge strings when a token is available.",
)
def osint_github(ctx: TechniqueContext):
    if not ctx.budget.get("allow_network"):
        return ctx.result("osint.github", status="skipped", summary="Network access is disabled for this run.")
    token = ctx.settings.github_token
    if not token:
        return ctx.result(
            "osint.github", status="skipped",
            summary="CTF_HUNTER_GITHUB_TOKEN is not configured; public code search requires it.",
            external_handoff={"tool": "github", "reason": "code search requires an authenticated token"},
        )
    seeds = []
    for _, text in text_sources(ctx)[:2]:
        for token_value in re.findall(r"[A-Za-z0-9_]{10,40}", text):
            if token_value.lower() not in {"description", "challenge"}:
                seeds.append(token_value)
    queries = list(dict.fromkeys(seeds))[:3]
    if not queries:
        return ctx.result("osint.github", status="no_signal", summary="No distinctive search strings.")
    candidates = []
    results = []
    for query in queries:
        url = "https://api.github.com/search/code?" + urllib.parse.urlencode({"q": f'"{query}"', "per_page": 5})
        request = urllib.request.Request(
            url,
            headers={
                "Accept": "application/vnd.github+json",
                "Authorization": f"Bearer {token}",
                "User-Agent": "ctf-hunter-mcp/0.1",
            },
        )
        try:
            with urllib.request.urlopen(request, timeout=20) as response:
                payload = json.loads(response.read(2 * 1024 * 1024))
        except (urllib.error.URLError, json.JSONDecodeError, OSError) as exc:
            results.append({"query": query, "error": str(exc)})
            continue
        for item in payload.get("items", [])[:5]:
            entry = {
                "query": query,
                "repository": item.get("repository", {}).get("full_name", ""),
                "path": item.get("path", ""),
                "html_url": item.get("html_url", ""),
            }
            results.append(entry)
            ctx.add_finding("github", entry["html_url"], "osint.github", confidence=0.5, metadata=entry)
    return ctx.result(
        "osint.github",
        summary=f"GitHub code search returned {len(results)} result(s).",
        output={"results": results},
        candidates=candidates,
    )


@register(
    id="osint.image_geolocation",
    title="Image geolocation triage",
    categories=["osint", "forensics", "stego", "all"],
    priority=96,
    cost=2,
    description=(
        "Extract EXIF/GPS and capture-time sun heading, OCR signs (Khmer bootstrap), "
        "and format coordinate-flag candidates from image attachments."
    ),
)
def osint_image_geolocation(ctx: TechniqueContext):
    from pathlib import Path

    from .. import geolocation as geo

    images = [
        item
        for item in ctx.all_files()
        if str(item.get("kind", "")).lower() == "image"
        or Path(str(item.get("name", ""))).suffix.lower()
        in {".jpg", ".jpeg", ".png", ".tif", ".tiff", ".webp", ".bmp"}
    ]
    if not images:
        return ctx.result(
            "osint.image_geolocation",
            status="no_signal",
            summary="No image attachment found.",
        )
    allow_network = bool(ctx.budget.get("allow_network"))
    reports = []
    candidates = []

    def _place_hint() -> str:
        import json as _json
        import re as _re

        parts = [str(ctx.challenge.get("description") or "")]
        try:
            parts.extend(str(item) for item in _json.loads(ctx.challenge.get("hints_json") or "[]"))
        except Exception:  # noqa: BLE001
            pass
        text = " ".join(parts)
        matches = _re.findall(
            r"\b(?:in|at|near|around|somewhere in)\s+"
            r"([A-Z][A-Za-z'-]*(?:\s+[A-Z][A-Za-z'-]*){0,2})",
            text,
        )
        stop = {"he", "she", "the", "my", "i", "we", "they", "it", "his", "her", "their"}
        for match in matches:
            words = match.strip(" .,").split()
            while words and words[-1].lower() in stop:
                words.pop()
            cleaned = " ".join(words).strip(" .,")
            if cleaned and not cleaned.lower().startswith(("the ", "a ", "an ")):
                return cleaned
        return ""
    for attachment in images[:3]:
        path = ctx.attachment_path(attachment)
        try:
            exif = geo.exif_report(path)
        except Exception as exc:  # noqa: BLE001
            reports.append({"image": attachment.get("name"), "error": f"{type(exc).__name__}: {exc}"})
            continue
        entry = {
            "image": attachment.get("name"),
            "gps": exif.get("gps"),
            "timestamp": exif.get("timestamp"),
            "sun": exif.get("sun"),
            "make": exif.get("make"),
            "model": exif.get("model"),
            "user_comment": exif.get("user_comment", ""),
            "user_comment_decoded": exif.get("user_comment_decoded", ""),
        }
        if exif.get("user_comment_decoded"):
            ctx.add_clue(
                "exif_user_comment",
                str(exif["user_comment_decoded"])[:500],
                "osint.image_geolocation",
            )
        gps = exif.get("gps")
        if gps:
            ctx.add_finding(
                "geolocation",
                f"{gps['lat']:.6f},{gps['lon']:.6f}",
                "osint.image_geolocation",
                confidence=0.95,
                metadata={"image": attachment.get("name"), "source": "exif_gps"},
            )
            if allow_network:
                try:
                    from .. import geolocation as geo_mod

                    corridor = geo_mod.corridor_scan(
                        gps["lat"],
                        gps["lon"],
                        cache_dir=ctx.settings.cache_dir,
                        radius_m=3000,
                        max_candidates=5,
                    )
                    entry["corridor_candidates"] = corridor.get("candidates", [])[:3]
                    for candidate in entry["corridor_candidates"]:
                        ctx.add_finding(
                            "geolocation_corridor",
                            f"{candidate['lat']:.6f},{candidate['lon']:.6f}",
                            "osint.image_geolocation",
                            confidence=0.55,
                            metadata=candidate,
                        )
                except Exception as exc:  # noqa: BLE001
                    entry["corridor_error"] = f"{type(exc).__name__}: {exc}"
            flagged = geo.format_geo_flag(gps["lat"], gps["lon"], prefix="AICA")
            candidates.append(
                {
                    "value": flagged["value"],
                    "source": f"exif_gps:{attachment.get('name')}",
                    "method": "exif_geotag",
                    "confidence": 0.9,
                }
            )
            if ctx.flag_regex:
                ctx.scan_text(flagged["value"], f"exif_gps:{attachment.get('name')}")
        try:
            ocr = geo.ocr_image(
                path,
                cache_dir=ctx.settings.cache_dir,
                langs="eng+khm",
                psm=6,
                download_langs=allow_network,
            )
        except Exception as exc:  # noqa: BLE001
            ocr = {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        entry["ocr"] = {
            "ok": ocr.get("ok"),
            "languages_used": ocr.get("languages_used"),
            "best": ocr.get("best"),
        }
        if ocr.get("best"):
            ctx.add_clue("ocr_text", str(ocr["best"].get("text", ""))[:2000], "osint.image_geolocation")
            hints = geo.coordinate_hints(str(ocr["best"].get("text", "")))
            for item in hints["coordinates"]:
                flagged = geo.format_geo_flag(item["lat"], item["lon"], prefix="AICA")
                entry.setdefault("coordinate_hints", []).append(flagged["value"])
                candidates.append(
                    {
                        "value": flagged["value"],
                        "source": f"ocr:{attachment.get('name')}",
                        "method": "ocr_coordinate",
                        "confidence": 0.45,
                    }
                )
            for item in hints["plus_codes"]:
                flagged = geo.format_geo_flag(item["lat"], item["lon"], prefix="AICA")
                entry.setdefault("coordinate_hints", []).append(flagged["value"])
                candidates.append(
                    {
                        "value": flagged["value"],
                        "source": f"pluscode:{item['code']}",
                        "method": "ocr_pluscode",
                        "confidence": 0.5,
                    }
                )
        reports.append(entry)
    if allow_network and not any(entry.get("gps") for entry in reports):
        place = _place_hint()
        if place:
            try:
                from .. import geolocation as geo_mod

                geo_result = geo_mod.geocode(place, cache_dir=ctx.settings.cache_dir, limit=1)
                hits = geo_result.get("results") or []
                if hits:
                    center_lat = float(hits[0]["lat"])
                    center_lon = float(hits[0]["lon"])
                    entry = {
                        "image": None,
                        "place_query": place,
                        "corridor_center": {"lat": center_lat, "lon": center_lon},
                        "corridor_hypotheses": {},
                    }
                    for voltage in ("230000", "115000"):
                        corridor = geo_mod.corridor_scan(
                            center_lat,
                            center_lon,
                            cache_dir=ctx.settings.cache_dir,
                            radius_m=6000,
                            max_candidates=5,
                            voltage_filter=voltage,
                        )
                        items = corridor.get("candidates", [])[:5]
                        entry["corridor_hypotheses"][voltage] = items
                        for item in items:
                            ctx.add_finding(
                                f"geolocation_corridor_{voltage}",
                                f"{item['lat']:.6f},{item['lon']:.6f}",
                                "osint.image_geolocation",
                                confidence=0.55 if voltage == "230000" else 0.45,
                                metadata={**item, "place_query": place},
                            )
                    reports.append(entry)
            except Exception as exc:  # noqa: BLE001
                reports.append({"place_query": place, "corridor_error": f"{type(exc).__name__}: {exc}"})

    # Persist candidates through the context so the DB sees them.
    for item in candidates:
        ctx.add_candidate(
            item["value"],
            source=item["source"],
            method=item["method"],
            confidence=float(item["confidence"]),
        )
    unique = {item["value"]: item for item in candidates}
    return ctx.result(
        "osint.image_geolocation",
        summary=(
            f"Analyzed {len(reports)} image(s); "
            f"{len(unique)} coordinate candidate(s)."
        ),
        output={"images": reports, "candidates": list(unique.values())},
        candidates=list(unique.values()),
    )
