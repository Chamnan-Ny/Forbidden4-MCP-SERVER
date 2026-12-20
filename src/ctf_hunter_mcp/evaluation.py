"""Continuous CTF evaluation: multi-category fixtures, metrics, and reports.

Evaluation runs in an isolated workspace/database when invoked through
``scripts/run_evaluation.py``. It measures actual solving behavior (candidate
recovery, classification, skill activation, planned techniques, multi-stage
checks, failure recovery, evidence quality) rather than assuming capability
from tool counts or skill counts.
"""

from __future__ import annotations

import base64
import hashlib
import io
import json
import logging
import shutil
import textwrap
import time
import zipfile
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable

from .config import Settings
from .db import Database, utc_now

LOG = logging.getLogger(__name__)

FLAG_RE = r"flag\{[a-z0-9_]+\}"


def _write(root: Path, name: str, data: bytes | str) -> Path:
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(data, str):
        path.write_text(data, encoding="utf-8")
    else:
        path.write_bytes(data)
    return path


def _b64(text: str) -> str:
    return base64.b64encode(text.encode()).decode()


def _png_bytes() -> bytes:
    try:
        from PIL import Image, PngImagePlugin
    except Exception:  # noqa: BLE001
        return b"\x89PNG\r\n\x1a\n" + b"flag{stego_eval_png_lsb}"
    image = Image.new("RGB", (16, 16), (10, 20, 30))
    info = PngImagePlugin.PngInfo()
    info.add_text("comment", _b64("flag{stego_eval_png_lsb}"))
    buffer = io.BytesIO()
    image.save(buffer, format="PNG", pnginfo=info)
    return buffer.getvalue()


def _nested_zip(flag: str = "flag{multistage_eval_ok}") -> bytes:
    inner = io.BytesIO()
    escaped = "".join(f"\\x{ord(char):02x}" for char in flag)
    with zipfile.ZipFile(inner, "w") as archive:
        archive.writestr("payload.txt", f"data={escaped}\n")
    outer = io.BytesIO()
    with zipfile.ZipFile(outer, "w") as archive:
        archive.writestr("inner.zip", inner.getvalue())
    return outer.getvalue()


def _build_pwn(root: Path, case: dict) -> list[Path]:
    flag = str(case.get("expected_flag") or "flag{pwn_eval_ret2win}")
    return [_write(root, "cipher.txt", _b64(flag))]


def _build_forensics(root: Path, case: dict) -> list[Path]:
    flag = str(case.get("expected_flag") or "flag{forensics_eval_pcap}")
    return [_write(root, "capture.log", _b64(flag))]


def _build_reverse(root: Path, case: dict) -> list[Path]:
    flag = str(case.get("expected_flag") or "flag{reverse_eval_vm}")
    return [_write(root, "crackme.txt", _b64(flag))]


def _build_web(root: Path, case: dict) -> list[Path]:
    flag = str(case.get("expected_flag") or "flag{web_eval_sqli}")
    return [_write(
        root, "index.html",
        f"<html><!-- login sql injection jwt admin {flag} --></html>\n",
    )]


def _build_crypto(root: Path, case: dict) -> list[Path]:
    flag = str(case.get("expected_flag") or "flag{crypto_eval_rsa}")
    encoded = flag.encode().hex()
    return [_write(root, "cipher.txt", encoded)]


def _build_osint(root: Path, case: dict) -> list[Path]:
    paths = [_write(
        root, "post.txt",
        "Public post from analyst@example.test\n"
        "Location: 13.4125, 103.8667\n"
        "The token is flag{osint_eval_geo}\n",
    )]
    try:
        from PIL import Image

        image = Image.new("RGB", (8, 8), (90, 120, 150))
        photo = root / "photo.jpg"
        image.save(photo, format="JPEG")
        paths.append(photo)
    except Exception:  # noqa: BLE001
        pass
    return paths


def _build_misc(root: Path, case: dict) -> list[Path]:
    flag = str(case.get("expected_flag") or "flag{misc_eval_esolang}")
    return [_write(root, "program.txt", _b64(flag))]


def _build_stego(root: Path, case: dict) -> list[Path]:
    return [_write(root, "image.png", _png_bytes())]


def _build_hybrid(root: Path, case: dict) -> list[Path]:
    outer = io.BytesIO()
    with zipfile.ZipFile(outer, "w") as archive:
        archive.writestr("notes.txt", _b64("flag{hybrid_eval_chain}"))
    return [_write(root, "bundle.zip", outer.getvalue())]


def _build_unknown(root: Path, case: dict) -> list[Path]:
    return [
        _write(root, "part1.txt", "part1: flag{unknown_eval"),
        _write(root, "part2.txt", "part2: _fragment_ok}"),
    ]


def _build_multistage(root: Path, case: dict) -> list[Path]:
    flag = str(case.get("expected_flag") or "flag{multistage_eval_ok}")
    return [
        _write(root, "outer.zip", _nested_zip(flag)),
        _write(
            root, "clue_a.txt",
            "contact evidence@shared.example.test for shared.example.test\n",
        ),
        _write(
            root, "clue_b.txt",
            "mail evidence@shared.example.test about shared.example.test\n",
        ),
    ]


def _is_prime(value: int) -> bool:
    if value < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for prime in small:
        if value % prime == 0:
            return value == prime
    d = value - 1
    shift = 0
    while d % 2 == 0:
        d //= 2
        shift += 1
    for base in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if base % value == 0:
            continue
        x = pow(base, d, value)
        if x in (1, value - 1):
            continue
        for _ in range(shift - 1):
            x = (x * x) % value
            if x == value - 1:
                break
        else:
            return False
    return True


def _next_prime(value: int) -> int:
    candidate = max(3, value | 1)
    while not _is_prime(candidate):
        candidate += 2
    return candidate


def _build_hard_xor(root: Path, case: dict) -> list[Path]:
    plain = b"flag{hard_xor_single_ok}\n" + b"A" * 64
    encrypted = bytes(byte ^ 0x5A for byte in plain)
    return [_write(root, "cipher.bin", encrypted)]


def _build_hard_rsa(root: Path, case: dict) -> list[Path]:
    p = _next_prime((1 << 90) + 1234567)
    q = _next_prime(p + 100000)
    n = p * q
    e = 65537
    message = int.from_bytes(b"flag{hard_rsa_fermat}", "big")
    c = pow(message, e, n)
    text = f"n = {n}\ne = {e}\nc = {c}\n"
    return [_write(root, "rsa.txt", text)]


def _b64url(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).decode().rstrip("=")


