"""Invertible ARX/VM trace helpers.

The primitives are intentionally small so a solver can describe a decoded VM
trace as JSON and ask for the input that produces a target state.  The same
helpers are used for forward verification.
"""

from __future__ import annotations

from typing import Any

MASK32 = 0xFFFFFFFF
MASK64 = 0xFFFFFFFFFFFFFFFF


class ARXError(ValueError):
    pass


def _mask(width: int) -> int:
    if width == 32:
        return MASK32
    if width == 64:
        return MASK64
    raise ARXError("width must be 32 or 64")


def rol(value: int, amount: int, width: int = 32) -> int:
    mask = _mask(width)
    amount &= width - 1
    value &= mask
    if amount == 0:
        return value
    return ((value << amount) | (value >> (width - amount))) & mask


def ror(value: int, amount: int, width: int = 32) -> int:
    mask = _mask(width)
    amount &= width - 1
    value &= mask
    if amount == 0:
        return value
    return ((value >> amount) | (value << (width - amount))) & mask


def bswap(value: int, width: int = 32) -> int:
    mask = _mask(width)
    value &= mask
    return int.from_bytes(value.to_bytes(width // 8, "little"), "big")


def inv_odd(value: int, width: int = 32) -> int:
    mask = _mask(width)
    value &= mask
    if value % 2 == 0:
        raise ARXError("multiplicative inverse requires an odd constant")
    return pow(value, -1, 1 << width)


def _reg(state: list[int], index: int) -> int:
    if not 0 <= index < len(state):
        raise ARXError(f"register index out of range: {index}")
    return state[index]


def apply_op(state: list[int], op: dict[str, Any], width: int = 32) -> None:
    mask = _mask(width)
    kind = str(op.get("op") or "").lower()
    dst = int(op.get("dst", 0))
    src = int(op.get("src", 0))
    imm = int(op.get("imm", 0)) & mask
    if kind in ("add", "add_imm"):
        state[dst] = (_reg(state, dst) + imm) & mask
    elif kind in ("sub", "sub_imm"):
        state[dst] = (_reg(state, dst) - imm) & mask
    elif kind in ("xor", "xor_imm"):
        state[dst] = _reg(state, dst) ^ imm
    elif kind == "rol":
        state[dst] = rol(_reg(state, dst), imm, width)
    elif kind == "ror":
        state[dst] = ror(_reg(state, dst), imm, width)
    elif kind == "mul":
        state[dst] = (_reg(state, dst) * imm) & mask
    elif kind == "not":
        state[dst] = (~_reg(state, dst)) & mask
    elif kind == "bswap":
        state[dst] = bswap(_reg(state, dst), width)
    elif kind in ("set", "mov"):
        state[dst] = imm
    elif kind == "set_hi":
        half = mask >> (width // 2)
        state[dst] = (_reg(state, dst) & half) | ((imm & half) << (width // 2))
    elif kind == "swap":
        state[dst], state[src] = state[src], state[dst]
    elif kind == "add_reg":
        state[dst] = (_reg(state, dst) + _reg(state, src)) & mask
    elif kind == "sub_reg":
        state[dst] = (_reg(state, dst) - _reg(state, src)) & mask
    elif kind == "xor_reg":
        state[dst] = _reg(state, dst) ^ _reg(state, src)
    elif kind == "rol_reg":
        state[dst] = rol(_reg(state, dst), _reg(state, src), width)
    elif kind == "ror_reg":
        state[dst] = ror(_reg(state, dst), _reg(state, src), width)
    elif kind == "mix":
        source = _reg(state, src)
        state[dst] = (_reg(state, dst) ^ ((rol(source, 7, width) + (imm ^ source)) & mask)) & mask
    elif kind in ("skip", "nop", "branch"):
        return
    else:
        raise ARXError(f"unsupported op: {kind}")


def invert_op(state: list[int], op: dict[str, Any], width: int = 32) -> None:
    mask = _mask(width)
    kind = str(op.get("op") or "").lower()
    dst = int(op.get("dst", 0))
    src = int(op.get("src", 0))
    imm = int(op.get("imm", 0)) & mask
    if kind in ("add", "add_imm"):
        state[dst] = (_reg(state, dst) - imm) & mask
    elif kind in ("sub", "sub_imm"):
        state[dst] = (_reg(state, dst) + imm) & mask
    elif kind in ("xor", "xor_imm"):
        state[dst] = _reg(state, dst) ^ imm
    elif kind == "rol":
        state[dst] = ror(_reg(state, dst), imm, width)
    elif kind == "ror":
        state[dst] = rol(_reg(state, dst), imm, width)
    elif kind == "mul":
        state[dst] = (_reg(state, dst) * inv_odd(imm, width)) & mask
    elif kind == "not":
        state[dst] = (~_reg(state, dst)) & mask
    elif kind == "bswap":
        state[dst] = bswap(_reg(state, dst), width)
    elif kind in ("set", "mov", "set_hi"):
        raise ARXError(f"{kind} is not invertible without knowing the old value")
    elif kind == "swap":
        state[dst], state[src] = state[src], state[dst]
    elif kind == "add_reg":
        state[dst] = (_reg(state, dst) - _reg(state, src)) & mask
    elif kind == "sub_reg":
        state[dst] = (_reg(state, dst) + _reg(state, src)) & mask
    elif kind == "xor_reg":
        state[dst] = _reg(state, dst) ^ _reg(state, src)
    elif kind in ("rol_reg", "ror_reg"):
        if dst == src:
            raise ARXError("cannot invert a variable rotate when dst == src")
        amount = _reg(state, src)
        state[dst] = ror(_reg(state, dst), amount, width) if kind == "rol_reg" else rol(_reg(state, dst), amount, width)
    elif kind == "mix":
        if dst == src:
            raise ARXError("cannot invert mix when dst == src")
        source = _reg(state, src)
        state[dst] = (_reg(state, dst) ^ ((rol(source, 7, width) + (imm ^ source)) & mask)) & mask
    elif kind in ("skip", "nop", "branch"):
        return
    else:
        raise ARXError(f"unsupported op: {kind}")


def apply_trace(ops: list[dict[str, Any]], start: list[int], width: int = 32) -> list[int]:
    state = [int(value) & _mask(width) for value in start]
    for op in ops:
        apply_op(state, op, width)
    return state


def invert_trace(ops: list[dict[str, Any]], target: list[int], width: int = 32) -> list[int]:
    state = [int(value) & _mask(width) for value in target]
    for op in reversed(ops):
        invert_op(state, op, width)
    return state


def trace_from_hex(ops: list[dict[str, Any]], target_hex: str, width: int = 32) -> dict[str, Any]:
    raw = bytes.fromhex(target_hex)
    size = width // 8
    if len(raw) % size:
        raise ARXError(f"target_hex must be a multiple of {size} bytes")
    target = [int.from_bytes(raw[i:i + size], "little") for i in range(0, len(raw), size)]
    start = invert_trace(ops, target, width)
    verified = apply_trace(ops, start, width) == target
    return {
        "ok": True,
        "width": width,
        "target": target,
        "start": start,
        "start_hex": b"".join(value.to_bytes(size, "little") for value in start).hex(),
        "verified": verified,
        "ops": len(ops),
    }
