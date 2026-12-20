"""MCP tools for LCG and MT19937 recovery."""

from __future__ import annotations

import logging
from typing import Any

from . import prng
from .app import mcp
from .runtime import get_runtime

LOG = logging.getLogger(__name__)


def _error(code: str, message: str, hint: str = "") -> dict[str, Any]:
    return {"ok": False, "error": {"code": code, "message": message, "hint": hint}}


def _record(challenge_id: str, kind: str, value: str, metadata: dict[str, Any]) -> None:
    if not challenge_id or not value:
        return
    try:
        get_runtime().db.add_finding(
            challenge_id,
            kind=kind,
            value=value[:500],
            source="prng_attack",
            confidence=0.85,
            metadata=metadata,
        )
    except Exception:
        LOG.debug("could not record PRNG finding", exc_info=True)


@mcp.tool()
def lcg_recover(
    outputs: list[Any],
    modulus: Any = None,
    predict_count: int = 5,
    challenge_id: str = "",
) -> dict[str, Any]:
    """Recover LCG parameters from consecutive outputs and predict the next values.

    Supply at least three outputs. When ``modulus`` is omitted it is derived
    from the differences of the outputs; common moduli (2**31, 2**32, 2**48,
    2**64) are also tried when the derived value is implausible. Values may be
    decimal or ``0x`` hex strings.
    """
    try:
        values = [int(str(value), 0) for value in outputs]
        if len(values) < 3:
            raise ValueError("need at least three consecutive outputs")
        parsed_modulus = int(str(modulus), 0) if modulus not in (None, "", 0, "0") else None
        attempts = []
        result = None
        if parsed_modulus:
            result = prng.recover_lcg(values, modulus=parsed_modulus)
            attempts.append(f"supplied modulus {parsed_modulus}")
        else:
            result = prng.recover_lcg(values)
            attempts.append("derived modulus")
            if not result["verified"] or result["modulus"] <= max(values):
                for candidate in (2**31, 2**32, 2**48, 2**64, 2**63 - 1):
                    try:
                        trial = prng.recover_lcg(values, modulus=candidate)
                    except ValueError:
                        continue
                    if trial["verified"]:
                        trial["notes"].append(f"common modulus {candidate}")
                        result = trial
                        attempts.append(f"common modulus {candidate}")
                        break
        predicted = []
        state = values[-1]
        for _ in range(max(1, min(int(predict_count), 100))):
            state = (result["multiplier"] * state + result["increment"]) % result["modulus"]
            predicted.append(state)
        _record(challenge_id, "lcg_parameters", str(result), {
            "modulus": result["modulus"],
            "verified": result["verified"],
        })
        return {
            "ok": bool(result["verified"]),
            "attempts": attempts,
            "modulus": result["modulus"],
            "multiplier": result["multiplier"],
            "increment": result["increment"],
            "verified": result["verified"],
            "predicted": predicted,
            "notes": result["notes"],
            "hint": "" if result["verified"] else "Try supplying the modulus; a non-invertible difference can break recovery.",
        }
    except Exception as exc:
        LOG.exception("lcg_recover failed")
        return _error("lcg_recover_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def mt19937_clone(
    outputs: list[Any],
    predict_count: int = 10,
    challenge_id: str = "",
) -> dict[str, Any]:
    """Clone Python's MT19937 state from 624 consecutive 32-bit outputs.

    Returns the next predicted ``getrandbits(32)`` values. Use this when a
    service leaks enough ``random`` output to reconstruct its state.
    """
    try:
        values = [int(str(value), 0) & 0xFFFFFFFF for value in outputs]
        if len(values) < 624:
            raise ValueError(f"need at least 624 outputs, got {len(values)}")
        predicted = prng.mt19937_predict(values, count=max(1, min(int(predict_count), 100)))
        _record(challenge_id, "mt19937_state", ",".join(str(value) for value in predicted[:5]), {
            "outputs": len(values),
            "predicted": predicted[:5],
        })
        return {
            "ok": True,
            "outputs_used": 624,
            "predicted": predicted,
            "hint": "Each predicted value is the next random.getrandbits(32). Map it through the challenge's own draw logic.",
        }
    except Exception as exc:
        LOG.exception("mt19937_clone failed")
        return _error("mt19937_clone_failed", f"{type(exc).__name__}: {exc}")
