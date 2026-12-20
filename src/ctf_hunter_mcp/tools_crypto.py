"""MCP tools for RSA and repeating-key XOR attacks."""

from __future__ import annotations

import logging
import math
from typing import Any

from . import crypto_attacks as ca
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
            value=value[:1000],
            source="rsa_attack",
            confidence=0.85,
            metadata=metadata,
        )
    except Exception:
        LOG.debug("could not record RSA finding", exc_info=True)


@mcp.tool()
def rsa_attack(
    challenge_id: str = "",
    n: Any = None,
    e: Any = 65537,
    c: Any = None,
    p: Any = None,
    q: Any = None,
    d: Any = None,
    phi: Any = None,
    n2: Any = None,
    e2: Any = None,
    c2: Any = None,
    broadcast_moduli: list[Any] | None = None,
    broadcast_ciphertexts: list[Any] | None = None,
    broadcast_e: Any = None,
    timeout: float = 15.0,
) -> dict[str, Any]:
    """Run the standard RSA attacks and decrypt when a factor is recovered.

    Supports supplied ``p``/``q``/``phi``/``d``, small-exponent integer roots,
    Fermat (close primes), Pollard p-1, Pollard rho, Wiener (small d), a
    common-modulus pair (``n2``/``e2``/``c2``), and Håstad broadcast
    (``broadcast_moduli`` + ``broadcast_ciphertexts``). Values accept decimal,
    ``0x`` hex, or underscore-separated integers.
    """
    try:
        values = {
            "n": ca.parse_int(n), "e": ca.parse_int(e), "c": ca.parse_int(c),
            "p": ca.parse_int(p), "q": ca.parse_int(q), "d": ca.parse_int(d),
            "phi": ca.parse_int(phi),
        }
        attempts: list[str] = []
        factors: tuple[int, int] | None = None
        modulus = values["n"]
        exponent = values["e"] or 65537
        ciphertext = values["c"]
        private_d = values["d"]
        notes: list[str] = []

        if values["p"] and values["q"]:
            factors = (values["p"], values["q"])
            attempts.append("supplied p,q")
        elif values["phi"] and modulus:
            factors = ca.factor_from_phi(modulus, values["phi"])
            if factors:
                attempts.append("factored from supplied phi")
        elif values["d"] and modulus and exponent:
            factors = ca.factor_from_d(modulus, exponent, values["d"])
            if factors:
                attempts.append("factored from leaked d")

        # Common-modulus attack is independent of factoring n.
        common_message = None
        n2v, e2v, c2v = ca.parse_int(n2), ca.parse_int(e2), ca.parse_int(c2)
        if modulus and ciphertext and n2v == modulus and c2v and e2v:
            common_message = ca.gcd_attack(modulus, ciphertext, exponent, n2v, c2v, e2v)
            if common_message is not None:
                attempts.append("common modulus gcd attack")

        broadcast_message = None
        if broadcast_moduli and broadcast_ciphertexts:
            pairs = [
                (ca.parse_int(nv), ca.parse_int(cv))
                for nv, cv in zip(broadcast_moduli, broadcast_ciphertexts)
            ]
            pairs = [(nv, cv) for nv, cv in pairs if nv and cv]
            be = ca.parse_int(broadcast_e) or exponent
            broadcast_message = ca.hastad_attack(pairs, be)
            if broadcast_message is not None:
                attempts.append(f"Hastad broadcast e={be}")

        # Small-e integer root needs no factorisation.
        root_message = None
        if ciphertext and exponent <= 11:
            root = ca._integer_nth_root(ciphertext, exponent)
            if root**exponent == ciphertext:
                root_message = root
                attempts.append(f"small-e integer root e={exponent}")

        if factors is None and modulus and modulus > 1:
            factor = ca.trial_factor(modulus, limit=200_000)
            if factor:
                factors = (factor, modulus // factor)
                attempts.append("trial division")
        if factors is None and modulus and modulus > 1:
            factors = ca.fermat_factor(modulus, iterations=500_000)
            if factors:
                attempts.append("Fermat close primes")
        if factors is None and modulus and modulus > 1:
            factor = ca.pollard_pm1(modulus)
            if factor:
                factors = (factor, modulus // factor)
                attempts.append("Pollard p-1")
        if factors is None and modulus and modulus > 1:
            factor = ca.pollard_rho(modulus, timeout=timeout)
            if factor:
                factors = (factor, modulus // factor)
                attempts.append("Pollard rho")

        if private_d is None and modulus and exponent:
            wiener_d = ca.wiener_attack(modulus, exponent)
            if wiener_d:
                private_d = wiener_d
                attempts.append("Wiener small-d")

        if factors:
            pv, qv = factors
            if pv * qv != modulus:
                notes.append("recovered factors do not multiply to n")
                factors = None
            else:
                if private_d is None:
                    try:
                        private_d = pow(exponent, -1, (pv - 1) * (qv - 1))
                        attempts.append("derived d from phi")
                    except ValueError:
                        notes.append("e is not invertible modulo phi")

        plaintext: dict[str, Any] | None = None
        if root_message is not None:
            plaintext = ca.int_to_text(root_message)
        elif broadcast_message is not None:
            plaintext = ca.int_to_text(broadcast_message)
        elif common_message is not None:
            plaintext = ca.int_to_text(common_message)
        elif ciphertext and modulus and private_d:
            try:
                plaintext = ca.int_to_text(pow(ciphertext, private_d, modulus))
                attempts.append("decrypted with d")
            except Exception as exc:  # noqa: BLE001
                notes.append(f"decrypt failed: {exc}")

        result = {
            "ok": bool(factors or plaintext or attempts),
            "n_bits": modulus.bit_length() if modulus else 0,
            "e": exponent,
            "attempts": attempts,
            "factors": {"p": factors[0], "q": factors[1]} if factors else None,
            "d": str(private_d) if private_d else "",
            "plaintext": plaintext,
            "notes": notes,
            "hint": "" if plaintext else "Try factoring n in the solver sandbox with SageMath/yafu, or check for a padding oracle.",
        }
        if plaintext and plaintext.get("text"):
            _record(challenge_id, "rsa_plaintext", plaintext["text"], {
                "attempts": attempts,
                "n_bits": result["n_bits"],
                "factors": result["factors"],
            })
        return result
    except Exception as exc:
        LOG.exception("rsa_attack failed")
        return _error("rsa_attack_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def xor_crack(
    data: str,
    encoding: str = "auto",
    key_lengths: list[int] | None = None,
    max_key: int = 40,
    top: int = 8,
    challenge_id: str = "",
) -> dict[str, Any]:
    """Break repeating-key XOR by Hamming distance and frequency scoring.

    ``encoding`` is ``auto``, ``hex``, ``base64``, or ``raw``. Supply
    ``key_lengths`` when the key size is known; otherwise lengths up to
    ``max_key`` are ranked. Each result includes the key and the plaintext.
    """
    try:
        raw = ca.decode_input(data, encoding)
        if not raw:
            raise ValueError("decoded input is empty")
        results = ca.crack_repeating_xor(raw, key_lengths=key_lengths, max_key=max(1, min(int(max_key), 256)))
        results = results[: max(1, min(int(top), 20))]
        best = results[0] if results else None
        if best and challenge_id and best.get("plaintext"):
            _record(challenge_id, "xor_plaintext", best["plaintext"], {
                "key_hex": best.get("key_hex"),
                "key_length": best.get("key_length"),
            })
        return {
            "ok": bool(results),
            "data_bytes": len(raw),
            "count": len(results),
            "results": results,
            "best": best,
            "hint": "" if results else "Try a known crib or check whether the data is single-byte XOR instead.",
        }
    except Exception as exc:
        LOG.exception("xor_crack failed")
        return _error("xor_crack_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def hash_extend(
    hash_type: str,
    message: str,
    digest: str,
    append: str,
    key_lengths: list[int] | None = None,
    max_key_length: int = 64,
    encoding: str = "raw",
    challenge_id: str = "",
) -> dict[str, Any]:
    """Forge a length-extended hash for MD5, SHA-1, or SHA-256.

    Given a valid ``message``/``digest`` pair for ``hash(secret || message)``,
    append data and recompute the digest without knowing the secret. Every
    guessed secret length produces a different forged message; try each one
    against the target. ``encoding`` is ``raw``, ``hex``, or ``base64`` for
    ``message`` and ``append``.
    """
    try:
        from . import hash_extend as hx

        message_bytes = ca.decode_input(message, encoding) if encoding != "raw" else message.encode("latin-1")
        append_bytes = ca.decode_input(append, encoding) if encoding != "raw" else append.encode("latin-1")
        variants = hx.brute(
            hash_type,
            message_bytes,
            digest,
            append_bytes,
            key_lengths=key_lengths,
            max_key_length=max(0, min(int(max_key_length), 256)),
        )
        if challenge_id and variants:
            _record(challenge_id, "hash_extend", variants[0]["digest"], {
                "hash": hash_type,
                "variants": len(variants),
            })
        return {
            "ok": bool(variants),
            "hash": hash_type.lower(),
            "count": len(variants),
            "variants": variants,
            "hint": "" if variants else "Check the digest length and hash type; MD5/SHA1/SHA256 only.",
        }
    except Exception as exc:
        LOG.exception("hash_extend failed")
        return _error("hash_extend_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def aes_crypt(
    data: str,
    key: str = "",
    iv: str = "",
    mode: str = "CBC",
    action: str = "decrypt",
    data_encoding: str = "hex",
    key_encoding: str = "hex",
    iv_encoding: str = "hex",
    pad: bool = True,
    unpad: bool = True,
    challenge_id: str = "",
) -> dict[str, Any]:
    """Encrypt/decrypt AES (ECB/CBC/CTR/CFB/OFB) or analyse block structure.

    Encodings are ``hex``, ``base64``, ``raw``, or ``auto``. With no ``key`` the
    tool only reports block size, repeated blocks, and an ECB hint. PKCS#7
    padding is applied on encrypt when ``pad`` is true and removed on decrypt
    when ``unpad`` is true.
    """
    try:
        from Crypto.Cipher import AES
        from Crypto.Util.Padding import pad as pkcs7_pad, unpad as pkcs7_unpad

        raw = ca.decode_input(data, data_encoding)
        blocks = [raw[i:i + 16] for i in range(0, len(raw), 16)]
        complete = [block for block in blocks if len(block) == 16]
        duplicates = len(complete) - len({block for block in complete})
        analysis = {
            "bytes": len(raw),
            "block_size_guess": 16 if len(raw) >= 16 else len(raw),
            "blocks": len(complete),
            "repeated_blocks": duplicates,
            "ecb_suspected": duplicates > 0,
        }
        if not key:
            return {"ok": True, "analysis": analysis, "hint": "Repeated 16-byte blocks strongly suggest ECB."}

        key_bytes = ca.decode_input(key, key_encoding)
        iv_bytes = ca.decode_input(iv, iv_encoding) if iv else b""
        mode_name = (mode or "CBC").upper()
        action_name = (action or "decrypt").lower()

        if mode_name == "ECB":
            cipher = AES.new(key_bytes, AES.MODE_ECB)
        elif mode_name in {"CBC", "CTR", "CFB", "OFB"}:
            mode_value = {
                "CBC": AES.MODE_CBC,
                "CTR": AES.MODE_CTR,
                "CFB": AES.MODE_CFB,
                "OFB": AES.MODE_OFB,
            }[mode_name]
            if mode_name == "CTR":
                cipher = AES.new(key_bytes, mode_value, nonce=iv_bytes)
            else:
                cipher = AES.new(key_bytes, mode_value, iv=iv_bytes)
        else:
            raise ValueError(f"unsupported mode: {mode_name}")

        if action_name == "encrypt":
            payload = pkcs7_pad(raw, AES.block_size) if pad else raw
            output = cipher.encrypt(payload)
            notes: list[str] = []
        elif action_name == "decrypt":
            output = cipher.decrypt(raw)
            notes = []
            if unpad:
                try:
                    output = pkcs7_unpad(output, AES.block_size)
                except ValueError:
                    notes.append("PKCS#7 unpadding failed; returning raw plaintext")
        else:
            raise ValueError("action must be encrypt or decrypt")

        text = ""
        try:
            candidate = output.decode("utf-8")
            if all(ch in __import__("string").printable for ch in candidate):
                text = candidate
        except UnicodeDecodeError:
            pass
        if challenge_id and text:
            _record(challenge_id, "aes_plaintext", text, {
                "mode": mode_name,
                "action": action_name,
            })
        return {
            "ok": True,
            "mode": mode_name,
            "action": action_name,
            "analysis": analysis,
            "output_hex": output.hex(),
            "output_base64": __import__("base64").b64encode(output).decode(),
            "output_text": text,
            "notes": notes,
        }
    except Exception as exc:
        LOG.exception("aes_crypt failed")
        return _error("aes_crypt_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def ecdsa_nonce_reuse(
    n: Any,
    r: Any,
    s1: Any,
    z1: Any,
    s2: Any = None,
    z2: Any = None,
    k: Any = None,
    challenge_id: str = "",
) -> dict[str, Any]:
    """Recover an ECDSA/DSA private key from a reused or known nonce.

    Supply two signatures ``(r, s1, z1)`` and ``(r, s2, z2)`` that share a
    nonce, or the known ``k`` with one signature. ``z`` is the hash of the
    signed message reduced modulo ``n``. Values accept decimal or ``0x`` hex.
    """
    try:
        from . import signatures

        if k not in (None, ""):
            result = signatures.recover_from_known_nonce(n, r, s1, z1, k)
            mode = "known-nonce"
        else:
            if s2 in (None, "") or z2 in (None, ""):
                raise ValueError("supply s2 and z2, or a known k")
            result = signatures.recover_from_reused_nonce(n, r, s1, z1, s2, z2)
            mode = "reused-nonce"
        d = result["d"]
        if challenge_id and d:
            _record(challenge_id, "ecdsa_private_key", hex(d), {
                "mode": mode,
                "n_bits": int(n).bit_length() if isinstance(n, int) else 0,
            })
        return {
            "ok": True,
            "mode": mode,
            "k": str(result["k"]),
            "d": str(d),
            "d_hex": hex(d),
            "n": str(result["n"]),
            "verified": result.get("verified", False),
            "hint": "" if result.get("verified") else "Double-check z (hash reduced mod n) and that both signatures use the same key/nonce.",
        }
    except Exception as exc:
        LOG.exception("ecdsa_nonce_reuse failed")
        return _error("ecdsa_nonce_reuse_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def rsa_batch_gcd(
    moduli: list[Any],
    exponents: list[Any] | None = None,
    ciphertexts: list[Any] | None = None,
    challenge_id: str = "",
) -> dict[str, Any]:
    """Factor RSA moduli that share a prime (batch GCD).

    Pass a list of moduli from a key set. Any pair with a non-trivial GCD is
    factored; when matching ``exponents``/``ciphertexts`` are supplied, each
    affected ciphertext is decrypted.
    """
    try:
        values = [ca.parse_int(item) for item in moduli]
        values = [value for value in values if value and value > 1]
        if len(values) < 2:
            raise ValueError("need at least two moduli")
        exponents_list = [ca.parse_int(item) or 65537 for item in (exponents or [])]
        ciphertexts_list = [ca.parse_int(item) for item in (ciphertexts or [])]
        results = []
        seen = set()
        for i in range(len(values)):
            for j in range(i + 1, len(values)):
                if i in seen and j in seen:
                    continue
                g = math.gcd(values[i], values[j])
                if 1 < g < values[i]:
                    for index in (i, j):
                        if index in seen:
                            continue
                        n = values[index]
                        p = g if n % g == 0 else math.gcd(n, g)
                        if not (1 < p < n):
                            continue
                        q = n // p
                        exponent = exponents_list[index] if index < len(exponents_list) else 65537
                        entry = {
                            "index": index,
                            "n": str(n),
                            "p": str(p),
                            "q": str(q),
                            "e": exponent,
                            "plaintext": None,
                        }
                        if index < len(ciphertexts_list) and ciphertexts_list[index]:
                            try:
                                d = pow(exponent, -1, (p - 1) * (q - 1))
                                entry["plaintext"] = ca.int_to_text(pow(ciphertexts_list[index], d, n))
                                entry["d"] = str(d)
                            except ValueError:
                                entry["note"] = "e is not invertible modulo phi"
                        results.append(entry)
                        seen.add(index)
        if challenge_id and results:
            _record(challenge_id, "rsa_batch_gcd", f"{len(results)} moduli factored", {
                "count": len(results),
            })
        return {
            "ok": bool(results),
            "moduli": len(values),
            "factored": len(results),
            "results": results,
            "hint": "" if results else "No shared prime found in this set.",
        }
    except Exception as exc:
        LOG.exception("rsa_batch_gcd failed")
        return _error("rsa_batch_gcd_failed", f"{type(exc).__name__}: {exc}")
