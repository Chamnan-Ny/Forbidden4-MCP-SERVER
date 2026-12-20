"""MCP tool for classical cipher solving."""

from __future__ import annotations

import logging
from typing import Any

from . import classical
from .app import mcp

LOG = logging.getLogger(__name__)


@mcp.tool()
def classical_crack(
    text: str,
    cipher: str = "auto",
    key: str = "",
    max_key: int = 20,
    max_rails: int = 12,
    top: int = 10,
) -> dict[str, Any]:
    """Solve Caesar, affine, Vigenere, rail fence, Atbash, and ROT47.

    ``cipher`` is ``auto`` or one of ``caesar``, ``affine``, ``vigenere``,
    ``railfence``, ``atbash``, ``rot47``. For ``vigenere``/``railfence`` a
    supplied ``key`` (or rail count) decrypts directly; otherwise the tool
    recovers candidates and ranks them by English frequency and common words.
    """
    try:
        cipher_name = (cipher or "auto").lower().replace("-", "").replace("_", "")
        results: list[dict[str, Any]] = []
        if cipher_name in {"auto", "caesar", "rot"}:
            for item in classical.caesar_bruteforce(text)[:5]:
                results.append({"method": "caesar", **item})
        if cipher_name in {"auto", "affine"}:
            for item in classical.affine_bruteforce(text)[:5]:
                results.append({"method": "affine", **item})
        if cipher_name in {"auto", "vigenere"}:
            if key:
                plaintext = classical.vigenere_decrypt(text, key)
                results.append({
                    "method": "vigenere",
                    "key": key,
                    "plaintext": plaintext,
                    "score": classical.english_score(plaintext),
                })
            else:
                for item in classical.vigenere_crack(text, max_key=max_key)[:5]:
                    results.append({"method": "vigenere", **item})
        if cipher_name in {"auto", "railfence", "rail"}:
            if key and str(key).isdigit():
                plaintext = classical.rail_fence_decrypt(text, int(key))
                results.append({
                    "method": "railfence",
                    "rails": int(key),
                    "plaintext": plaintext,
                    "score": classical.english_score(plaintext),
                })
            else:
                for item in classical.rail_fence_bruteforce(text, max_rails=max_rails)[:5]:
                    results.append({"method": "railfence", **item})
        if cipher_name in {"auto", "atbash"}:
            plaintext = classical.atbash(text)
            results.append({
                "method": "atbash",
                "plaintext": plaintext,
                "score": classical.english_score(plaintext),
            })
        if cipher_name in {"auto", "rot47"}:
            plaintext = classical.rot47(text)
            results.append({
                "method": "rot47",
                "plaintext": plaintext,
                "score": classical.english_score(plaintext),
            })
        results.sort(key=lambda item: item.get("score", -1e9), reverse=True)
        results = results[: max(1, min(int(top), 50))]
        candidates = []
        for item in results:
            candidates.extend(classical.find_candidates(item.get("plaintext", "")))
        return {
            "ok": bool(results),
            "cipher": cipher_name,
            "count": len(results),
            "results": results,
            "candidates": list(dict.fromkeys(candidates))[:20],
        }
    except Exception as exc:
        LOG.exception("classical_crack failed")
        return {"ok": False, "error": {"code": "classical_crack_failed", "message": f"{type(exc).__name__}: {exc}"}}
