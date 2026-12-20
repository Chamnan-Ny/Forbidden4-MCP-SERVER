"""Pure-Python RSA and repeating-key XOR attacks.

These are the workhorses that show up in crypto CTFs but are awkward to reach
through the generic technique registry: common modulus, Håstad broadcast,
factorisation from a leaked private exponent, Pollard p-1, Wiener, and a
repeating-key XOR solver. Everything here is local; no network access.
"""

from __future__ import annotations

import base64
import binascii
import hashlib
import math
import random
import re
import string
import time
from typing import Any

# ---------------------------------------------------------------------------
# integer helpers


def parse_int(value: Any) -> int | None:
    if value is None or value == "":
        return None
    if isinstance(value, int):
        return value
    text = str(value).strip().replace("_", "").replace(" ", "")
    if not text:
        return None
    try:
        return int(text, 0)
    except ValueError:
        try:
            return int(text, 16)
        except ValueError:
            return None


def is_probable_prime(n: int) -> bool:
    if n < 2:
        return False
    small = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
    for p in small:
        if n % p == 0:
            return n == p
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for base in small:
        x = pow(base, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def int_to_bytes(value: int) -> bytes:
    if value <= 0:
        return b"\x00"
    return value.to_bytes((value.bit_length() + 7) // 8, "big")


def int_to_text(value: int) -> dict[str, Any]:
    raw = int_to_bytes(value)
    stripped = raw
    if raw.startswith(b"\x00\x02"):
        end = raw.find(b"\x00", 2)
        if end != -1:
            stripped = raw[end + 1:]
    for candidate in (stripped, raw):
        try:
            text = candidate.decode("utf-8")
            if text and all(ch in string.printable for ch in text):
                return {"text": text, "hex": raw.hex(), "bytes": len(raw)}
        except UnicodeDecodeError:
            continue
    return {"text": "", "hex": raw.hex(), "bytes": len(raw)}


# ---------------------------------------------------------------------------
# factoring


def trial_factor(n: int, limit: int = 100_000) -> int | None:
    if n % 2 == 0:
        return 2
    for p in range(3, min(limit, int(math.isqrt(n)) + 1), 2):
        if n % p == 0:
            return p
    return None


def fermat_factor(n: int, iterations: int = 1_000_000) -> tuple[int, int] | None:
    if n % 2 == 0:
        return 2, n // 2
    a = math.isqrt(n)
    if a * a < n:
        a += 1
    for _ in range(iterations):
        b2 = a * a - n
        b = math.isqrt(b2)
        if b * b == b2:
            return a - b, a + b
        a += 1
    return None


def pollard_pm1(n: int, bound: int = 200_000) -> int | None:
    if n % 2 == 0:
        return 2
    a = 2
    for j in range(2, bound):
        a = pow(a, j, n)
        if j % 100 == 0:
            g = math.gcd(a - 1, n)
            if 1 < g < n:
                return g
    g = math.gcd(a - 1, n)
    return g if 1 < g < n else None


def pollard_rho(n: int, timeout: float = 10.0) -> int | None:
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    rng = random.Random(0xC7F)
    deadline = time.time() + timeout
    while time.time() < deadline:
        c = rng.randrange(1, n)
        x = rng.randrange(0, n)
        y = x
        d = 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = math.gcd(abs(x - y), n)
            if time.time() > deadline:
                break
        if d not in (1, n):
            return d
    return None


def factor_from_d(n: int, e: int, d: int) -> tuple[int, int] | None:
    """Recover p,q from a leaked private exponent."""
    k = d * e - 1
    if k <= 0 or k % 2:
        return None
    r = k
    t = 0
    while r % 2 == 0:
        r //= 2
        t += 1
    rng = random.Random(0xA1CA)
    for _ in range(64):
        g = rng.randrange(2, n - 1)
        x = pow(g, r, n)
        if x in (1, n - 1):
            continue
        for _ in range(t):
            y = x * x % n
            if y == 1:
                p = math.gcd(x - 1, n)
                if 1 < p < n:
                    return p, n // p
                break
            x = y
    return None


def factor_from_phi(n: int, phi: int) -> tuple[int, int] | None:
    s = n - phi + 1
    disc = s * s - 4 * n
    if disc < 0:
        return None
    root = math.isqrt(disc)
    if root * root != disc:
        return None
    if (s + root) % 2:
        return None
    p = (s + root) // 2
    q = (s - root) // 2
    if p * q == n:
        return p, q
    return None


def wiener_attack(n: int, e: int) -> int | None:
    """Return d when d is small enough for the continued-fraction attack."""

    def continued_fraction(num: int, den: int):
        while den:
            q = num // den
            yield q
            num, den = den, num - q * den

    def convergents(cf):
        p0, p1 = 0, 1
        q0, q1 = 1, 0
        for a in cf:
            p0, p1 = p1, a * p1 + p0
            q0, q1 = q1, a * q1 + q0
            yield p1, q1

    for k, d in convergents(continued_fraction(e, n)):
        if k == 0:
            continue
        if (e * d - 1) % k:
            continue
        phi = (e * d - 1) // k
        factors = factor_from_phi(n, phi)
        if factors:
            return d
    return None


def gcd_attack(n1: int, c1: int, e1: int, n2: int, c2: int, e2: int) -> int | None:
    """Common-modulus attack: same message, same modulus, coprime exponents."""
    if n1 != n2:
        return None
    g, a, b = _xgcd(e1, e2)
    if g != 1:
        return None
    try:
        part1 = pow(c1, a, n1) if a >= 0 else pow(pow(c1, -1, n1), -a, n1)
        part2 = pow(c2, b, n1) if b >= 0 else pow(pow(c2, -1, n1), -b, n1)
    except ValueError:
        return None
    return part1 * part2 % n1


def _xgcd(a: int, b: int) -> tuple[int, int, int]:
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t
    return old_r, old_s, old_t


def hastad_attack(pairs: list[tuple[int, int]], e: int) -> int | None:
    """Håstad broadcast: same message under e coprime moduli, m^e < prod(n)."""
    if len(pairs) < e:
        return None
    moduli = [n for n, _ in pairs]
    total = math.prod(moduli)
    message = 0
    for n, c in pairs:
        partial = total // n
        message += c * partial * pow(partial, -1, n)
    message %= total
    root = _integer_nth_root(message, e)
    return root if root**e == message else None


def _integer_nth_root(value: int, n: int) -> int:
    if value < 2:
        return value
    low, high = 0, 1 << ((value.bit_length() + n - 1) // n)
    while low < high:
        mid = (low + high + 1) // 2
        if mid**n <= value:
            low = mid
        else:
            high = mid - 1
    return low


# ---------------------------------------------------------------------------
# repeating-key XOR


ENGLISH_FREQ = {
    "a": 8.167, "b": 1.492, "c": 2.782, "d": 4.253, "e": 12.702,
    "f": 2.228, "g": 2.015, "h": 6.094, "i": 6.966, "j": 0.153,
    "k": 0.772, "l": 4.025, "m": 2.406, "n": 6.749, "o": 7.507,
    "p": 1.929, "q": 0.095, "r": 5.987, "s": 6.327, "t": 9.056,
    "u": 2.758, "v": 0.978, "w": 2.360, "x": 0.150, "y": 1.974,
    "z": 0.074, " ": 13.0,
}


def _xor(data: bytes, key: bytes) -> bytes:
    return bytes(byte ^ key[index % len(key)] for index, byte in enumerate(data))


def _english_score(data: bytes) -> float:
    if not data:
        return -1e9
    printable = sum(1 for byte in data if 32 <= byte < 127 or byte in (9, 10, 13))
    score = printable / len(data) * 40.0
    for byte in data:
        ch = chr(byte).lower()
        if ch in ENGLISH_FREQ:
            score += ENGLISH_FREQ[ch] / 10.0
        elif 32 <= byte < 127:
            score -= 0.2
        else:
            score -= 3.0
    return score


def _hamming(a: bytes, b: bytes) -> int:
    return sum((x ^ y).bit_count() for x, y in zip(a, b))


def crack_repeating_xor(data: bytes, key_lengths: list[int] | None = None, max_key: int = 40) -> list[dict[str, Any]]:
    """Recover repeating-key XOR keys by Hamming distance plus frequency scoring."""
    candidates: list[int] = []
    if key_lengths:
        candidates = [k for k in key_lengths if 1 <= k <= max_key]
    else:
        if len(data) >= 8:
            ranked = []
            for length in range(1, min(max_key, max(1, len(data) // 4)) + 1):
                blocks = [data[i * length:(i + 1) * length] for i in range(4)]
                blocks = [block for block in blocks if len(block) == length]
                if len(blocks) < 2:
                    continue
                distances = [
                    _hamming(blocks[i], blocks[j]) / length
                    for i in range(len(blocks))
                    for j in range(i + 1, len(blocks))
                ]
                ranked.append((sum(distances) / len(distances), length))
            ranked.sort()
            candidates = [length for _, length in ranked[:6]]
    results: list[dict[str, Any]] = []
    for length in candidates:
        key = bytearray()
        for column in range(length):
            chunk = data[column::length]
            best_byte, best_score = 0, -1e9
            for byte in range(256):
                score = _english_score(bytes(b ^ byte for b in chunk))
                if score > best_score:
                    best_byte, best_score = byte, score
            key.append(best_byte)
        plaintext = _xor(data, bytes(key))
        results.append({
            "key_length": length,
            "key_hex": bytes(key).hex(),
            "key_text": bytes(key).decode("latin-1"),
            "plaintext": plaintext.decode("utf-8", errors="replace"),
            "score": round(_english_score(plaintext), 2),
            "printable_ratio": round(
                sum(32 <= b < 127 or b in (9, 10, 13) for b in plaintext) / max(1, len(plaintext)), 3
            ),
        })
    results.sort(key=lambda item: (item["printable_ratio"], item["score"]), reverse=True)
    return results


# ---------------------------------------------------------------------------
# decoding helper for tool input


def decode_input(data: str, encoding: str = "auto") -> bytes:
    text = (data or "").strip()
    if encoding == "hex":
        return bytes.fromhex(re.sub(r"[^0-9a-fA-F]", "", text))
    if encoding == "base64":
        return base64.b64decode(text)
    if encoding == "raw":
        return text.encode("latin-1")
    # auto: prefer hex when it is clean and even-length, then base64, then raw.
    hex_clean = re.sub(r"[^0-9a-fA-F]", "", text)
    if len(hex_clean) == len(text.replace(" ", "")) and len(hex_clean) % 2 == 0 and len(hex_clean) >= 2:
        return bytes.fromhex(hex_clean)
    try:
        return base64.b64decode(text, validate=True)
    except (binascii.Error, ValueError):
        return text.encode("latin-1")


def sha256_file(path: str) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()
