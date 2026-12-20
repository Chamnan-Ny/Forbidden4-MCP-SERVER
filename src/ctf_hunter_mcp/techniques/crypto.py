"""Cryptography techniques: encodings, XOR, classical ciphers, RSA, hashes."""

from __future__ import annotations

import base64
import binascii
import hashlib
import json
import math
import re
from pathlib import Path

from ..flags import decode_text, find_flags
from ..lcg_attack import (
    _decode_ciphertext,
    decrypt_lcg_ciphertext,
    extract_lcg_params,
    solve_truncated_lcg,
)
from .base import TechniqueContext, register, text_sources


def printable_ratio(value: str) -> float:
    if not value:
        return 0.0
    sample = value[:20_000]
    return sum(char.isprintable() or char in "\r\n\t" for char in sample) / len(sample)


COMMON_WORDS = ("flag", "ctf", "the", "and", "secret", "password", "key", "http", "hello")
BIG_INT_RE = re.compile(r"(?<![A-Za-z0-9])((?:0x[0-9a-fA-F]{8,})|(?:\d{20,}))(?![A-Za-z0-9])")
HASH_TOKEN_RE = re.compile(r"(?<![0-9A-Fa-f])([0-9A-Fa-f]{32}|[0-9A-Fa-f]{40}|[0-9A-Fa-f]{64}|[0-9A-Fa-f]{128})(?![0-9A-Fa-f])")
COMMON_PASSWORDS = [
    "password", "123456", "12345678", "qwerty", "admin", "letmein", "welcome",
    "monkey", "dragon", "football", "iloveyou", "master", "sunshine", "princess",
    "superman", "trustno1", "abc123", "passw0rd", "hello", "secret", "root",
    "toor", "kali", "ctf", "flag", "challenge", "guest", "test", "user", "changeme",
]


def _xor_score(data: bytes) -> float:
    if not data:
        return 0.0
    sample = data[:8192]
    text = sample.decode("latin-1", errors="ignore")
    score = sum(char.isprintable() or char in "\r\n\t" for char in text) / len(text) * 100
    lowered = text.lower()
    score += sum(4 for word in COMMON_WORDS if word in lowered)
    if find_flags(text):
        score += 200
    return score


def _single_byte_xor(data: bytes) -> list[tuple[int, bytes, float]]:
    results = []
    sample = data[:16_384]
    for key in range(256):
        decoded = bytes(byte ^ key for byte in sample)
        score = _xor_score(decoded)
        if score >= 90:
            results.append((key, decoded, score))
    results.sort(key=lambda item: item[2], reverse=True)
    return results[:5]


def _repeat_xor(data: bytes, key: bytes) -> bytes:
    return bytes(byte ^ key[index % len(key)] for index, byte in enumerate(data))


def _extract_named_ints(text: str) -> dict[str, int]:
    values: dict[str, int] = {}
    pattern = re.compile(
        r"(?i)\b(n|e|c|p|q|d|phi|modulus|exponent|ciphertext)\s*[=:]\s*(0x[0-9a-f]+|\d+)"
    )
    for match in pattern.finditer(text):
        name = match.group(1).lower()
        raw = match.group(2)
        try:
            values[name] = int(raw, 0)
        except ValueError:
            continue
    if "modulus" in values:
        values.setdefault("n", values["modulus"])
    if "ciphertext" in values:
        values.setdefault("c", values["ciphertext"])
    if "n" not in values or "c" not in values:
        big = [int(value, 0) for value in BIG_INT_RE.findall(text)]
        big = [value for value in big if value > 2**64]
        if len(big) >= 2:
            values.setdefault("n", max(big))
            values.setdefault("c", sorted(big)[-2] if len(big) == 2 else max(big[:-1]))
    values.setdefault("e", 65537)
    return values


def _pollard_rho(n: int, attempts: int = 30) -> int | None:
    if n % 2 == 0:
        return 2
    for seed in range(2, attempts + 2):
        x = y = seed
        d = 1
        c = seed
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = math.gcd(abs(x - y), n)
        if 1 < d < n:
            return d
    return None


def _fermat(n: int, iterations: int = 100_000) -> tuple[int, int] | None:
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


def _trial_factor(n: int, limit: int = 2_000_000) -> int | None:
    if n % 2 == 0:
        return 2
    for candidate in range(3, limit + 1, 2):
        if n % candidate == 0:
            return candidate
    return None


def _wiener(n: int, e: int) -> int | None:
    """Recover a small private exponent using continued fractions."""
    def cf(num: int, den: int):
        while den:
            q = num // den
            yield q
            num, den = den, num - q * den

    def convergents(terms):
        p0, q0, p1, q1 = 0, 1, 1, 0
        for term in terms:
            p1, p0 = term * p1 + p0, p1
            q1, q0 = term * q1 + q0, q1
            yield p1, q1

    for k, d in convergents(cf(e, n)):
        if k == 0 or d == 0:
            continue
        phi = (e * d - 1) // k if (e * d - 1) % k == 0 else 0
        if not phi:
            continue
        s = n - phi + 1
        discriminant = s * s - 4 * n
        if discriminant >= 0:
            root = math.isqrt(discriminant)
            if root * root == discriminant and (s + root) % 2 == 0:
                p = (s + root) // 2
                if p > 1 and n % p == 0:
                    return d
    return None


