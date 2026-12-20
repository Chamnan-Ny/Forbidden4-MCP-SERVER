"""MCP tools for Khmer neon text, transliteration, and Cambodian slang."""

from __future__ import annotations

import logging
from typing import Any

from . import khmer
from .app import mcp
from .runtime import get_runtime

LOG = logging.getLogger(__name__)


def _error(code: str, message: str, hint: str = "") -> dict[str, Any]:
    return {"ok": False, "error": {"code": code, "message": message, "hint": hint}}


@mcp.tool()
def khmer_decode(
    challenge_id: str = "",
    image_path: str = "",
    relative_path: str = "",
    text: str = "",
    psm: int = 6,
    crop: list[int] | None = None,
    rectify: list[float] | None = None,
    download_langs: bool = True,
    max_side: int = 2000,
    max_candidates: int = 64,
) -> dict[str, Any]:
    """Decode Khmer text from an image or string, with transliteration and slang.

    Use this for Cambodian neon signs, wall messages, and CTF images. It runs
    Khmer-only Tesseract OCR (``langs="khm"``), then segments the text against a
    Khmer CTF/slang lexicon and returns uppercase no-space flag candidates.

    ``crop`` is ``[left, top, width, height]``; ``rectify`` is
    ``[x1,y1,x2,y2,x3,y3,x4,y4]`` for TL, TR, BR, BL. If ``text`` is supplied,
    OCR is skipped.
    """
    runtime = get_runtime()
    try:
        if text.strip():
            decoded = khmer.decode_text(text, max_candidates=max_candidates)
            result = {"ok": True, "source": "text", "decoded": [decoded], "best": decoded}
        else:
            from .tools_geolocation import _image_path

            path = _image_path(
                challenge_id=challenge_id,
                image_path=image_path,
                relative_path=relative_path,
            )
            result = khmer.decode_image(
                path,
                cache_dir=runtime.settings.cache_dir,
                psm=psm,
                crop=crop,
                rectify=rectify,
                download_langs=download_langs,
                max_side=max_side,
                max_candidates=max_candidates,
            )
            result["source"] = "image"
            result["image"] = str(path)
        if challenge_id and result.get("best"):
            best = result["best"]
            runtime.db.add_finding(
                challenge_id,
                kind="khmer_decode",
                value=best.get("text", "")[:500],
                source="khmer_decode",
                confidence=0.8 if best.get("meaning") else 0.65,
                metadata={
                    "transliteration": best.get("transliteration", ""),
                    "meaning": best.get("meaning", ""),
                    "candidates": best.get("candidates", [])[:20],
                },
            )
        return result
    except Exception as exc:
        LOG.exception("khmer_decode failed")
        return _error("khmer_decode_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def khmer_status() -> dict[str, Any]:
    """Preflight check for Khmer OCR, transliteration, and the slang lexicon."""
    import shutil
    from pathlib import Path

    runtime = get_runtime()
    cache = Path(runtime.settings.cache_dir) / "tessdata" / "khm.traineddata"
    default_cache = Path.home() / ".cache" / "ctf-hunter-mcp" / "tessdata" / "khm.traineddata"
    system = None
    for base in Path("/usr/share/tesseract-ocr").glob("*/tessdata/khm.traineddata"):
        system = base
        break
    tesseract = shutil.which("tesseract") or ""
    font = ""
    fc_match = shutil.which("fc-match")
    if fc_match:
        try:
            import subprocess
            proc = subprocess.run([fc_match, "Noto Sans Khmer"], capture_output=True, text=True, timeout=10)
            font = (proc.stdout or "").strip()
        except Exception:
            font = ""
    return {
        "ok": bool(tesseract and (cache.is_file() or default_cache.is_file() or (system and system.is_file()))),
        "tesseract": tesseract,
        "khmer_model_cache": str(cache) if cache.is_file() else (str(default_cache) if default_cache.is_file() else ""),
        "khmer_model_system": str(system) if system and system.is_file() else "",
        "khmer_font": font,
        "lexicon_entries": len(khmer.LEXICON),
        "tools": ["khmer_decode", "khmer_transliterate", "khmer_lexicon"],
        "hint": "Use khmer_decode for images; khmer_transliterate when OCR already produced Khmer text.",
    }


@mcp.tool()
def khmer_transliterate(text: str, max_candidates: int = 64) -> dict[str, Any]:
    """Transliterate Khmer text and return uppercase no-space flag candidates.

    This is the fast path when OCR already produced Khmer characters. It uses
    a practical CTF transliteration table plus a Khmer slang/place lexicon.
    """
    try:
        return {"ok": True, **khmer.decode_text(text, max_candidates=max_candidates)}
    except Exception as exc:
        LOG.exception("khmer_transliterate failed")
        return _error("khmer_transliterate_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def khmer_lexicon(query: str = "", limit: int = 200) -> dict[str, Any]:
    """Browse the built-in Khmer CTF/slang lexicon.

    Includes greetings, places, common adjectives, and Cambodian slang such as
    ឡូយ (loy = cool), មែន (men = really), and ប្រូ (bro = bro).
    """
    try:
        items = khmer.lexicon(query=query, limit=limit)
        return {"ok": True, "query": query, "count": len(items), "entries": items}
    except Exception as exc:
        LOG.exception("khmer_lexicon failed")
        return _error("khmer_lexicon_failed", f"{type(exc).__name__}: {exc}")
