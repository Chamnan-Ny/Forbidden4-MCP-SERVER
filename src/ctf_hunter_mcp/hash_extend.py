"""Hash length-extension (hashpump) for MD5, SHA-1, and SHA-256.

Classic web CTF primitive: a server signs ``secret || message`` with a Merkle-
Damgård hash and compares the hex digest. Given one valid ``(message, digest)``
an attacker can append data and recompute a valid digest without knowing the
secret, for every guessed secret length.
"""

from __future__ import annotations

import hashlib
import struct
from typing import Any

MASK32 = 0xFFFFFFFF


def _rotl(value: int, bits: int) -> int:
    value &= MASK32
    return ((value << bits) | (value >> (32 - bits))) & MASK32


def _rotr(value: int, bits: int) -> int:
    value &= MASK32
    return ((value >> bits) | (value << (32 - bits))) & MASK32


# ---------------------------------------------------------------------------
# MD5

MD5_SHIFTS = (
    [7, 12, 17, 22] * 4
    + [5, 9, 14, 20] * 4
    + [4, 11, 16, 23] * 4
    + [6, 10, 15, 21] * 4
)
MD5_K = [int(abs(__import__("math").sin(i + 1)) * (2**32)) & MASK32 for i in range(64)]


def _md5_compress(state: list[int], block: bytes) -> list[int]:
    msg = list(struct.unpack("<16I", block))
    a, b, c, d = state
    for i in range(64):
        if i < 16:
            f = (b & c) | (~b & d)
            g = i
        elif i < 32:
            f = (d & b) | (~d & c)
            g = (5 * i + 1) % 16
        elif i < 48:
            f = b ^ c ^ d
            g = (3 * i + 5) % 16
        else:
            f = c ^ (b | (~d & MASK32))
            g = (7 * i) % 16
        f = (f + a + MD5_K[i] + msg[g]) & MASK32
        a, d, c, b = d, c, b, (b + _rotl(f, MD5_SHIFTS[i])) & MASK32
    return [
        (state[0] + a) & MASK32,
        (state[1] + b) & MASK32,
        (state[2] + c) & MASK32,
        (state[3] + d) & MASK32,
    ]


# ---------------------------------------------------------------------------
# SHA-1


def _sha1_compress(state: list[int], block: bytes) -> list[int]:
    w = list(struct.unpack(">16I", block))
    for i in range(16, 80):
        w.append(_rotl(w[i - 3] ^ w[i - 8] ^ w[i - 14] ^ w[i - 16], 1))
    a, b, c, d, e = state
    for i in range(80):
        if i < 20:
            f, k = (b & c) | (~b & d), 0x5A827999
        elif i < 40:
            f, k = b ^ c ^ d, 0x6ED9EBA1
        elif i < 60:
            f, k = (b & c) | (b & d) | (c & d), 0x8F1BBCDC
        else:
            f, k = b ^ c ^ d, 0xCA62C1D6
        temp = (_rotl(a, 5) + f + e + k + w[i]) & MASK32
        e, d, c, b, a = d, c, _rotl(b, 30), a, temp
    return [
        (state[0] + a) & MASK32,
        (state[1] + b) & MASK32,
        (state[2] + c) & MASK32,
        (state[3] + d) & MASK32,
        (state[4] + e) & MASK32,
    ]


# ---------------------------------------------------------------------------
# SHA-256

SHA256_K = [
    0x428A2F98, 0x71374491, 0xB5C0FBCF, 0xE9B5DBA5, 0x3956C25B, 0x59F111F1,
    0x923F82A4, 0xAB1C5ED5, 0xD807AA98, 0x12835B01, 0x243185BE, 0x550C7DC3,
    0x72BE5D74, 0x80DEB1FE, 0x9BDC06A7, 0xC19BF174, 0xE49B69C1, 0xEFBE4786,
    0x0FC19DC6, 0x240CA1CC, 0x2DE92C6F, 0x4A7484AA, 0x5CB0A9DC, 0x76F988DA,
    0x983E5152, 0xA831C66D, 0xB00327C8, 0xBF597FC7, 0xC6E00BF3, 0xD5A79147,
    0x06CA6351, 0x14292967, 0x27B70A85, 0x2E1B2138, 0x4D2C6DFC, 0x53380D13,
    0x650A7354, 0x766A0ABB, 0x81C2C92E, 0x92722C85, 0xA2BFE8A1, 0xA81A664B,
    0xC24B8B70, 0xC76C51A3, 0xD192E819, 0xD6990624, 0xF40E3585, 0x106AA070,
    0x19A4C116, 0x1E376C08, 0x2748774C, 0x34B0BCB5, 0x391C0CB3, 0x4ED8AA4A,
    0x5B9CCA4F, 0x682E6FF3, 0x748F82EE, 0x78A5636F, 0x84C87814, 0x8CC70208,
    0x90BEFFFA, 0xA4506CEB, 0xBEF9A3F7, 0xC67178F2,
]