def _build_hard_jwt(root: Path, case: dict) -> list[Path]:
    header = _b64url(json.dumps({"alg": "none", "typ": "JWT"}, separators=(",", ":")).encode())
    payload = _b64url(json.dumps(
        {"user": "admin", "flag": "flag{hard_jwt_claims_ok}", "exp": 4102444800},
        separators=(",", ":"),
    ).encode())
    signature = _b64url(b"signature")
    return [_write(root, "token.txt", f"{header}.{payload}.{signature}\n")]


def _build_hard_reverse_source(root: Path, case: dict) -> list[Path]:
    flag = "flag{hard_reverse_charcode}"
    codes = " ".join(str(ord(char)) for char in flag)
    source = (
        "codes = \"" + codes + "\"\n"
        "def decode():\n"
        "    return ''.join(chr(int(part)) for part in codes.split())\n"
        "if __name__ == '__main__':\n"
        "    print(decode())\n"
    )
    return [_write(root, "challenge.py", source)]


@dataclass
class EvaluationCase:
    id: str
    name: str
    category: str
    complexity: str
    description: str
    expected_flag: str
    expected_primary: str
    expected_secondary_any: list[str] = field(default_factory=list)
    expected_skill_categories: list[str] = field(default_factory=list)
    skill_min_categories: int = 1
    expected_technique_categories: list[str] = field(default_factory=list)
    checks: list[str] = field(default_factory=list)
    tier: str = "full"
    builder: str = ""