def _int_to_text(value: int) -> str:
    raw = value.to_bytes((value.bit_length() + 7) // 8 or 1, "big")
    for encoding in ("utf-8", "latin-1"):
        try:
            text = raw.decode(encoding)
            if printable_ratio(text) > 0.5:
                return text
        except UnicodeDecodeError:
            continue
    return raw.decode("latin-1", errors="replace")


def _rsa_attempt(values: dict[str, int]) -> dict:
    n = values.get("n")
    e = values.get("e", 65537)
    c = values.get("c")
    result: dict = {"n_bits": n.bit_length() if n else 0, "e": e, "attempts": []}
    if not n or not c:
        return result
    factors: tuple[int, int] | None = None
    if "p" in values and "q" in values:
        factors = (values["p"], values["q"])
        result["attempts"].append("supplied p,q")
    if factors is None and e in (3, 5, 17):
        root = round(c ** (1.0 / e))
        if root**e == c:
            result["attempts"].append("small-e integer root")
            result["plaintext"] = _int_to_text(root)
    if factors is None:
        p = _trial_factor(n)
        if p:
            factors = (p, n // p)
            result["attempts"].append("trial division")
    if factors is None:
        factors = _fermat(n)
        if factors:
            result["attempts"].append("Fermat")
    if factors is None:
        p = _pollard_rho(n)
        if p:
            factors = (p, n // p)
            result["attempts"].append("Pollard rho")
    if factors:
        p, q = factors
        if p * q == n and p > 1 and q > 1:
            phi = (p - 1) * (q - 1)
            try:
                d = pow(e, -1, phi)
                plaintext = _int_to_text(pow(c, d, n))
                result.update({"p": p, "q": q, "d": d, "plaintext": plaintext})
                result["attempts"].append("factor->private exponent->decrypt")
            except ValueError:
                result["attempts"].append("e not invertible modulo phi")
    if "plaintext" not in result:
        d = _wiener(n, e)
        if d:
            result.update({"d": d, "plaintext": _int_to_text(pow(c, d, n)), "attempts": ["Wiener"]})
    return result


@register(
    id="crypto.decode_chain",
    title="Recursive encoding decode",
    categories=["crypto", "misc", "web", "all"],
    priority=92,
    cost=1,
    always=True,
    description="Base64/base32/hex/URL/ROT13/binary/Base58 decoding with flag rescans.",
)
def crypto_decode_chain(ctx: TechniqueContext):
    candidates = []
    outputs = []
    seen = set()
    for source, text in text_sources(ctx):
        if not text.strip():
            continue
        for item in decode_text(text[:60_000], depth=2)[:40]:
            value = item["value"]
            if value in seen:
                continue
            seen.add(value)
            outputs.append({"source": source, "chain": item["chain"], "preview": value[:2000]})
            candidates.extend(ctx.scan_text(value, f"decode:{source}:{item['chain']}"))
            flags = find_flags(value, ctx.flag_regex, f"decode:{source}:{item['chain']}")
            for flag in flags:
                ctx.add_candidate(
                    flag["value"], source=flag["source"], method="decode_chain",
                    confidence=0.78, evidence=[{**flag, "chain": item["chain"]}],
                )
                candidates.append(flag)
    unique = {item["value"]: item for item in candidates}
    return ctx.result(
        "crypto.decode_chain",
        status="ok" if outputs else "no_signal",
        summary=f"Decoded {len(outputs)} variants; {len(unique)} candidate(s).",
        output={"variants": outputs[:40], "candidates": list(unique.values())[:20]},
        candidates=list(unique.values()),
    )


@register(
    id="crypto.aes_seed_oracle",
    title="AES known-plaintext seed oracle",
    categories=["crypto", "forensics", "reverse"],
    priority=91,
    cost=3,
    description=(
        "Find AES(known plaintext)=hexbc oracle pairs (including inside archives), "
        "brute small numeric seeds with sha256(str(seed))[:16] key derivation, and "
        "decrypt matching AES-ECB blobs with PKCS#7 unpadding."
    ),
)
def crypto_aes_seed_oracle(ctx: TechniqueContext):
    import hashlib
    import shutil
    import tarfile
    import zipfile

    from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

    oracle_re = re.compile(
        r"(?i)AES(?:\s*-\s*ECB|\s+ECB)?\s*\(\s*['\"]?([^)'\"\r\n]{1,64}?)\s*['\"]?\s*\)"
        r"\s*=\s*([0-9a-fA-F]{32,128})"
    )
    text_chunks: list[tuple[str, str]] = []
    blobs: list[tuple[str, bytes]] = []
    archive_texts: list[tuple[str, str]] = []
    archive_blobs: list[tuple[str, bytes]] = []

    for attachment in ctx.all_files():
        path = ctx.attachment_path(attachment)
        if not path.is_file():
            continue
        name = str(attachment.get("name") or path.name)
        size = path.stat().st_size
        if size > 8 * 1024 * 1024:
            continue
        try:
            data = path.read_bytes()
        except OSError:
            continue
        text_chunks.append((name, data.decode("latin-1", errors="ignore")))
        if len(data) >= 16 and len(data) % 16 == 0:
            blobs.append((name, data))
        if zipfile.is_zipfile(path):
            try:
                with zipfile.ZipFile(path) as archive:
                    for info in archive.infolist()[:100]:
                        if info.is_dir() or info.file_size > 4 * 1024 * 1024:
                            continue
                        try:
                            member = archive.read(info)
                        except (KeyError, RuntimeError, zipfile.BadZipFile):
                            continue
                        archive_texts.append(
                            (f"{name}!{info.filename}", member.decode("latin-1", errors="ignore"))
                        )
                        if len(member) >= 16 and len(member) % 16 == 0:
                            archive_blobs.append((f"{name}!{info.filename}", member))
            except (OSError, zipfile.BadZipFile):
                pass
        elif tarfile.is_tarfile(path):
            try:
                with tarfile.open(path, "r:*") as archive:
                    for member in archive.getmembers()[:100]:
                        if not member.isfile() or member.size > 4 * 1024 * 1024:
                            continue
                        handle = archive.extractfile(member)
                        if not handle:
                            continue
                        with handle:
                            payload = handle.read()
                        archive_texts.append(
                            (f"{name}!{member.name}", payload.decode("latin-1", errors="ignore"))
                        )
                        if len(payload) >= 16 and len(payload) % 16 == 0:
                            archive_blobs.append((f"{name}!{member.name}", payload))
            except (OSError, tarfile.TarError):
                pass

    oracle = None
    for source, text in [*text_chunks, *archive_texts]:
        match = oracle_re.search(text)
        if match:
            oracle = (source, match.group(1), match.group(2))
            break
    if oracle is None:
        return ctx.result(
            "crypto.aes_seed_oracle",
            status="no_signal",
            summary="No AES known-plaintext oracle pair found.",
        )
    oracle_source, plaintext_text, ciphertext_hex = oracle
    known = plaintext_text.encode("utf-8", errors="ignore")
    if len(known) < 16:
        known = known.ljust(16, b" ")
    known_block = known[:16]
    target = bytes.fromhex(ciphertext_hex)[:16]
    found_seed = None
    found_key = None
    search_limit = 1_000_000
    attempts = 0
    for seed in range(search_limit):
        if seed % 2048 == 0:
            ctx.check_active()
            remaining = ctx.seconds_left()
            if remaining is not None and remaining < 0.5:
                break
        key = hashlib.sha256(str(seed).encode()).digest()[:16]
        encryptor = Cipher(algorithms.AES(key), modes.ECB()).encryptor()
        candidate = encryptor.update(known_block) + encryptor.finalize()
        attempts += 1
        if candidate == target:
            found_seed = seed
            found_key = key
            break
    if found_key is None:
        ctx.add_finding(
            "aes_seed_oracle",
            "not_found",
            f"aes-seed-oracle:{oracle_source}",
            confidence=0.5,
            metadata={"attempts": attempts, "source": oracle_source},
        )
        return ctx.result(
            "crypto.aes_seed_oracle",
            status="no_signal",
            summary=f"AES oracle found but no seed < {attempts} matched.",
            output={"oracle_source": oracle_source, "attempts": attempts},
        )

    candidates: list[dict] = []
    decrypted_summaries: list[dict] = []
    for blob_source, data in [*blobs, *archive_blobs]:
        if len(data) < 16 or len(data) % 16 != 0:
            continue
        try:
            decryptor = Cipher(algorithms.AES(found_key), modes.ECB()).decryptor()
            plain = decryptor.update(data) + decryptor.finalize()
        except ValueError:
            continue
        unpadded = plain
        pad = plain[-1] if plain else 0
        if 1 <= pad <= 16 and plain[-pad:] == bytes([pad]) * pad:
            unpadded = plain[:-pad]
        text = unpadded.decode("latin-1", errors="ignore")
        if sum(char.isprintable() or char in "\r\n\t" for char in text) / max(1, len(text)) < 0.7:
            continue
        found = ctx.scan_text(text, f"aes-seed-oracle:{blob_source}:seed={found_seed}")
        candidates.extend(found)
        decrypted_summaries.append({
            "source": blob_source,
            "seed": found_seed,
            "plaintext_preview": text[:300],
            "candidates": len(found),
        })
        ctx.add_finding(
            "aes_seed_oracle",
            str(found_seed),
            f"aes-seed-oracle:{oracle_source}",
            confidence=0.9,
            metadata={
                "seed": found_seed,
                "key_hex": found_key.hex(),
                "oracle_source": oracle_source,
                "decrypted": blob_source,
                "preview": text[:300],
            },
        )
    unique = {item["value"]: item for item in candidates}
    return ctx.result(
        "crypto.aes_seed_oracle",
        status="ok",
        summary=(
            f"AES seed oracle matched seed={found_seed} after {attempts} tries; "
            f"{len(unique)} candidate(s)."
        ),
        output={
            "seed": found_seed,
            "key_hex": found_key.hex(),
            "oracle_source": oracle_source,
            "attempts": attempts,
            "decrypted": decrypted_summaries[:20],
        },
        candidates=list(unique.values()),
    )


@register(
    id="crypto.lcg_truncated",
    title="Truncated LCG lattice recovery",
    categories=["crypto", "misc", "forensics"],
    priority=97,
    cost=2,
    description=(
        "Parse truncated LCG parameters/readings (including inside archives or "
        "extracted workspace files), recover hidden low bits with LLL+CVP, and "
        "decrypt SHA-256/state-byte keystream ciphertexts."
    ),
)
def crypto_lcg_truncated(ctx: TechniqueContext):
    import tarfile
    import zipfile

    seen_paths: set[str] = set()
    sources: list[tuple[str, str]] = []

    def add_text(source: str, data: bytes) -> None:
        if len(data) > 8 * 1024 * 1024:
            return
        text = data.decode("utf-8", errors="replace")
        if "{" in text and "}" in text:
            sources.append((source, text))

    for attachment in ctx.all_files():
        path = ctx.attachment_path(attachment)
        if not path.is_file():
            continue
        try:
            key = str(path.resolve())
        except OSError:
            key = str(path)
        if key in seen_paths:
            continue
        seen_paths.add(key)
        try:
            data = path.read_bytes()
        except OSError:
            continue
        add_text(str(attachment.get("name") or path.name), data)
        if zipfile.is_zipfile(path):
            try:
                with zipfile.ZipFile(path) as archive:
                    for info in archive.infolist()[:100]:
                        if info.is_dir() or info.file_size > 4 * 1024 * 1024:
                            continue
                        try:
                            member = archive.read(info)
                        except (KeyError, RuntimeError, zipfile.BadZipFile):
                            continue
                        add_text(f"{attachment.get('name')}!{info.filename}", member)
            except (OSError, zipfile.BadZipFile):
                pass
        elif tarfile.is_tarfile(path):
            try:
                with tarfile.open(path, "r:*") as archive:
                    for member in archive.getmembers()[:100]:
                        if not member.isfile() or member.size > 4 * 1024 * 1024:
                            continue
                        handle = archive.extractfile(member)
                        if handle is None:
                            continue
                        with handle:
                            add_text(f"{attachment.get('name')}!{member.name}", handle.read())
            except (OSError, tarfile.TarError):
                pass
    # Extracted workspace artifacts from investigation bootstrap may not be in
    # ctx.all_files(); inspect small structured/text files directly.
    try:
        candidates = sorted(
            path for path in ctx.workspace.rglob("*")
            if path.is_file()
            and path.suffix.lower() in {".json", ".txt", ".py", ".log", ".md", ".csv", ".yaml", ".yml"}
            and path.stat().st_size <= 2 * 1024 * 1024
        )[:200]
    except OSError:
        candidates = []
    for path in candidates:
        try:
            key = str(path.resolve())
        except OSError:
            key = str(path)
        if key in seen_paths:
            continue
        seen_paths.add(key)
        try:
            add_text(path.name, path.read_bytes())
        except OSError:
            continue

    params = None
    source = ""
    for item_source, text in sources:
        found = extract_lcg_params(text)
        if found:
            params = found
            source = item_source
            break
    if not params:
        return ctx.result(
            "crypto.lcg_truncated",
            status="no_signal",
            summary="No truncated-LCG parameter JSON found.",
        )
    readings = [int(value) for value in params.get("readings") or []]
    leak_candidates = [int(params["leak_bits"])] if params.get("leak_bits") else []
    if not leak_candidates:
        from ..lcg_attack import _infer_leak_bits

        leak_candidates = _infer_leak_bits(
            int(params["modulus"]), readings, params.get("leak_bits")
        )
    solution = None
    errors: list[str] = []
    for leak_bits in leak_candidates:
        try:
            solution = solve_truncated_lcg(
                int(params["modulus"]),
                int(params["multiplier"]),
                int(params["increment"]),
                int(leak_bits),
                readings,
            )
            solution["leak_bits"] = int(leak_bits)
            break
        except Exception as exc:  # noqa: BLE001 - try next inferred width
            errors.append(f"leak_bits={leak_bits}: {type(exc).__name__}: {exc}")
    if solution is None:
        return ctx.result(
            "crypto.lcg_truncated",
            status="no_signal",
            summary="Parsed LCG parameters but lattice recovery failed.",
            output={"source": source, "errors": errors[:6]},
        )
    states = list(solution["states"])
    candidates_found: list[dict] = []
    decrypted: list[dict] = []
    ciphertext_hex = params.get("ciphertext")
    if ciphertext_hex is not None:
        ciphertext = _decode_ciphertext(ciphertext_hex)
        if ciphertext:
            for variant in decrypt_lcg_ciphertext(
                states[len(readings) - 1],
                params,
                ciphertext,
                configured_states=params.get("keystream_states"),
            ):
                plain = variant["plaintext"]
                text = plain.decode("utf-8", errors="replace")
                found = ctx.scan_text(
                    text,
                    f"lcg-truncated:{source}:{variant['mode']}:{variant['byteorder']}",
                )
                candidates_found.extend(found)
                decrypted.append({
                    "mode": variant["mode"],
                    "byteorder": variant["byteorder"],
                    "preview": text[:300],
                    "candidates": len(found),
                })
                if found:
                    break
            if not candidates_found:
                # Also scan raw bytes for formats that may contain control bytes.
                for variant in decrypt_lcg_ciphertext(
                    states[len(readings) - 1], params, ciphertext,
                    configured_states=params.get("keystream_states"),
                ):
                    found = ctx.scan_data(
                        variant["plaintext"],
                        f"lcg-truncated:{source}:{variant['mode']}:{variant['byteorder']}",
                    )
                    if found:
                        candidates_found.extend(found)
                        decrypted.append({
                            "mode": variant["mode"],
                            "byteorder": variant["byteorder"],
                            "candidates": len(found),
                        })
                        break
    ctx.add_finding(
        "lcg_truncated",
        str(solution["seed"]),
        f"lcg-truncated:{source}",
        confidence=0.9 if candidates_found else 0.7,
        metadata={
            "modulus": solution["modulus"],
            "multiplier": solution["multiplier"],
            "increment": solution["increment"],
            "leak_bits": solution["leak_bits"],
            "readings": len(readings),
            "future_states": [str(item) for item in states[len(readings):len(readings) + 6]],
            "decrypted": decrypted[:6],
        },
    )
    unique = {item["value"]: item for item in candidates_found}
    return ctx.result(
        "crypto.lcg_truncated",
        status="ok" if unique else "no_signal",
        summary=(
            f"Recovered truncated LCG seed via lattice CVP (leak_bits={solution['leak_bits']}); "
            f"{len(unique)} candidate(s)."
        ),
        output={
            "source": source,
            "seed": str(solution["seed"]),
            "leak_bits": solution["leak_bits"],
            "readings": len(readings),
            "decrypted": decrypted[:6],
        },
        candidates=list(unique.values()),
    )


@register(
    id="crypto.xor_single",
    title="Single-byte XOR brute force",
    categories=["crypto", "reverse", "misc"],
    priority=88,
    cost=2,
    description="Try all 256 single-byte XOR keys and rescore decoded output.",
)
def crypto_xor_single(ctx: TechniqueContext):
    candidates = []
    attempts = []
    for attachment in ctx.all_files():
        path = ctx.attachment_path(attachment)
        if not path.is_file() or path.stat().st_size > 8 * 1024 * 1024:
            continue
        data = path.read_bytes()
        if len(data) > 2_000_000:
            data = data[:2_000_000]
        for key, decoded, score in _single_byte_xor(data):
            source = f"xor:{attachment['name']}:key=0x{key:02x}"
            candidates.extend(ctx.scan_data(decoded, source))
            text = decoded.decode("latin-1", errors="ignore")
            attempts.append({"file": attachment["name"], "key": f"0x{key:02x}", "score": round(score, 2), "preview": text[:500]})
            ctx.add_finding(
                "xor_key", f"0x{key:02x}", source, confidence=0.65,
                metadata={"file": attachment["name"], "score": round(score, 2), "preview": text[:1000]},
            )
    # Also try an explicit key mentioned in the challenge text.
    joined = "\n".join(text for _, text in text_sources(ctx))
    key_match = re.search(r"(?i)(?:xor|key)\s*[=:]\s*['\"]?([A-Za-z0-9_\-]{1,32})", joined)
    if key_match:
        key = key_match.group(1).encode()
        for attachment in ctx.all_files()[:4]:
            path = ctx.attachment_path(attachment)
            if path.is_file() and path.stat().st_size <= 8 * 1024 * 1024:
                decoded = _repeat_xor(path.read_bytes(), key)
                candidates.extend(ctx.scan_data(decoded, f"xor-key:{attachment['name']}:{key_match.group(1)}"))
                attempts.append({"file": attachment["name"], "key": key_match.group(1), "mode": "repeating"})
    unique = {item["value"]: item for item in candidates}
    return ctx.result(
        "crypto.xor_single",
        status="ok" if attempts else "no_signal",
        summary=f"Tested XOR hypotheses; {len(unique)} candidate(s).",
        output={"attempts": attempts[:20]},
        candidates=list(unique.values()),
    )


@register(
    id="crypto.classical",
    title="Classical cipher sweep",
    categories=["crypto", "misc"],
    priority=84,
    cost=1,
    description="Caesar/ROT, Atbash, Morse, Bacon, and frequency hints.",
)
def crypto_classical(ctx: TechniqueContext):
    def atbash(text: str) -> str:
        return text.translate(str.maketrans(
            "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz",
            "ZYXWVUTSRQPONMLKJIHGFEDCBAzyxwvutsrqponmlkjihgfedcba",
        ))

    def caesar(text: str, shift: int) -> str:
        out = []
        for char in text:
            if char.isupper():
                out.append(chr((ord(char) - 65 + shift) % 26 + 65))
            elif char.islower():
                out.append(chr((ord(char) - 97 + shift) % 26 + 97))
            else:
                out.append(char)
        return "".join(out)

    def morse(text: str) -> str:
        table = {
            ".-": "A", "-...": "B", "-.-.": "C", "-..": "D", ".": "E", "..-.": "F",
            "--.": "G", "....": "H", "..": "I", ".---": "J", "-.-": "K", ".-..": "L",
            "--": "M", "-.": "N", "---": "O", ".--.": "P", "--.-": "Q", ".-.": "R",
            "...": "S", "-": "T", "..-": "U", "...-": "V", ".--": "W", "-..-": "X",
            "-.--": "Y", "--..": "Z", "-----": "0", ".----": "1", "..---": "2",
            "...--": "3", "....-": "4", ".....": "5", "-....": "6", "--...": "7",
            "---..": "8", "----.": "9", ".-.-.-": ".", "--..--": ",", "..--..": "?",
        }
        tokens = re.split(r"\s+", text.strip())
        if not tokens or not all(set(token) <= {".", "-", "/"} for token in tokens if token):
            return ""
        words = []
        current = []
        for token in tokens:
            if token == "/":
                words.append("".join(current))
                current = []
            elif token in table:
                current.append(table[token])
        if current:
            words.append("".join(current))
        return " ".join(words)

    def bacon(text: str) -> str:
        letters = re.sub(r"[^A-Za-z]", "", text).upper()
        if len(letters) < 10 or len(letters) % 5:
            return ""
        binary = "".join("1" if char in "AB" else "0" for char in letters)
        # Standard Bacon uses A/B groups.
        binary = "".join("1" if char == "B" else "0" for char in letters)
        out = []
        for index in range(0, len(binary), 5):
            value = int(binary[index:index + 5], 2)
            if value < 26:
                out.append(chr(65 + value))
        return "".join(out)

    candidates = []
    outputs = []
    for source, text in text_sources(ctx)[:6]:
        sample = text[:20_000]
        variants = [("atbash", atbash(sample))]
        variants.extend((f"caesar-{shift}", caesar(sample, shift)) for shift in range(1, 26))
        for method, value in variants:
            flags = find_flags(value, ctx.flag_regex, f"classical:{source}:{method}")
            for flag in flags:
                ctx.add_candidate(flag["value"], source=flag["source"], method=method, confidence=0.7, evidence=[flag])
                candidates.append(flag)
            outputs.append({"source": source, "method": method, "preview": value[:300]})
        m = morse(sample)
        if m:
            candidates.extend(ctx.scan_text(m, f"classical:{source}:morse"))
            outputs.append({"source": source, "method": "morse", "preview": m[:500]})
        b = bacon(sample)
        if b:
            candidates.extend(ctx.scan_text(b, f"classical:{source}:bacon"))
            outputs.append({"source": source, "method": "bacon", "preview": b[:500]})
    unique = {item["value"]: item for item in candidates}
    return ctx.result(
        "crypto.classical",
        status="ok" if outputs else "no_signal",
        summary=f"Swept classical ciphers; {len(unique)} candidate(s).",
        output={"variants": outputs[:30]},
        candidates=list(unique.values()),
    )


@register(
    id="crypto.rsa",
    title="RSA parameter recovery",
    categories=["crypto"],
    priority=90,
    cost=3,
    requires_network=False,
    description="Parse n/e/c from text, factor with trial division/Fermat/Pollard rho, then decrypt.",
)
def crypto_rsa(ctx: TechniqueContext):
    joined = "\n".join(text for _, text in text_sources(ctx))
    values = _extract_named_ints(joined)
    if not values.get("n") or not values.get("c"):
        return ctx.result(
            "crypto.rsa",
            status="no_signal",
            summary="No RSA modulus/ciphertext parameters found.",
            output={"parsed": {k: v for k, v in values.items() if k != "c"}},
        )
    result = _rsa_attempt(values)
    candidates = []
    if result.get("plaintext"):
        candidates.extend(ctx.scan_text(result["plaintext"], "rsa:recovered plaintext"))
        ctx.add_candidate(
            result["plaintext"][:512], source="rsa", method="rsa_decrypt",
            confidence=0.8, evidence=[{"result": {k: v for k, v in result.items() if k != "d"}}],
        )
    ctx.add_finding("rsa", f"{result.get('n_bits')} bits", "crypto.rsa", confidence=0.7,
                    metadata={k: (str(v) if k in ("p", "q", "d") else v) for k, v in result.items()})
    return ctx.result(
        "crypto.rsa",
        status="ok",
        summary=f"RSA {result.get('n_bits')} bits; attempts={result.get('attempts')}.",
        output=result,
        candidates=candidates,
    )


@register(
    id="crypto.hash_lookup",
    title="Hash identification and small dictionary lookup",
    categories=["crypto", "forensics"],
    priority=78,
    cost=1,
    description="Identify MD5/SHA hashes and test common passwords plus challenge-derived candidates.",
)
def crypto_hash_lookup(ctx: TechniqueContext):
    import time

    from ..flags import flag_prefix_from_regex

    sources = text_sources(ctx)
    joined = "\n".join(text for _, text in sources)
    hashes = list(dict.fromkeys(HASH_TOKEN_RE.findall(joined)))[:30]
    if not hashes:
        return ctx.result("crypto.hash_lookup", status="no_signal", summary="No hash-shaped tokens.")
    wordlist = list(COMMON_PASSWORDS)
    for _, text in sources[:1]:
        wordlist.extend(re.findall(r"[A-Za-z0-9_!@#$%^&*.-]{3,32}", text)[:400])
    # Also use words from text attachments (names, hints, comments), not only
    # the description, because many challenges hide the password clue there.
    for _, text in sources[1:4]:
        wordlist.extend(re.findall(r"[A-Za-z0-9_!@#$%^&*.-]{4,32}", text)[:200])
    candidates: list[dict] = []
    cracked: list[dict] = []
    remaining: dict[str, dict[str, str]] = {}
    algorithm_by_length = {32: "md5", 40: "sha1", 64: "sha256", 128: "sha512"}

    def record(value: str, algorithm: str, word: str) -> None:
        cracked.append({"hash": value, "algorithm": algorithm, "plaintext": word})
        candidates.extend(ctx.scan_text(word, f"hash:{algorithm}:{value[:12]}"))
        # A hash challenge commonly declares the flag shape as
        # ``PREFIX{password}`` in the attachment or regex. Substitute the
        # cracked password into that template and validate against the
        # challenge pattern.
        templates = {
            match.group(1)
            for match in re.finditer(
                r"(?i)([A-Za-z][A-Za-z0-9_]{1,30})\{(?:password|passwd|pass|pw)\}",
                joined,
            )
        }
        prefix = flag_prefix_from_regex(ctx.flag_regex)
        if prefix:
            templates.add(prefix)
        for tmpl_prefix in templates:
            candidates.extend(
                ctx.scan_text(
                    f"{tmpl_prefix}{{{word}}}",
                    f"hash:{algorithm}:{value[:12]}:flag",
                )
            )
        ctx.add_finding(
            "hash_crack",
            value,
            "crypto.hash_lookup",
            confidence=0.9,
            metadata={"algorithm": algorithm, "plaintext": word},
        )

    for value in hashes:
        algorithm = algorithm_by_length.get(len(value))
        if not algorithm:
            continue
        target = value.lower()
        matched = False
        for word in wordlist:
            if getattr(hashlib, algorithm)(word.encode("utf-8", "replace")).hexdigest() == target:
                record(value, algorithm, word)
                matched = True
                break
        if not matched:
            remaining.setdefault(algorithm, {})[target] = value

    wordlist_paths = (
        Path("/usr/share/wordlists/rockyou.txt"),
        Path("/wordlists/rockyou.txt"),
        Path("/usr/share/dict/words"),
    )
    deadline = time.monotonic() + 12.0
    left = ctx.seconds_left()
    if left is not None:
        deadline = min(deadline, time.monotonic() + max(1.0, left * 0.6))
    if remaining:
        for path in wordlist_paths:
            if not remaining or time.monotonic() >= deadline:
                break
            if not path.is_file():
                continue
            try:
                handle = path.open("rb")
            except OSError:
                continue
            with handle:
                for index, line in enumerate(handle, 1):
                    if index % 50000 == 0 and (
                        time.monotonic() >= deadline or ctx.closed
                    ):
                        break
                    password = line.rstrip(b"\r\n")
                    if not password or len(password) > 128:
                        continue
                    for algorithm in list(remaining):
                        digest = getattr(hashlib, algorithm)(password).hexdigest()
                        mapping = remaining[algorithm]
                        value = mapping.get(digest)
                        if value:
                            record(value, algorithm, password.decode("latin-1", "replace"))
                            mapping.pop(digest, None)
                            if not mapping:
                                remaining.pop(algorithm, None)
                    if not remaining:
                        break
    return ctx.result(
        "crypto.hash_lookup",
        status="ok" if hashes else "no_signal",
        summary=f"Identified {len(hashes)} hash token(s); cracked {len(cracked)}.",
        output={"hashes": hashes, "cracked": cracked},
        candidates=candidates,
    )


@register(
    id="crypto.jwt",
    title="Decode JWT claims",
    categories=["crypto", "web", "osint"],
    priority=76,
    cost=1,
    description="Base64url-decode JWT headers and claims and search them for flags or secrets.",
)
def crypto_jwt(ctx: TechniqueContext):
    joined = "\n".join(text for _, text in text_sources(ctx))
    tokens = list(dict.fromkeys(re.findall(r"\beyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\b", joined)))
    decoded = []
    candidates = []
    for token in tokens[:10]:
        parts = token.split(".")
        item = {"token_prefix": token[:32], "segments": []}
        for label, part in zip(("header", "payload"), parts[:2]):
            padded = part + "=" * ((4 - len(part) % 4) % 4)
            try:
                raw = base64.urlsafe_b64decode(padded)
                text = raw.decode("utf-8", errors="replace")
            except (binascii.Error, ValueError):
                continue
            item["segments"].append({"name": label, "value": text[:4000]})
            candidates.extend(ctx.scan_text(text, f"jwt:{label}"))
        decoded.append(item)
    return ctx.result(
        "crypto.jwt",
        status="ok" if decoded else "no_signal",
        summary=f"Decoded {len(decoded)} JWT(s).",
        output={"jwts": decoded},
        candidates=candidates,
    )


# --------------------------------------------------------------------------- #
# AES-ECB chosen-prefix oracle (metered services)
# --------------------------------------------------------------------------- #


def _ecb_oracle_signal(challenge: dict) -> bool:
    text = " ".join(
        str(challenge.get(key) or "")
        for key in ("name", "description", "hints_json", "category")
    ).lower()
    markers = (
        "ecb",
        "oracle",
        "chosen plaintext",
        "encryption service",
        "encrypt",
        "cipher",
        "nonce",
        "seal",
        "standing order",
        "byte-at-a-time",
        "block cipher",
    )
    return any(marker in text for marker in markers)


@register(
    id="crypto.ecb_oracle",
    title="AES-ECB prefix-oracle byte-at-a-time (packed + parallel)",
    categories=["crypto"],
    priority=86,
    cost=2,
    requires_network=True,
    description=(
        "Talk to a line-delimited JSON encryption oracle that returns "
        "AES-ECB(note || secret), measure block/secret length from ciphertext "
        "steps, then recover the secret with packed candidate blocks and "
        "parallel per-session token buckets."
    ),
)
def crypto_ecb_oracle(ctx: TechniqueContext):
    import os
    import time

    from ..ecb_oracle import (
        JsonLineOracle,
        OracleError,
        OracleTimeout,
        detect_block_size,
        estimate_attack,
        estimate_secret_length,
        parse_banner,
        parse_target,
        recover_parallel,
        strip_pkcs7,
    )
    from ..flags import find_flags

    target = str(ctx.challenge.get("target") or "").strip()
    if not target:
        return ctx.result(
            "crypto.ecb_oracle",
            status="skipped",
            summary="No target configured.",
            error="no target",
        )
    parsed = parse_target(target)
    if parsed is None:
        return ctx.result(
            "crypto.ecb_oracle",
            status="skipped",
            summary=f"Target is not a TCP/TLS endpoint: {target!r}",
            error="unsupported target",
        )
    if not _ecb_oracle_signal(ctx.challenge):
        return ctx.result(
            "crypto.ecb_oracle",
            status="no_signal",
            summary="Challenge text does not describe an encryption oracle.",
        )

    budget_seconds = max(10, int(getattr(ctx.settings, "technique_timeout_seconds", 120)))
    deadline = time.monotonic() + max(5, budget_seconds - 8)
    connect_timeout = min(20.0, max(5.0, budget_seconds / 4))
    clients: list[JsonLineOracle] = []
    try:
        try:
            first = JsonLineOracle.connect(
                parsed.host, parsed.port, tls=parsed.tls, timeout=connect_timeout
            )
        except OracleError as exc:
            message = str(exc)
            if "not JSON" in message or "could not infer" in message:
                return ctx.result(
                    "crypto.ecb_oracle",
                    status="no_signal",
                    summary="Endpoint answered, but it is not a JSON-line encryption oracle.",
                    error=message[:2000],
                )
            raise
        clients.append(first)
        banner = parse_banner(first.banner)
        cost = banner["cost"]
        if banner.get("adapter") is None:
            return ctx.result(
                "crypto.ecb_oracle",
                status="no_signal",
                summary="Banner does not expose an encrypt/note request template.",
                output={"banner": banner.get("text", "")[:4000]},
            )

        block_size = detect_block_size(first, max_probe=min(32, max(16, cost.block_size)))
        cost.block_size = block_size
        secret_len = estimate_secret_length(first, block_size)
        if secret_len <= 0 or secret_len > 4096:
            return ctx.result(
                "crypto.ecb_oracle",
                status="no_signal",
                summary=f"Unusable secret length estimate: {secret_len}",
                output={"block_size": block_size, "secret_len": secret_len},
            )

        max_slots = max(1, cost.max_note // block_size)
        candidates = 256
        sessions = 1
        slots = max_slots
        if secret_len > 8:
            # Split the alphabet across sessions and shrink each note so every
            # connection's own bucket is used. More sessions -> fewer blocks
            # per session -> shorter refill wait.
            sessions = 16
            slots = max(1, (candidates + sessions - 1) // sessions)
            sessions = min(24, max(1, (candidates + slots - 1) // slots))
            slots = min(slots, max_slots)
        estimate = estimate_attack(
            cost, secret_len, sessions=sessions, slots=slots
        )
        if estimate.get("wall_seconds") is not None:
            remaining = max(1.0, deadline - time.monotonic())
            while estimate["wall_seconds"] > remaining and sessions < 32:
                sessions += 4
                slots = max(1, (candidates + sessions - 1) // sessions)
                slots = min(slots, max_slots)
                sessions = min(32, max(1, (candidates + slots - 1) // slots))
                estimate = estimate_attack(
                    cost, secret_len, sessions=sessions, slots=slots
                )
            if estimate["wall_seconds"] > remaining + 5:
                return ctx.result(
                    "crypto.ecb_oracle",
                    status="skipped",
                    summary=(
                        "Oracle is feasible but would exceed this technique's "
                        f"{budget_seconds}s timeout; estimated "
                        f"{estimate['wall_seconds']}s with {sessions} sessions."
                    ),
                    output={"estimate": estimate, "banner": banner.get("text", "")[:2000]},
                    external_handoff={
                        "reason": "metered_oracle_timeout",
                        "target": target,
                        "secret_len": secret_len,
                        "block_size": block_size,
                        "sessions": sessions,
                        "hint": "Use the ecb-oracle skill or run_solver with a longer timeout.",
                    },
                )
        if cost.budget is not None and estimate.get("fits_budget") is False:
            return ctx.result(
                "crypto.ecb_oracle",
                status="skipped",
                summary=(
                    f"Estimated {estimate['notes']} notes exceeds the advertised "
                    f"budget of {cost.budget} {cost.budget_unit}."
                ),
                output={"estimate": estimate},
            )

        for _ in range(max(0, sessions - 1)):
            if time.monotonic() > deadline:
                break
            try:
                clients.append(
                    JsonLineOracle.connect(
                        parsed.host, parsed.port, tls=parsed.tls, timeout=connect_timeout
                    )
                )
            except (OSError, OracleError, OracleTimeout):
                break
        sessions = len(clients)

        result = recover_parallel(
            clients,
            secret_len,
            block_size=block_size,
            max_note=cost.max_note,
            slots=slots,
            deadline=deadline,
        )
        raw_text = result.text
        stripped = strip_pkcs7(result.secret, block_size).decode("utf-8", errors="replace")
        text = raw_text if find_flags(raw_text, ctx.flag_regex) else stripped
        candidates = ctx.scan_text(text, "ecb_oracle:recovered", decode=False)
        ctx.add_finding(
            "ecb_recovered_secret",
            result.secret.hex(),
            source="ecb_oracle:secret",
            confidence=0.95,
            metadata={
                "cipher": banner.get("cipher", ""),
                "block_size": block_size,
                "secret_len": secret_len,
                "sessions": sessions,
                "calls": result.calls,
                "tokens": result.tokens,
                "elapsed_seconds": round(result.elapsed_seconds, 2),
                "sha256": __import__("hashlib").sha256(result.secret).hexdigest(),
                "opsec": "recovered from an authorized challenge endpoint",
            },
        )
        return ctx.result(
            "crypto.ecb_oracle",
            status="ok",
            summary=(
                f"Recovered {result.recovered} bytes from the ECB oracle in "
                f"{result.elapsed_seconds:.1f}s using {sessions} session(s); "
                f"{len(candidates)} candidate(s)."
            ),
            output={
                "banner": {
                    "cipher": banner.get("cipher", ""),
                    "filed_as": banner.get("filed_as", ""),
                    "budget": banner.get("budget"),
                    "budget_unit": banner.get("budget_unit"),
                    "max_note": banner.get("max_note"),
                },
                "block_size": block_size,
                "secret_len": secret_len,
                "estimate": estimate,
                "result": result.as_dict(),
                "recovered_text": text[:20_000],
            },
            candidates=candidates,
            findings=[
                {
                    "kind": "ecb_recovery_metrics",
                    "value": f"{result.recovered}b/{result.calls}calls/{sessions}sessions",
                    "metadata": {
                        "block_size": block_size,
                        "elapsed_seconds": round(result.elapsed_seconds, 2),
                        "truncated": result.recovered < secret_len,
                    },
                }
            ],
        )
    except OracleTimeout as exc:
        partial = getattr(exc, "partial", b"") or b""
        if partial:
            ctx.add_finding(
                "ecb_partial_secret",
                partial.hex(),
                source="ecb_oracle:partial",
                confidence=0.5,
                metadata={"recovered": len(partial), "secret_len": secret_len},
            )
        return ctx.result(
            "crypto.ecb_oracle",
            status="timeout",
            summary=f"Timed out after {len(partial)} bytes.",
            output={"partial_hex": partial.hex()},
            error=str(exc),
        )
    except (OracleError, OSError, ValueError) as exc:
        return ctx.result(
            "crypto.ecb_oracle",
            status="failed",
            summary=f"ECB oracle attack failed: {type(exc).__name__}",
            error=str(exc)[:4000],
        )
    finally:
        for client in clients:
            try:
                client.close()
            except OSError:
                pass


# --------------------------------------------------------------------------- #
# ECDH confirmation oracle / invalid-curve CRT
# --------------------------------------------------------------------------- #


def _ecdh_oracle_signal(challenge: dict) -> bool:
    text = " ".join(
        str(challenge.get(key) or "")
        for key in ("name", "description", "hints_json", "category", "target")
    ).lower()
    markers = (
        "ecdh", "elliptic", "short weierstrass", "weierstrass", "invalid curve",
        "confirmation", "shared secret", "clearing desk", "desk", "settle",
        "small order", "point order", "order of a point", "generator",
    )
    return any(marker in text for marker in markers)


@register(
    id="crypto.ecdh_oracle",
    title="ECDH confirmation-oracle invalid-curve CRT (live desk)",
    categories=["crypto"],
    priority=90,
    cost=3,
    requires_network=True,
    description=(
        "Drive a line-delimited JSON ECDH desk that accepts arbitrary points "
        "and returns a confirmation derived from d*P. Parse the curve from "
        "help, search a fixed confirmation tag, generate small-order invalid "
        "curve points with Sage, recover d mod r, CRT the static key, and "
        "settle. Falls back to the null-divisibility oracle when the tag is "
        "unknown."
    ),
)
def crypto_ecdh_oracle(ctx: TechniqueContext):
    from ..ecdh_oracle import run_attack

    target = str(ctx.challenge.get("target") or "").strip()
    if not target:
        return ctx.result(
            "crypto.ecdh_oracle",
            status="skipped",
            summary="No target configured.",
            error="no target",
        )
    if not _ecdh_oracle_signal(ctx.challenge):
        return ctx.result(
            "crypto.ecdh_oracle",
            status="no_signal",
            summary="Challenge text does not describe an ECDH confirmation desk.",
        )
    budget = max(20, int(getattr(ctx.settings, "technique_timeout_seconds", 180)))
    workspace = ctx.workspace
    workspace.mkdir(parents=True, exist_ok=True)
    cache = workspace / "ecdh_points.json"
    try:
        result = run_attack(
            target,
            points_path=cache,
            timeout=max(15.0, float(budget) - 8.0),
            tag_search_seconds=min(90.0, max(10.0, budget / 3.0)),
            max_queries=40,
        )
    except Exception as exc:  # noqa: BLE001 - technique failures must be reported
        return ctx.result(
            "crypto.ecdh_oracle",
            status="failed",
            summary=f"ECDH oracle attack failed: {type(exc).__name__}",
            error=str(exc)[:4000],
        )
    payload = result.as_dict()
    if result.ok and result.flag:
        candidate = ctx.scan_text(
            result.flag, "ecdh_oracle:settle", decode=False
        )
        ctx.add_finding(
            "ecdh_static_key_recovered",
            format(result.d, "x"),
            source="ecdh_oracle:settle",
            confidence=0.95,
            metadata={
                "queries_used": result.queries_used,
                "residues": result.residues,
                "null_primes": result.null_primes,
                "settle": result.settle_response,
                "opsec": "recovered from an authorized challenge endpoint",
            },
        )
        return ctx.result(
            "crypto.ecdh_oracle",
            status="ok",
            summary=(
                f"Recovered the static key with {result.queries_used} handshakes "
                f"and settled for {result.flag}."
            ),
            output=payload,
            candidates=candidate,
            findings=[
                {
                    "kind": "ecdh_attack_metrics",
                    "value": f"{result.queries_used} queries",
                    "metadata": {
                        "residues": result.residues,
                        "tag_found": bool(result.tag_hex),
                    },
                }
            ],
        )
    status = "no_signal"
    if result.status == "failed":
        status = "failed"
    return ctx.result(
        "crypto.ecdh_oracle",
        status=status,
        summary=result.summary,
        output=payload,
        error="" if status != "failed" else result.summary,
        external_handoff=(
            {
                "reason": "ecdh_confirmation_tag_unknown",
                "target": target,
                "queries_used": result.queries_used,
                "residues": result.residues,
                "hint": (
                    "Run tag_search with a wordlist/mask or supply the fixed "
                    "confirmation tag, then call ecdh_oracle_attack(tag_hex=...)."
                ),
            }
            if not result.tag_hex and result.residues
            else None
        ),
    )