def _sha256_compress(state: list[int], block: bytes) -> list[int]:
    w = list(struct.unpack(">16I", block))
    for i in range(16, 64):
        s0 = _rotr(w[i - 15], 7) ^ _rotr(w[i - 15], 18) ^ (w[i - 15] >> 3)
        s1 = _rotr(w[i - 2], 17) ^ _rotr(w[i - 2], 19) ^ (w[i - 2] >> 10)
        w.append((w[i - 16] + s0 + w[i - 7] + s1) & MASK32)
    a, b, c, d, e, f, g, h = state
    for i in range(64):
        s1 = _rotr(e, 6) ^ _rotr(e, 11) ^ _rotr(e, 25)
        ch = (e & f) ^ (~e & g)
        temp1 = (h + s1 + ch + SHA256_K[i] + w[i]) & MASK32
        s0 = _rotr(a, 2) ^ _rotr(a, 13) ^ _rotr(a, 22)
        maj = (a & b) ^ (a & c) ^ (b & c)
        temp2 = (s0 + maj) & MASK32
        h, g, f, e, d, c, b, a = g, f, e, (d + temp1) & MASK32, c, b, a, (temp1 + temp2) & MASK32
    return [
        (state[0] + a) & MASK32,
        (state[1] + b) & MASK32,
        (state[2] + c) & MASK32,
        (state[3] + d) & MASK32,
        (state[4] + e) & MASK32,
        (state[5] + f) & MASK32,
        (state[6] + g) & MASK32,
        (state[7] + h) & MASK32,
    ]


# ---------------------------------------------------------------------------
# generic glue


ALGORITHMS = {
    "md5": {
        "digest_size": 16,
        "block_size": 64,
        "state_words": 4,
        "compress": _md5_compress,
        "pack": "<4I",
        "unpack": "<4I",
        "length_pack": "<Q",
    },
    "sha1": {
        "digest_size": 20,
        "block_size": 64,
        "state_words": 5,
        "compress": _sha1_compress,
        "pack": ">5I",
        "unpack": ">5I",
        "length_pack": ">Q",
    },
    "sha256": {
        "digest_size": 32,
        "block_size": 64,
        "state_words": 8,
        "compress": _sha256_compress,
        "pack": ">8I",
        "unpack": ">8I",
        "length_pack": ">Q",
    },
}


def _padding(message_length: int, block_size: int = 64, length_pack: str = ">Q") -> bytes:
    bit_length = (message_length * 8) & 0xFFFFFFFFFFFFFFFF
    zeros = (block_size - 9 - message_length) % block_size
    return b"\x80" + b"\x00" * zeros + struct.pack(length_pack, bit_length)


def _finalize(info: dict[str, Any], state: list[int], tail: bytes, total_length: int) -> str:
    block_size = info["block_size"]
    data = tail + _padding(total_length, block_size, info.get("length_pack", ">Q"))
    for offset in range(0, len(data), block_size):
        state = info["compress"](state, data[offset:offset + block_size])
    return struct.pack(info["pack"], *state).hex()


def extend(
    hash_name: str,
    message: bytes,
    digest_hex: str,
    append: bytes,
    key_length: int,
) -> dict[str, Any]:
    """Return the forged message, digest, and glue padding."""
    name = hash_name.lower().replace("-", "")
    info = ALGORITHMS.get(name)
    if info is None:
        raise ValueError(f"unsupported hash: {hash_name}")
    digest = bytes.fromhex(digest_hex.strip())
    if len(digest) != info["digest_size"]:
        raise ValueError(f"{hash_name} digest must be {info['digest_size']} bytes")
    state = list(struct.unpack(info["unpack"], digest))
    glue = _padding(key_length + len(message), info["block_size"], info.get("length_pack", ">Q"))
    prefix_length = key_length + len(message) + len(glue)
    forged_message = message + glue + append
    tail = append + b""
    forged_digest = _finalize(info, state, tail, prefix_length + len(tail))
    return {
        "hash": name,
        "key_length": key_length,
        "glue_hex": glue.hex(),
        "message_hex": forged_message.hex(),
        "message_text": forged_message.decode("utf-8", errors="replace"),
        "digest": forged_digest,
        "suffix": append.decode("utf-8", errors="replace"),
    }


def brute(
    hash_name: str,
    message: bytes,
    digest_hex: str,
    append: bytes,
    key_lengths: list[int] | None = None,
    max_key_length: int = 64,
) -> list[dict[str, Any]]:
    """Try every key length in the range and return all forged variants."""
    lengths = key_lengths or list(range(0, max(0, max_key_length) + 1))
    results = []
    for length in lengths:
        if length < 0:
            continue
        try:
            results.append(extend(hash_name, message, digest_hex, append, length))
        except ValueError:
            continue
    return results


def self_check() -> list[str]:
    """Verify the MD5/SHA1/SHA256 compressors against hashlib."""
    problems = []
    for name in ("md5", "sha1", "sha256"):
        key = b"secret-key"
        message = b"user=guest"
        append = b"&admin=1"
        real = hashlib.new(name, key + message).hexdigest()
        try:
            forged = extend(name, message, real, append, len(key))
        except Exception as exc:  # noqa: BLE001
            problems.append(f"{name}: {exc}")
            continue
        expected = hashlib.new(name, key + message + bytes.fromhex(forged["glue_hex"]) + append).hexdigest()
        if forged["digest"] != expected:
            problems.append(f"{name}: {forged['digest']} != {expected}")
    return problems