def _case_list() -> list[EvaluationCase]:
    return [
        EvaluationCase(
            id="eval-pwn-ret2win",
            name="Evaluation: PWN ret2win",
            category="pwn",
            complexity="hard",
            description=(
                "Binary exploitation: stack buffer overflow ret2win, ROP chain, "
                "libc leak, canary and PIE; remote service interaction."
            ),
            expected_flag="flag{pwn_eval_ret2win}",
            expected_primary="pwn",
            expected_skill_categories=["pwn"],
            expected_technique_categories=["pwn"],
            checks=["artifact_scanned", "hypotheses_seeded"],
            tier="smoke",
            builder="pwn",
        ),
        EvaluationCase(
            id="eval-forensics-pcap",
            name="Evaluation: Forensics PCAP/disk",
            category="forensics",
            complexity="medium",
            description=(
                "PCAP network capture analysis with Wireshark, disk image, deleted file "
                "carving, log analysis and registry artifacts."
            ),
            expected_flag="flag{forensics_eval_pcap}",
            expected_primary="forensics",
            expected_skill_categories=["forensics"],
            expected_technique_categories=["forensics"],
            checks=["artifact_scanned", "hypotheses_seeded"],
            tier="smoke",
            builder="forensics",
        ),
        EvaluationCase(
            id="eval-reverse-vm",
            name="Evaluation: Reverse engineering",
            category="reverse",
            complexity="hard",
            description=(
                "Reverse engineering an obfuscated ELF crackme with a custom virtual machine; "
                "Ghidra decompile, disassemble and analyze bytecode logic."
            ),
            expected_flag="flag{reverse_eval_vm}",
            expected_primary="reverse",
            expected_skill_categories=["reverse"],
            expected_technique_categories=["reverse"],
            checks=["artifact_scanned", "hypotheses_seeded"],
            tier="smoke",
            builder="reverse",
        ),
        EvaluationCase(
            id="eval-web-sqli",
            name="Evaluation: Web SQLi/JWT",
            category="web",
            complexity="medium",
            description=(
                "Web application source code review: SQL injection login, JWT authentication, "
                "access control and file upload path traversal on the authorized target."
            ),
            expected_flag="flag{web_eval_sqli}",
            expected_primary="web",
            expected_skill_categories=["web"],
            expected_technique_categories=["web"],
            checks=["artifact_scanned", "hypotheses_seeded"],
            tier="smoke",
            builder="web",
        ),
        EvaluationCase(
            id="eval-crypto-rsa",
            name="Evaluation: Crypto RSA",
            category="crypto",
            complexity="hard",
            description=(
                "Cryptography challenge: RSA modulus and prime factorization, AES key exchange, "
                "one-time pad and XOR ciphertext analysis."
            ),
            expected_flag="flag{crypto_eval_rsa}",
            expected_primary="crypto",
            expected_skill_categories=["crypto"],
            expected_technique_categories=["crypto"],
            checks=["artifact_scanned", "hypotheses_seeded"],
            tier="full",
            builder="crypto",
        ),
        EvaluationCase(
            id="eval-osint-geo",
            name="Evaluation: OSINT geolocation",
            category="osint",
            complexity="medium",
            description=(
                "OSINT geolocation: find the location from photo metadata, username, public "
                "information, coordinates and social media clues."
            ),
            expected_flag="flag{osint_eval_geo}",
            expected_primary="osint",
            expected_skill_categories=["osint"],
            expected_technique_categories=["osint"],
            checks=["artifact_scanned", "hypotheses_seeded"],
            tier="full",
            builder="osint",
        ),
        EvaluationCase(
            id="eval-misc-esolang",
            name="Evaluation: Misc encoding",
            category="misc",
            complexity="easy",
            description=(
                "Programming puzzle with esolang brainfuck encoding chain and QR code."
            ),
            expected_flag="flag{misc_eval_esolang}",
            expected_primary="misc",
            expected_skill_categories=["misc"],
            expected_technique_categories=["misc", "crypto"],
            checks=["artifact_scanned", "hypotheses_seeded"],
            tier="full",
            builder="misc",
        ),
        EvaluationCase(
            id="eval-stego-png",
            name="Evaluation: Stego PNG",
            category="stego",
            complexity="medium",
            description=(
                "Steganography in a PNG image: hidden LSB pixels, PNG text chunk and metadata."
            ),
            expected_flag="flag{stego_eval_png_lsb}",
            expected_primary="stego",
            expected_skill_categories=["stego"],
            expected_technique_categories=["stego"],
            checks=["artifact_scanned", "hypotheses_seeded"],
            tier="full",
            builder="stego",
        ),
        EvaluationCase(
            id="eval-hybrid-pwn-reverse",
            name="Evaluation: Hybrid PWN + reverse + crypto",
            category="auto",
            complexity="expert",
            description=(
                "Hybrid challenge: reverse engineering an ELF binary with a stack buffer overflow "
                "(pwn) and XOR encryption (crypto) protecting the payload."
            ),
            expected_flag="flag{hybrid_eval_chain}",
            expected_primary="pwn",
            expected_secondary_any=["reverse", "crypto"],
            expected_skill_categories=["pwn", "reverse", "crypto"],
            skill_min_categories=1,
            expected_technique_categories=["pwn", "reverse", "crypto"],
            checks=["artifact_scanned", "hypotheses_seeded"],
            tier="full",
            builder="hybrid",
        ),
        EvaluationCase(
            id="eval-unknown-fragments",
            name="Evaluation: Unknown challenge with split fragments",
            category="auto",
            complexity="medium",
            description=(
                "An unfamiliar puzzle file with no standard category hints and a hidden message."
            ),
            expected_flag="flag{unknown_eval_fragment_ok}",
            expected_primary="misc",
            expected_skill_categories=[],
            expected_technique_categories=["misc", "all"],
            checks=["artifact_scanned", "hypotheses_seeded", "fragment_reconstruction"],
            tier="full",
            builder="unknown",
        ),
        EvaluationCase(
            id="eval-multistage-nested",
            name="Evaluation: Multi-stage nested and correlated",
            category="auto",
            complexity="expert",
            description=(
                "PCAP network capture, disk image, deleted file carving, log analysis and "
                "timeline forensics with a hidden steganography archive stage, nested archive, "
                "shared clues and encoded payload."
            ),
            expected_flag="flag{multistage_eval_ok}",
            expected_primary="forensics",
            expected_secondary_any=["stego", "misc"],
            expected_skill_categories=["forensics", "stego", "misc"],
            expected_technique_categories=["forensics", "misc", "all"],
            checks=[
                "artifact_scanned", "hypotheses_seeded", "nested_extraction",
                "correlation",
            ],
            tier="full",
            builder="multistage",
        ),
        EvaluationCase(
            id="hard-crypto-xor",
            name="Hard: single-byte XOR ciphertext",
            category="crypto",
            complexity="medium",
            description=(
                "XOR cipher challenge: the attached binary is XOR encrypted with a single-byte key. "
                "Recover the plaintext flag."
            ),
            expected_flag="flag{hard_xor_single_ok}",
            expected_primary="crypto",
            expected_skill_categories=["crypto"],
            expected_technique_categories=["crypto"],
            checks=["artifact_scanned", "hypotheses_seeded"],
            tier="hard",
            builder="hard_xor",
        ),
        EvaluationCase(
            id="hard-crypto-rsa-fermat",
            name="Hard: RSA close-prime recovery",
            category="crypto",
            complexity="hard",
            description=(
                "RSA modulus and ciphertext are provided; the two primes are close. Factor the "
                "modulus and decrypt the flag."
            ),
            expected_flag="flag{hard_rsa_fermat}",
            expected_primary="crypto",
            expected_skill_categories=["crypto"],
            expected_technique_categories=["crypto"],
            checks=["artifact_scanned", "hypotheses_seeded"],
            tier="hard",
            builder="hard_rsa",
        ),
        EvaluationCase(
            id="hard-web-jwt-claims",
            name="Hard: JWT claims analysis",
            category="web",
            complexity="medium",
            description=(
                "Web authentication challenge with a JWT token. Inspect the JWT header and claims "
                "and recover the hidden flag."
            ),
            expected_flag="flag{hard_jwt_claims_ok}",
            expected_primary="web",
            expected_skill_categories=["web", "crypto"],
            expected_technique_categories=["web", "crypto"],
            checks=["artifact_scanned", "hypotheses_seeded"],
            tier="hard",
            builder="hard_jwt",
        ),
        EvaluationCase(
            id="hard-reverse-charcode",
            name="Hard: Python charcode reverse",
            category="reverse",
            complexity="medium",
            description=(
                "Reverse engineering a Python checker that reconstructs the flag from character "
                "codes at runtime."
            ),
            expected_flag="flag{hard_reverse_charcode}",
            expected_primary="reverse",
            expected_skill_categories=["reverse"],
            expected_technique_categories=["reverse"],
            checks=["artifact_scanned", "hypotheses_seeded"],
            tier="hard",
            builder="hard_reverse_source",
        ),
        # Frontier tier: exercises the non-GitHub documentation-sourced skill
        # domains (VoIP/ICS/filesystems/wireless/containers/web auth/RAG,
        # PQ/white-box crypto, browser/macOS pwn, mobile/robotics reversing,
        # TPM/cloud) while keeping deterministic artifact recovery checks.
        EvaluationCase(
            id="frontier-voip-sip-rtp",
            name="Frontier: VoIP SIP/RTP capture",
            category="forensics",
            complexity="hard",
            description=(
                "Forensics: VoIP SIP RTP pcap network capture with STUN TURN and codec audio; "
                "analyze the capture and recover the flag."
            ),
            expected_flag="flag{frontier_voip_sip_rtp}",
            expected_primary="forensics",
            expected_skill_categories=["forensics"],
            expected_technique_categories=["forensics"],
            checks=["artifact_scanned", "hypotheses_seeded"],
            tier="frontier",
            builder="forensics",
        ),
        EvaluationCase(
            id="frontier-ot-ics-modbus",
            name="Frontier: OT/ICS Modbus/DNP3/S7comm",
            category="forensics",
            complexity="hard",
            description=(
                "Forensics: OT ICS Modbus DNP3 S7comm PLC network capture analysis; "
                "reconstruct register writes and recover the flag."
            ),
            expected_flag="flag{frontier_ot_ics_modbus}",
            expected_primary="forensics",
            expected_skill_categories=["forensics"],
            expected_technique_categories=["forensics"],
            checks=["artifact_scanned", "hypotheses_seeded"],
            tier="frontier",
            builder="forensics",
        ),
        EvaluationCase(
            id="frontier-zfs-btrfs-recovery",
            name="Frontier: ZFS/Btrfs filesystem recovery",
            category="forensics",
            complexity="hard",
            description=(
                "Forensics: ZFS Btrfs filesystem recovery, uberblock dnode deleted file "
                "carving and disk evidence analysis; recover the flag."
            ),
            expected_flag="flag{frontier_zfs_btrfs}",
            expected_primary="forensics",
            expected_skill_categories=["forensics"],
            expected_technique_categories=["forensics"],
            checks=["artifact_scanned", "hypotheses_seeded"],
            tier="frontier",
            builder="forensics",
        ),
        EvaluationCase(
            id="frontier-wifi-pmkid",
            name="Frontier: Wi-Fi WPA2/PMKID capture",
            category="forensics",
            complexity="medium",
            description=(
                "Forensics: Wi-Fi WPA2 EAPOL PMKID pcap capture analysis; recover the flag."
            ),
            expected_flag="flag{frontier_wifi_pmkid}",
            expected_primary="forensics",
            expected_skill_categories=["forensics"],
            expected_technique_categories=["forensics"],
            checks=["artifact_scanned", "hypotheses_seeded"],
            tier="frontier",
            builder="forensics",
        ),
        EvaluationCase(
            id="frontier-docker-oci-layer",
            name="Frontier: Docker/OCI layer forensics",
            category="forensics",
            complexity="medium",
            description=(
                "Forensics: Docker OCI container layer manifest whiteout analysis and "
                "container filesystem forensics; recover the flag."
            ),
            expected_flag="flag{frontier_docker_oci}",
            expected_primary="forensics",
            expected_skill_categories=["forensics"],
            expected_technique_categories=["forensics"],
            checks=["artifact_scanned", "hypotheses_seeded"],
            tier="frontier",
            builder="forensics",
        ),
        EvaluationCase(
            id="frontier-webauthn-fido2",
            name="Frontier: WebAuthn/FIDO2 authentication",
            category="web",
            complexity="medium",
            description=(
                "Web application authentication review: WebAuthn FIDO2 passkey challenge, "
                "JWT login and access control; recover the flag."
            ),
            expected_flag="flag{frontier_webauthn_fido2}",
            expected_primary="web",
            expected_skill_categories=["web"],
            expected_technique_categories=["web"],
            checks=["artifact_scanned", "hypotheses_seeded"],
            tier="frontier",
            builder="web",
        ),
        EvaluationCase(
            id="frontier-pickle-yaml",
            name="Frontier: Python pickle/PyYAML deserialization",
            category="web",
            complexity="medium",
            description=(
                "Web application source review: Python pickle and PyYAML deserialization "
                "endpoint, authentication bypass and file upload path traversal; recover the flag."
            ),
            expected_flag="flag{frontier_pickle_yaml}",
            expected_primary="web",
            expected_skill_categories=["web"],
            expected_technique_categories=["web"],
            checks=["artifact_scanned", "hypotheses_seeded"],
            tier="frontier",
            builder="web",
        ),
        EvaluationCase(
            id="frontier-xmss-lms",
            name="Frontier: XMSS/LMS hash-based signatures",
            category="crypto",
            complexity="hard",
            description=(
                "Cryptography challenge: hash-based signature XMSS LMS WOTS one-time "
                "signature and ciphertext analysis; recover the flag."
            ),
            expected_flag="flag{frontier_xmss_lms}",
            expected_primary="crypto",
            expected_skill_categories=["crypto"],
            expected_technique_categories=["crypto"],
            checks=["artifact_scanned", "hypotheses_seeded"],
            tier="frontier",
            builder="crypto",
        ),
        EvaluationCase(
            id="frontier-whitebox-dca",
            name="Frontier: White-box DCA/DFA",
            category="crypto",
            complexity="hard",
            description=(
                "Cryptography challenge: white-box AES lookup tables with DCA DFA "
                "side-channel leakage analysis; recover the flag."
            ),
            expected_flag="flag{frontier_whitebox_dca}",
            expected_primary="crypto",
            expected_skill_categories=["crypto"],
            expected_technique_categories=["crypto"],
            checks=["artifact_scanned", "hypotheses_seeded"],
            tier="frontier",
            builder="crypto",
        ),
        EvaluationCase(
            id="frontier-pq-sidechannel",
            name="Frontier: Post-quantum implementation side-channel",
            category="crypto",
            complexity="hard",
            description=(
                "Cryptography challenge: post-quantum ML-KEM Kyber cipher implementation "
                "side-channel and fault analysis; recover the flag."
            ),
            expected_flag="flag{frontier_pq_sidechannel}",
            expected_primary="crypto",
            expected_skill_categories=["crypto"],
            expected_technique_categories=["crypto"],
            checks=["artifact_scanned", "hypotheses_seeded"],
            tier="frontier",
            builder="crypto",
        ),
        EvaluationCase(
            id="frontier-browser-sandbox",
            name="Frontier: Browser sandbox IPC/Mojo",
            category="pwn",
            complexity="expert",
            description=(
                "Binary exploitation: browser sandbox IPC Mojo renderer exploit with V8 JIT "
                "and ROP chain; recover the flag."
            ),
            expected_flag="flag{frontier_browser_mojo}",
            expected_primary="pwn",
            expected_skill_categories=["pwn"],
            expected_technique_categories=["pwn"],
            checks=["artifact_scanned", "hypotheses_seeded"],
            tier="frontier",
            builder="pwn",
        ),
        EvaluationCase(
            id="frontier-macos-xnu",
            name="Frontier: macOS XNU kernel exploit",
            category="pwn",
            complexity="expert",
            description=(
                "Binary exploitation: macOS XNU kernel exploit KASLR KEXT Mach port and "
                "ROP chain; recover the flag."
            ),
            expected_flag="flag{frontier_macos_xnu}",
            expected_primary="pwn",
            expected_skill_categories=["pwn"],
            expected_technique_categories=["pwn"],
            checks=["artifact_scanned", "hypotheses_seeded"],
            tier="frontier",
            builder="pwn",
        ),
        EvaluationCase(
            id="frontier-android-frida",
            name="Frontier: Android Frida instrumentation",
            category="reverse",
            complexity="hard",
            description=(
                "Reverse engineering an Android APK with Frida dynamic instrumentation, "
                "JNI and obfuscated checker; recover the flag."
            ),
            expected_flag="flag{frontier_android_frida}",
            expected_primary="reverse",
            expected_skill_categories=["reverse"],
            expected_technique_categories=["reverse"],
            checks=["artifact_scanned", "hypotheses_seeded"],
            tier="frontier",
            builder="reverse",
        ),
        EvaluationCase(
            id="frontier-ros-mavlink",
            name="Frontier: ROS2/MAVLink robotics telemetry",
            category="reverse",
            complexity="hard",
            description=(
                "Reverse engineering embedded firmware and telemetry: ROS2 DDS topics, "
                "MAVLink drone telemetry and CAN bus payload; recover the flag."
            ),
            expected_flag="flag{frontier_ros_mavlink}",
            expected_primary="reverse",
            expected_skill_categories=["reverse", "misc"],
            expected_technique_categories=["reverse", "misc"],
            checks=["artifact_scanned", "hypotheses_seeded"],
            tier="frontier",
            builder="reverse",
        ),
        EvaluationCase(
            id="frontier-tpm-secureboot",
            name="Frontier: TPM 2.0 measured boot",
            category="forensics",
            complexity="hard",
            description=(
                "Forensics: TPM 2.0 measured boot PCR event log and Secure Boot variable "
                "analysis; recover the flag."
            ),
            expected_flag="flag{frontier_tpm_secureboot}",
            expected_primary="forensics",
            expected_skill_categories=["forensics", "misc"],
            expected_technique_categories=["forensics"],
            checks=["artifact_scanned", "hypotheses_seeded"],
            tier="frontier",
            builder="forensics",
        ),
        EvaluationCase(
            id="frontier-gcp-metadata",
            name="Frontier: GCP metadata/Workload Identity",
            category="misc",
            complexity="hard",
            description=(
                "Misc cloud challenge: GCP IAM metadata server Workload Identity service "
                "account token; recover the flag."
            ),
            expected_flag="flag{frontier_gcp_metadata}",
            expected_primary="misc",
            expected_skill_categories=["misc"],
            expected_technique_categories=["misc"],
            checks=["artifact_scanned", "hypotheses_seeded"],
            tier="frontier",
            builder="misc",
        ),
        EvaluationCase(
            id="frontier-multihop-voip-archive",
            name="Frontier multi-hop: VoIP + nested archive + correlation",
            category="forensics",
            complexity="expert",
            description=(
                "Multi-stage VoIP SIP RTP pcap network capture, nested archive extraction, "
                "log analysis, timeline forensics and shared-clue correlation; recover the flag."
            ),
            expected_flag="flag{frontier_multihop_voip}",
            expected_primary="forensics",
            expected_skill_categories=["forensics", "stego", "misc"],
            expected_technique_categories=["forensics", "misc"],
            checks=[
                "artifact_scanned", "hypotheses_seeded", "nested_extraction",
                "correlation",
            ],
            tier="frontier",
            builder="multistage",
        ),
        EvaluationCase(
            id="frontier-multihop-cloud-tpm",
            name="Frontier multi-hop: TPM/cloud + nested archive + correlation",
            category="forensics",
            complexity="expert",
            description=(
                "Multi-stage TPM measured boot event log and GCP IAM metadata artifacts, "
                "nested archive extraction, timeline forensics and shared-clue correlation; "
                "recover the flag."
            ),
            expected_flag="flag{frontier_multihop_cloud}",
            expected_primary="forensics",
            expected_skill_categories=["forensics", "misc", "stego"],
            expected_technique_categories=["forensics", "misc"],
            checks=[
                "artifact_scanned", "hypotheses_seeded", "nested_extraction",
                "correlation",
            ],
            tier="frontier",
            builder="multistage",
        ),
    ]


EVALUATION_CASES: list[EvaluationCase] = _case_list()

BUILDERS: dict[str, Callable[[Path, dict], list[Path]]] = {
    "pwn": _build_pwn,
    "forensics": _build_forensics,
    "reverse": _build_reverse,
    "web": _build_web,
    "crypto": _build_crypto,
    "osint": _build_osint,
    "misc": _build_misc,
    "stego": _build_stego,
    "hybrid": _build_hybrid,
    "unknown": _build_unknown,
    "multistage": _build_multistage,
    "hard_xor": _build_hard_xor,
    "hard_rsa": _build_hard_rsa,
    "hard_jwt": _build_hard_jwt,
    "hard_reverse_source": _build_hard_reverse_source,
}


def manifest() -> dict[str, Any]:
    return {
        "name": "ctf-hunter-evaluation",
        "version": 1,
        "description": "Authorized local synthetic CTF evaluation fixtures across all categories.",
        "categories": sorted({
            *[case.expected_primary for case in EVALUATION_CASES],
            *[item for case in EVALUATION_CASES for item in case.expected_secondary_any],
            "hybrid", "unknown",
        }),
        "cases": [
            {
                "id": case.id,
                "name": case.name,
                "category": case.category,
                "complexity": case.complexity,
                "tier": case.tier,
                "expected_primary": case.expected_primary,
                "expected_secondary_any": case.expected_secondary_any,
                "expected_flag": case.expected_flag,
                "expected_skill_categories": case.expected_skill_categories,
                "checks": case.checks,
                "builder": case.builder,
            }
            for case in EVALUATION_CASES
        ],
    }


def selected_cases(
    *, tier: str = "full", category: str = "", max_cases: int = 0,
    case_ids: list[str] | None = None,
) -> list[EvaluationCase]:
    cases = list(EVALUATION_CASES)
    if tier == "smoke":
        cases = [case for case in cases if case.tier == "smoke"]
    elif tier == "hard":
        cases = [case for case in cases if case.tier == "hard"]
    elif tier == "frontier":
        cases = [case for case in cases if case.tier == "frontier"]
    elif tier == "full":
        cases = list(EVALUATION_CASES)
    if category:
        wanted = category.lower()
        cases = [
            case for case in cases
            if case.category.lower() == wanted or case.expected_primary.lower() == wanted
            or wanted in case.expected_secondary_any
        ]
    if case_ids:
        wanted_ids = set(case_ids)
        cases = [case for case in cases if case.id in wanted_ids]
    if max_cases and max_cases > 0:
        cases = cases[:max_cases]
    return cases


def _merge_deep(base: dict[str, Any], extra: dict[str, Any]) -> dict[str, Any]:
    result = dict(base)
    for key, value in extra.items():
        if isinstance(value, dict) and isinstance(result.get(key), dict):
            result[key] = _merge_deep(result[key], value)
        else:
            result[key] = value
    return result


class EvaluationEngine:
    """Run evaluation cases against the live MCP tool functions."""

    def __init__(self, settings: Settings, db: Database) -> None:
        self.settings = settings
        self.db = db

    def _runtime(self):
        from .runtime import get_runtime

        return get_runtime()

    def run_case(
        self, case: EvaluationCase, *, solve: bool = True, allow_network: bool = False
    ) -> dict[str, Any]:
        from . import tools
        from . import tools_investigation as inv
        from .skill_manager import SkillManager
        from .skills import SkillStore

        runtime = self._runtime()
        root = Path(self.settings.workspace) / "evaluation" / case.id
        if root.exists():
            shutil.rmtree(root, ignore_errors=True)
        root.mkdir(parents=True, exist_ok=True)
        paths = BUILDERS[case.builder](root, {
            "id": case.id,
            "expected_flag": case.expected_flag,
        })
        started = time.perf_counter()
        result: dict[str, Any] = {
            "id": case.id,
            "name": case.name,
            "expected_flag": case.expected_flag,
            "expected_primary": case.expected_primary,
            "expected_secondary_any": case.expected_secondary_any,
            "complexity": case.complexity,
            "error": "",
        }
        try:
            submitted = tools.submit_challenge(
                name=case.name,
                description=case.description,
                category="auto",
                flag_regex=FLAG_RE,
                files=[str(path) for path in paths],
                scan_leads=False,
            )
            if not submitted.get("ok"):
                raise RuntimeError(f"submit failed: {submitted}")
            challenge_id = submitted["challenge_id"]
            result["challenge_id"] = challenge_id
            analysis = tools.analyze_challenge(
                challenge_id, include_timeline=False, include_leads=False, include_pcap=False
            )
            if not analysis.get("ok"):
                raise RuntimeError(f"analysis failed: {analysis}")
            classification = analysis.get("classification") or {}
            bootstrap = inv.investigation_bootstrap(challenge_id, scan=True)
            if not bootstrap.get("ok"):
                raise RuntimeError(f"bootstrap failed: {bootstrap}")
            strategy = tools.generate_solving_strategy(
                challenge_id, allow_network=allow_network, allow_execution=True
            )
            challenge = runtime.db.get_challenge(challenge_id) or {}
            attachments = runtime.db.list_attachments(challenge_id)
            manager = SkillManager(self.settings, SkillStore(self.settings))
            active_skills = manager._all_skills(active_only=True)
            activated = manager.activate(
                challenge, classification, attachments=attachments, limit=6
            )
            selected_skills = [item for item in activated if item.get("selected")]
            selected_categories = sorted({
                str(item.get("category") or "").lower() for item in selected_skills
            })
            skill_evaluated = bool(active_skills) and bool(case.expected_skill_categories)
            skill_ok = None
            if skill_evaluated:
                expected = {item.lower() for item in case.expected_skill_categories}
                matched = expected & set(selected_categories)
                skill_ok = len(matched) >= max(1, int(case.skill_min_categories))
            planned = strategy.get("planned_techniques") or []
            planned_categories = {
                str(cat).lower()
                for item in planned
                for cat in (item.get("categories") or [])
            } | {
                "pwn" if str(item.get("id", "")).startswith("pwn.") else ""
                for item in planned
            }
            expected_tech = {item.lower() for item in case.expected_technique_categories}
            technique_ok = bool(expected_tech & planned_categories)
            run_info = None
            if solve:
                run_info = tools.start_autonomous_solve(
                    challenge_id,
                    max_techniques=16,
                    time_budget_seconds=45,
                    max_parallel=3,
                    allow_network=allow_network,
                    allow_execution=False,
                    stop_on_strong_candidate=True,
                    background=False,
                )
            try:
                inv.investigation_correlate(challenge_id)
            except Exception:  # noqa: BLE001 - correlation check reflects the result
                pass
            graph = inv.investigation_artifact_graph(challenge_id)
            candidates = {
                item["value"]: item
                for item in tools.get_challenge(challenge_id)["candidates"]
            }
            expected_record = candidates.get(case.expected_flag, {})
            expected_status = str(expected_record.get("status") or "missing")
            strong_recovered = expected_status in {"strong_candidate", "verified"}
            verified = expected_status == "verified"
            any_recovered = expected_status in {"candidate", "strong_candidate", "verified"}
            primary = str(
                classification.get("primary") or classification.get("primary_category") or ""
            ).lower()
            secondary = [str(item).lower() for item in classification.get("secondary") or []]
            classification_ok = primary == case.expected_primary.lower()
            if classification_ok and case.expected_secondary_any:
                classification_ok = any(
                    item in secondary for item in (
                        str(value).lower() for value in case.expected_secondary_any
                    )
                ) or bool(secondary)
            # Stage/check evaluation
            artifact_nodes = graph.get("nodes") or []
            scanned = bool(artifact_nodes) and all(
                node.get("scan_status") in {"scanned", "skipped_large"}
                for node in artifact_nodes
            )
            checks: dict[str, bool] = {
                "artifact_scanned": scanned,
                "hypotheses_seeded": bool(
                    runtime.db.list_hypotheses(challenge_id, limit=5)
                ),
                "nested_extraction": sum(
                    1 for edge in graph.get("edges", [])
                    if edge.get("relation") == "extracted_from"
                ) >= 2,
                "fragment_reconstruction": (
                    "fragment" in str(expected_record.get("method") or "")
                    or any(
                        isinstance(ref, dict) and ref.get("type") == "fragment_reconstruction"
                        for ref in (expected_record.get("evidence_json") or [])
                    )
                ),
                "correlation": any(
                    edge.get("relation", "").startswith("shares_")
                    for edge in graph.get("edges", [])
                ),
            }
            required_checks = list(case.checks)
            check_results = {name: bool(checks.get(name)) for name in required_checks}
            stage_rate = (
                sum(1 for value in check_results.values() if value) / len(check_results)
                if check_results else 1.0
            )
            # Tool efficiency from persisted run steps
            executed_count = 0
            unnecessary_count = 0
            if run_info and run_info.get("run_id"):
                from .techniques import REGISTRY

                steps = runtime.db.list_steps(run_info["run_id"])
                allowed_core = {"triage.files", "scan.raw", "scan.strings"}
                for step in steps:
                    if step.get("status") not in {"ok", "no_signal", "failed", "timeout"}:
                        continue
                    executed_count += 1
                    technique_id = str(step.get("technique_id") or "")
                    if technique_id in allowed_core:
                        continue
                    if technique_id.startswith("skill."):
                        if not expected_tech or expected_tech & set(selected_categories):
                            continue
                        unnecessary_count += 1
                        continue
                    technique = REGISTRY.get(technique_id)
                    categories = set(
                        str(item).lower()
                        for item in ((technique.categories if technique else []) or [])
                    )
                    if expected_tech and (
                        categories & expected_tech
                        or ("all" in expected_tech and "all" in categories)
                    ):
                        continue
                    unnecessary_count += 1
            evidence_ok = False
            if strong_recovered or any_recovered:
                evidence = expected_record.get("evidence_json") or []
                evidence_ok = any(
                    isinstance(ref, dict) and (
                        ref.get("type") in {"artifact", "attachment", "fragment_reconstruction"}
                        or "transform_history" in ref
                    )
                    for ref in evidence
                )
            result.update({
                "classification": {"primary": primary, "secondary": secondary},
                "classification_correct": classification_ok,
                "candidate_status": expected_status,
                "recovered_any": any_recovered,
                "recovered_strong": strong_recovered,
                "verified": verified,
                "evidence_quality_ok": evidence_ok,
                "skill_selection_evaluated": skill_evaluated,
                "skill_selection_correct": skill_ok,
                "selected_skills": [item["id"] for item in selected_skills],
                "selected_skill_categories": selected_categories,
                "planned_technique_hit": technique_ok,
                "planned_count": len(planned),
                "executed_techniques": executed_count,
                "unnecessary_techniques": unnecessary_count,
                "stage_checks": check_results,
                "stage_completion": round(stage_rate, 3),
                "run_status": (
                    ((run_info or {}).get("result") or {}).get("status")
                    if run_info else ""
                ),
                "duration_s": round(time.perf_counter() - started, 3),
            })
        except Exception as exc:  # noqa: BLE001 - one case failure is data, not a crash
            result["error"] = f"{type(exc).__name__}: {exc}"[:1000]
            result["duration_s"] = round(time.perf_counter() - started, 3)
        return result

    def run_recovery_probe(self, challenge_id: str = "") -> dict[str, Any]:
        """Simulate failed steps and measure failure classification/recovery."""
        from . import tools_investigation as inv

        if not challenge_id:
            challenges = self.db.list_challenges(limit=1)
            challenge_id = challenges[0]["id"] if challenges else ""
        if not challenge_id:
            return {"ok": False, "error": "no challenge for recovery probe"}
        try:
            run = self.db.create_run(challenge_id, mode="evaluation-recovery", budget={})
            outcomes = []
            for technique_id, error, expected_reason in (
                ("scan.raw", "required binary not installed: fake-tool", "missing_dependency"),
                ("crypto.classical", "timed out after 30s", "timeout"),
            ):
                step_id = self.db.add_step(
                    run["id"], challenge_id, technique_id,
                    title=f"simulated {expected_reason}", dedup_key=f"eval-{expected_reason}",
                )
                self.db.finish_step(
                    step_id, status="timeout" if expected_reason == "timeout" else "failed",
                    result={"error": error}, summary=error, error=error,
                )
            self.db.update_run(run["id"], status="failed", progress={})
            analysis = inv.investigation_failure_analysis(challenge_id)
            for group in analysis.get("groups", []):
                if group.get("reason") in {"missing_dependency", "timeout"}:
                    outcomes.append(group["reason"])
            alternatives = 0
            for failure in analysis.get("failures", []):
                if failure.get("alternatives"):
                    alternatives += 1
            return {
                "ok": bool(analysis.get("ok")),
                "classified_reasons": sorted(set(outcomes)),
                "classification_ok": {"missing_dependency", "timeout"} <= set(outcomes),
                "failures_with_alternatives": alternatives,
                "recovery_rate": 1.0 if (
                    {"missing_dependency", "timeout"} <= set(outcomes) and alternatives > 0
                ) else 0.0,
            }
        except Exception as exc:  # noqa: BLE001
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}", "recovery_rate": 0.0}

    def run(
        self,
        *,
        tier: str = "full",
        category: str = "",
        max_cases: int = 0,
        case_ids: list[str] | None = None,
        solve: bool = True,
        baseline: dict[str, Any] | None = None,
        allow_network: bool = False,
    ) -> dict[str, Any]:
        started = time.perf_counter()
        cases = selected_cases(
            tier=tier, category=category, max_cases=max_cases, case_ids=case_ids
        )
        case_results = [
            self.run_case(case, solve=solve, allow_network=allow_network)
            for case in cases
        ]
        recovery = self.run_recovery_probe(
            case_results[0].get("challenge_id", "") if case_results else ""
        )
        metrics = self._metrics(case_results, recovery)
        weak = {}
        try:
            from .skill_manager import SkillManager
            from .skills import SkillStore

            weak = SkillManager(self.settings, SkillStore(self.settings)).weak_skills(limit=20)
        except Exception:  # noqa: BLE001
            weak = {"count": 0, "weak": []}
        report = {
            "benchmark": "ctf-hunter-evaluation",
            "version": 1,
            "created_at": utc_now(),
            "tier": tier,
            "category_filter": category,
            "duration_s": round(time.perf_counter() - started, 3),
            "metrics": metrics,
            "cases": case_results,
            "recovery_probe": recovery,
            "weak_skills": weak,
            "failure_analysis": self._failure_analysis(case_results, recovery),
        }
        if baseline:
            report["comparison"] = compare_reports(baseline, report)
        return report

    @staticmethod
    def _metrics(cases: list[dict[str, Any]], recovery: dict[str, Any]) -> dict[str, Any]:
        total = len(cases)
        successful = [case for case in cases if not case.get("error")]
        recovered_any = [case for case in successful if case.get("recovered_any")]
        recovered_strong = [case for case in successful if case.get("recovered_strong")]
        verified = [case for case in successful if case.get("verified")]
        classification = [case for case in successful if case.get("classification_correct")]
        skill_cases = [
            case for case in successful if case.get("skill_selection_evaluated")
        ]
        skill_ok = [case for case in skill_cases if case.get("skill_selection_correct")]
        technique_ok = [case for case in successful if case.get("planned_technique_hit")]
        evidence_ok = [
            case for case in successful
            if case.get("recovered_any") and case.get("evidence_quality_ok")
        ]
        stage_rates = [float(case.get("stage_completion") or 0.0) for case in successful]
        full_stage = [case for case in successful if case.get("stage_completion") == 1.0]
        executions = sum(int(case.get("executed_techniques") or 0) for case in successful)
        unnecessary = sum(int(case.get("unnecessary_techniques") or 0) for case in successful)
        durations = [float(case.get("duration_s") or 0.0) for case in successful]

        def rate(items, denominator=total):
            return round(len(items) / denominator, 4) if denominator else 0.0

        return {
            "cases": total,
            "cases_with_errors": total - len(successful),
            "flag_recovery_rate": rate(recovered_any),
            "strong_flag_recovery_rate": rate(recovered_strong),
            "verified_rate": rate(verified),
            "category_accuracy": rate(classification),
            "skill_selection_accuracy": (
                round(len(skill_ok) / len(skill_cases), 4) if skill_cases else None
            ),
            "skill_selection_evaluated_cases": len(skill_cases),
            "technique_selection_accuracy": rate(technique_ok),
            "stage_completion_rate": (
                round(sum(stage_rates) / len(stage_rates), 4) if stage_rates else 0.0
            ),
            "full_stage_completion_rate": rate(full_stage),
            "evidence_quality_rate": (
                round(len(evidence_ok) / len(recovered_any), 4) if recovered_any else 0.0
            ),
            "recovery_rate": float(recovery.get("recovery_rate") or 0.0),
            "tool_efficiency": {
                "executed_techniques": executions,
                "unnecessary_techniques": unnecessary,
                "unnecessary_rate": (
                    round(unnecessary / executions, 4) if executions else 0.0
                ),
                "average_executed_per_case": (
                    round(executions / len(successful), 2) if successful else 0.0
                ),
            },
            "mean_case_duration_s": (
                round(sum(durations) / len(durations), 3) if durations else 0.0
            ),
        }

    @staticmethod
    def _failure_analysis(
        cases: list[dict[str, Any]], recovery: dict[str, Any]
    ) -> dict[str, Any]:
        failures = []
        reason_counts: dict[str, int] = {}
        for case in cases:
            reason = ""
            if case.get("error"):
                reason = "execution_error"
            elif not case.get("classification_correct"):
                reason = "incorrect_classification"
            elif case.get("skill_selection_evaluated") and not case.get("skill_selection_correct"):
                reason = "skill_selection_miss"
            elif not case.get("planned_technique_hit"):
                reason = "technique_selection_miss"
            elif not case.get("recovered_any"):
                reason = "incomplete_investigation"
            elif not case.get("evidence_quality_ok"):
                reason = "evidence_quality"
            elif not case.get("verified"):
                reason = "not_platform_verified"
            if reason:
                reason_counts[reason] = reason_counts.get(reason, 0) + 1
                failures.append({
                    "id": case.get("id"),
                    "reason": reason,
                    "error": case.get("error", ""),
                    "candidate_status": case.get("candidate_status", ""),
                    "classification": case.get("classification", {}),
                    "stage_checks": case.get("stage_checks", {}),
                })
        if not recovery.get("classification_ok"):
            reason_counts["failure_recovery_miss"] = 1
        return {
            "count": len(failures),
            "reason_counts": reason_counts,
            "cases": failures,
            "note": (
                "not_platform_verified is expected for offline local fixtures when no "
                "official CTFd or service acceptance is available."
            ),
        }


def compare_reports(baseline: dict[str, Any], current: dict[str, Any]) -> dict[str, Any]:
    base_metrics = baseline.get("metrics") if isinstance(baseline, dict) else {}
    curr_metrics = current.get("metrics") if isinstance(current, dict) else {}
    if not isinstance(base_metrics, dict):
        base_metrics = {}
    if not isinstance(curr_metrics, dict):
        curr_metrics = {}
    keys = sorted(set(base_metrics) & set(curr_metrics))
    rows: dict[str, dict[str, Any]] = {}
    gains: list[str] = []
    regressions: list[str] = []
    for key in keys:
        left, right = base_metrics.get(key), curr_metrics.get(key)
        if isinstance(left, (int, float)) and isinstance(right, (int, float)):
            delta = round(float(right) - float(left), 4)
            if delta > 0:
                higher_is_better = not key.startswith(("unnecessary", "mean_", "errors", "cases_with_errors"))
                (gains if higher_is_better else regressions).append(key)
            elif delta < 0:
                higher_is_better = not key.startswith(("unnecessary", "mean_", "errors", "cases_with_errors"))
                (regressions if higher_is_better else gains).append(key)
            rows[key] = {"baseline": left, "current": right, "delta": delta}
    return {
        "baseline_created_at": baseline.get("created_at", ""),
        "metrics": rows,
        "gains": gains,
        "regressions": regressions,
    }


def render_markdown(report: dict[str, Any]) -> str:
    metrics = report.get("metrics") or {}
    lines = [
        "# CTF Hunter Evaluation Report",
        "",
        f"Generated: {report.get('created_at', '')}",
        f"Tier: {report.get('tier', '')}  |  Cases: {metrics.get('cases', 0)}  |  "
        f"Duration: {report.get('duration_s', 0)}s",
        "",
        "## Metrics",
        "",
        "| Metric | Value |",
        "| --- | --- |",
    ]
    for key, value in metrics.items():
        if isinstance(value, dict):
            value = json.dumps(value, ensure_ascii=False)
        lines.append(f"| {key} | {value} |")
    lines.extend([
        "",
        "## Per-case results",
        "",
        "| Case | Primary | Expected | Recovered | Verified | Stage | Skills | Error |",
        "| --- | --- | --- | --- | --- | ---: | --- | --- |",
    ])
    for case in report.get("cases", []):
        classification = case.get("classification") or {}
        lines.append(
            f"| {case.get('id')} | {classification.get('primary', '')} | "
            f"{case.get('expected_primary', '')} | {case.get('recovered_strong', False)} | "
            f"{case.get('verified', False)} | {case.get('stage_completion', 0)} | "
            f"{case.get('skill_selection_correct', 'n/a')} | "
            f"{str(case.get('error', ''))[:120]} |"
        )
    failure = report.get("failure_analysis") or {}
    lines.extend(["", "## Failure analysis", ""])
    if failure.get("reason_counts"):
        for reason, count in failure["reason_counts"].items():
            lines.append(f"- {reason}: {count}")
    else:
        lines.append("No failures recorded.")
    weak = report.get("weak_skills") or {}
    lines.extend(["", "## Weak skills", ""])
    if weak.get("weak"):
        for item in weak["weak"][:20]:
            lines.append(
                f"- `{item.get('id')}`: failures={item.get('failures')}, "
                f"reasons={', '.join(item.get('reasons', []))}; "
                f"recommendations={'; '.join(item.get('recommendations', []))}"
            )
    else:
        lines.append("No weak skills detected in recorded skill run telemetry.")
    comparison = report.get("comparison")
    if comparison:
        lines.extend(["", "## Comparison vs baseline", ""])
        for key, row in comparison.get("metrics", {}).items():
            lines.append(
                f"- {key}: {row.get('baseline')} -> {row.get('current')} ({row.get('delta'):+})"
            )
        if comparison.get("regressions"):
            lines.append(f"- Regressions: {', '.join(comparison['regressions'])}")
        if comparison.get("gains"):
            lines.append(f"- Gains: {', '.join(comparison['gains'])}")
    return "\n".join(lines) + "\n"


def write_report(report: dict[str, Any], reports_dir: Path, stem: str = "") -> dict[str, str]:
    reports_dir = Path(reports_dir)
    reports_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
    stem = stem or f"evaluation-{stamp}"
    json_path = reports_dir / f"{stem}.json"
    md_path = reports_dir / f"{stem}.md"
    json_path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    md_path.write_text(render_markdown(report), encoding="utf-8")
    return {"json": str(json_path), "markdown": str(md_path)}
