#!/usr/bin/env python3
"""Build a local-only offline corpus manifest from local artifacts + authored cases.

Sources:
1. Previously solved local challenge attachments already present in the local
   ``hunter.db``/workspace (no network, no platform interaction).  Cases whose
   expected flag appears in the description/hints are skipped, duplicates are
   dropped, and only attachments up to ``--max-source-mb`` are included.
2. Deterministic self-authored artifact challenges generated locally across
   crypto, forensics, reverse, stego, misc, and web-artifact categories.

Only the SHA-256/prefix/length of each expected flag is written to the
manifest and per-case challenge.json files.  Raw expected flags never appear
in corpus metadata or reports; they only exist inside the generated challenge
attachments where the solver must recover them.
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import json
import math
import re
import shutil
import sqlite3
import struct
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path
from typing import Any

PROJECT = Path(__file__).resolve().parents[1]
DEFAULT_DB = Path.home() / ".local/share/ctf-hunter-mcp/hunter.db"
DEFAULT_OUT = PROJECT / "benchmarks/corpus"
AUTHORED_CASE_COUNT = 10


def _slug(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", (value or "").lower()).strip("-")
    return slug[:60] or "challenge"


def _mask_expected(value: str) -> dict[str, Any]:
    text = str(value or "")
    if "{" in text:
        prefix = text.split("{", 1)[0] + "{...}"
    elif re.fullmatch(r"[0-9a-fA-F]{32,}", text):
        prefix = f"({len(text)}-hex)"
    else:
        prefix = "(no-brace)"
    return {
        "sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(),
        "prefix": prefix[:48],
        "length": len(text),
    }


def _local_flag(label: str) -> str:
    token = hashlib.sha256(f"ctf-hunter-local:{label}".encode()).hexdigest()[:10]
    return f"CTF{{local_{label}_{token}}}"


def _is_probable_prime(n: int) -> bool:
    if n < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47)
    for prime in small:
        if n == prime:
            return True
        if n % prime == 0:
            return False
    d = n - 1
    s = 0
    while d % 2 == 0:
        s += 1
        d //= 2
    for base in (2, 3, 5, 7, 11, 13, 17):
        if base >= n:
            continue
        x = pow(base, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True


def _deterministic_prime(seed: str, bits: int = 512) -> int:
    counter = 0
    while True:
        material = hashlib.sha512(f"{seed}:{counter}".encode()).digest()
        candidate = int.from_bytes(material, "big") & ((1 << bits) - 1)
        candidate |= (1 << (bits - 1)) | 1
        if _is_probable_prime(candidate):
            return candidate
        counter += 1


def _write_zip(path: Path, files: dict[str, bytes], comment: bytes = b"") -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for name, data in files.items():
            archive.writestr(name, data)
        if comment:
            archive.comment = comment


def _brainfuck(flag: str) -> str:
    program = ""
    current = 0
    for char in flag:
        target = ord(char)
        delta = target - current
        program += ("+" * delta) if delta >= 0 else ("-" * (-delta))
        program += "."
        current = target
    return program


def _make_pcap(path: Path, flag: str) -> None:
    encoded = base64.urlsafe_b64encode(flag.encode()).decode()
    payload = f"GET /exfil/{encoded} HTTP/1.1\r\nHost: ctf.local\r\nUser-Agent: lab\r\n\r\n".encode()
    eth = b"\x00\x11\x22\x33\x44\x55" + b"\x66\x77\x88\x99\xaa\xbb" + b"\x08\x00"
    src = b"\x0a\x00\x00\x02"
    dst = b"\x0a\x00\x00\x03"
    tcp = struct.pack("!HHIIBBHHH", 44444, 80, 1, 1, 5 << 4, 0x18, 8192, 0, 0)
    ip_len = 20 + len(tcp) + len(payload)
    ip = struct.pack("!BBHHHBBH4s4s", 0x45, 0, ip_len, 1, 0x4000, 64, 6, 0, src, dst)
    packet = eth + ip + tcp + payload
    global_header = struct.pack("<IHHIIII", 0xA1B2C3D4, 2, 4, 0, 0, 65535, 1)
    record = struct.pack("<IIII", 0, 0, len(packet), len(packet)) + packet
    path.write_bytes(global_header + record)


def _make_png_lsb(path: Path, flag: str) -> None:
    from PIL import Image

    bits = [(byte >> shift) & 1 for byte in flag.encode() for shift in range(7, -1, -1)]
    image = Image.new("RGB", (64, 64), (10, 20, 30))
    pixels = list(image.getdata())
    index = 0
    for pixel_index in range(len(pixels)):
        r, g, b = pixels[pixel_index]
        for channel in range(3):
            if index >= len(bits):
                break
            value = (r, g, b)[channel]
            value = (value & 0xFE) | bits[index]
            if channel == 0:
                r = value
            elif channel == 1:
                g = value
            else:
                b = value
            index += 1
        pixels[pixel_index] = (r, g, b)
    image.putdata(pixels)
    path.parent.mkdir(parents=True, exist_ok=True)
    image.save(path)


def _compile_pyc(source: str, target: Path) -> None:
    import py_compile

    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="corpus-pyc-") as tmp:
        src = Path(tmp) / "challenge.py"
        src.write_text(source, encoding="utf-8")
        py_compile.compile(str(src), cfile=str(target), doraise=True)


def _compile_elf(source: str, target: Path, *, extra_flags: list[str] | None = None) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="corpus-elf-") as tmp:
        src = Path(tmp) / "challenge.c"
        src.write_text(source, encoding="utf-8")
        command = ["gcc", "-O2", "-s", *(extra_flags or []), "-o", str(target), str(src)]
        proc = subprocess.run(command, capture_output=True, text=True, check=False)
        if proc.returncode != 0:
            raise RuntimeError(f"gcc failed: {proc.stderr[:500]}")


def _authored_cases(dest_root: Path) -> list[dict[str, Any]]:
    """Generate 10 deterministic local artifact challenges."""
    authored: list[dict[str, Any]] = []

    def add_case(
        slug: str,
        category: str,
        name: str,
        description: str,
        flag_regex: str,
        files: list[tuple[str, Path]],
        flag: str,
    ) -> None:
        case_dir = dest_root / "offline" / category / slug
        attachments = case_dir / "attachments"
        attachments.mkdir(parents=True, exist_ok=True)
        manifest_files: list[str] = []
        for filename, source in files:
            target = attachments / filename
            target.parent.mkdir(parents=True, exist_ok=True)
            if source != target:
                shutil.copy2(source, target)
            manifest_files.append(str(target.relative_to(dest_root)).replace("\\", "/"))
        entry = {
            "id": f"self-{category}-{slug}",
            "slug": slug,
            "name": name,
            "category": category,
            "description": description,
            "flag_regex": flag_regex,
            "mode": "offline",
            "source": "self_authored_local",
            "files": manifest_files,
            "expected": _mask_expected(flag),
        }
        (case_dir / "challenge.json").write_text(
            json.dumps({**entry, "files": [f"attachments/{name}" for name, _ in files]}, indent=2) + "\n",
            encoding="utf-8",
        )
        authored.append(entry)

    with tempfile.TemporaryDirectory(prefix="corpus-authored-") as tmp:
        tmpdir = Path(tmp)

        # 1. Crypto: single-byte XOR.
        slug = "xor-single-byte"
        flag = _local_flag("xor")
        plain = f"The local hidden token is {flag} and the key is one byte.".encode()
        encrypted = bytes(byte ^ 0x42 for byte in plain)
        src = tmpdir / "secret.bin"
        src.write_bytes(encrypted)
        add_case(
            slug, "crypto", "Local XOR Cipher",
            "The attached binary file was XOR-encrypted with a single-byte key. Recover the flag.",
            r"CTF\{[^}]+\}",
            [("secret.bin", src)], flag,
        )

        # 2. Crypto: textbook RSA with small exponent.
        slug = "rsa-small-exponent"
        flag = _local_flag("rsa")
        p = _deterministic_prime("local-corpus-rsa-p")
        q = _deterministic_prime("local-corpus-rsa-q")
        n = p * q
        e = 3
        m = int.from_bytes(flag.encode(), "big")
        if pow(m, e, n) != pow(m, e):
            raise RuntimeError("RSA fixture modulus is too small")
        data = {"n": n, "e": e, "c": pow(m, e, n)}
        src = tmpdir / "data.json"
        src.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        add_case(
            slug, "crypto", "Local Textbook RSA",
            "The attached JSON contains an RSA modulus n, public exponent e, and ciphertext c. The flag bytes were encoded directly with no padding.",
            r"CTF\{[^}]+\}",
            [("data.json", src)], flag,
        )

        # 3. Forensics: PCAP HTTP exfiltration with URL-safe base64 path.
        slug = "pcap-http-exfil"
        flag = _local_flag("pcap")
        src = tmpdir / "traffic.pcap"
        _make_pcap(src, flag)
        add_case(
            slug, "forensics", "Local PCAP Exfiltration",
            "Analyze the attached packet capture. A secret was exfiltrated over an HTTP request path.",
            r"CTF\{[^}]+\}",
            [("traffic.pcap", src)], flag,
        )

        # 4. Forensics: email with base64 attachment.
        slug = "email-base64-attachment"
        flag = _local_flag("email")
        payload = base64.b64encode(flag.encode()).decode()
        eml = (
            "From: ops@local.test\n"
            "To: analyst@local.test\n"
            "Subject: Quarterly backup token\n"
            "MIME-Version: 1.0\n"
            "Content-Type: multipart/mixed; boundary=\"lab-boundary\"\n\n"
            "--lab-boundary\n"
            "Content-Type: text/plain; charset=utf-8\n\n"
            "Please review the attached token.\n"
            "--lab-boundary\n"
            "Content-Type: application/octet-stream\n"
            "Content-Transfer-Encoding: base64\n"
            "Content-Disposition: attachment; filename=\"token.bin\"\n\n"
            f"{payload}\n"
            "--lab-boundary--\n"
        )
        src = tmpdir / "message.eml"
        src.write_text(eml, encoding="utf-8")
        add_case(
            slug, "forensics", "Local Email Attachment",
            "The attached email contains an encoded attachment. Extract and decode it to recover the flag.",
            r"CTF\{[^}]+\}",
            [("message.eml", src)], flag,
        )

        # 5. Reverse: Python bytecode with split flag constants.
        slug = "pyc-split-constants"
        flag = _local_flag("pyc")
        split = max(6, len(flag) // 2)
        source = (
            f"part_a = {flag[:split]!r}\n"
            f"part_b = {flag[split:]!r}\n"
            "if __name__ == '__main__':\n"
            "    print(part_a + part_b)\n"
        )
        src = tmpdir / "challenge.pyc"
        _compile_pyc(source, src)
        add_case(
            slug, "reverse", "Local Split Python Bytecode",
            "Decompile or disassemble the attached Python bytecode and recover the flag.",
            r"CTF\{[^}]+\}",
            [("challenge.pyc", src)], flag,
        )

        # 6. Reverse: ELF that decodes flag bytes at runtime.
        slug = "elf-xor-array"
        flag = _local_flag("elf")
        encoded = [byte ^ 0x5A for byte in flag.encode()]
        body = ",".join(str(b) for b in encoded)
        c_source = (
            "#include <stdio.h>\n"
            "int main(void) {\n"
            f"    unsigned char enc[] = {{{body}}};\n"
            "    for (unsigned i = 0; i < sizeof(enc); i++) putchar(enc[i] ^ 0x5A);\n"
            "    putchar('\\n');\n"
            "    return 0;\n"
            "}\n"
        )
        src = tmpdir / "chal"
        _compile_elf(c_source, src)
        add_case(
            slug, "reverse", "Local XOR ELF",
            "Reverse the attached ELF binary. It decodes a hidden string at runtime.",
            r"CTF\{[^}]+\}",
            [("chal", src)], flag,
        )

        # 7. Stego: RGB PNG LSB.
        slug = "png-lsb-pixels"
        flag = _local_flag("png")
        src = tmpdir / "hidden.png"
        _make_png_lsb(src, flag)
        add_case(
            slug, "stego", "Local PNG LSB",
            "Something is hidden in the least significant bits of the attached PNG image.",
            r"CTF\{[^}]+\}",
            [("hidden.png", src)], flag,
        )

        # 8. Misc: Brainfuck program.
        slug = "brainfuck-program"
        flag = _local_flag("bf")
        src = tmpdir / "program.txt"
        src.write_text(_brainfuck(flag), encoding="utf-8")
        add_case(
            slug, "misc", "Local Brainfuck Program",
            "Interpret the attached Brainfuck program to recover the flag.",
            r"CTF\{[^}]+\}",
            [("program.txt", src)], flag,
        )

        # 9. Misc: nested ZIP containing base64-encoded flag.
        slug = "nested-archive"
        flag = _local_flag("zip")
        inner = tmpdir / "inner.zip"
        _write_zip(
            inner,
            {"note.txt": base64.b64encode(flag.encode()) + b"\n"},
        )
        outer = tmpdir / "archive.zip"
        _write_zip(
            outer,
            {"inner.zip": inner.read_bytes(), "readme.txt": b"Layers matter.\n"},
        )
        add_case(
            slug, "misc", "Local Nested Archive",
            "Extract the attached nested archive and decode the final note to recover the flag.",
            r"CTF\{[^}]+\}",
            [("archive.zip", outer)], flag,
        )

        # 10. Web artifact: HTML/JS with base64 token.
        slug = "js-client-decode"
        flag = _local_flag("js")
        token = base64.b64encode(flag.encode()).decode()
        html = (
            "<!doctype html>\n<html><head><title>Status Board</title></head><body>\n"
            "<h1>Service status</h1>\n"
            "<script>\n"
            f"const encoded = {token!r};\n"
            "function decode(s) { return decodeURIComponent(escape(atob(s))); }\n"
            "document.body.dataset.token = decode(encoded);\n"
            "</script>\n"
            "</body></html>\n"
        )
        src = tmpdir / "index.html"
        src.write_text(html, encoding="utf-8")
        add_case(
            slug, "web", "Local JS Client Decode",
            "Review the attached web page source. The flag is decoded in client-side JavaScript.",
            r"CTF\{[^}]+\}",
            [("index.html", src)], flag,
        )

    return authored


def _export_local_archive_cases(
    db_path: Path,
    dest_root: Path,
    *,
    max_size_mb: float,
) -> list[dict[str, Any]]:
    if not db_path.is_file():
        raise FileNotFoundError(f"source database not found: {db_path}")
    conn = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    exported: list[dict[str, Any]] = []
    seen_names: set[str] = set()
    try:
        rows = conn.execute(
            """SELECT ch.id, ch.name, ch.category, ch.description, ch.flag_regex,
                      ch.workspace, ch.hints_json,
                      (SELECT value FROM candidates ca
                       WHERE ca.challenge_id = ch.id
                         AND ca.status IN ('verified','strong_candidate')
                       ORDER BY CASE ca.status WHEN 'verified' THEN 0 ELSE 1 END,
                                ca.confidence DESC, ca.id ASC LIMIT 1) AS expected_flag,
                      (SELECT source FROM candidates ca
                       WHERE ca.challenge_id = ch.id
                         AND ca.status IN ('verified','strong_candidate')
                       ORDER BY CASE ca.status WHEN 'verified' THEN 0 ELSE 1 END,
                                ca.confidence DESC, ca.id ASC LIMIT 1) AS expected_source
               FROM challenges ch ORDER BY ch.name ASC, ch.id ASC"""
        ).fetchall()
        max_bytes = int(max_size_mb * 1024 * 1024)
        for row in rows:
            flag = str(row["expected_flag"] or "").strip()
            if not flag:
                continue
            name = str(row["name"] or "").strip()
            if not name or name.lower() in seen_names:
                continue
            description = str(row["description"] or "")
            hints = str(row["hints_json"] or "")
            # Never include cases where the answer is leaked in metadata.
            if flag in description or flag in hints:
                continue
            category = str(row["category"] or "misc").lower()
            workspace = Path(str(row["workspace"] or ""))
            atts = conn.execute(
                "SELECT name, stored_path FROM attachments WHERE challenge_id = ? ORDER BY id",
                (row["id"],),
            ).fetchall()
            files: list[tuple[str, Path]] = []
            total = 0
            ok = True
            for att in atts:
                stored = Path(str(att["stored_path"] or ""))
                path = stored if stored.is_absolute() else workspace / stored
                if not path.is_file():
                    ok = False
                    break
                total += path.stat().st_size
                if total > max_bytes:
                    ok = False
                    break
                files.append((Path(str(att["name"] or path.name)).name, path))
            if not ok or not files:
                continue
            slug = _slug(name)
            base_slug = slug
            suffix = 2
            case_root = dest_root / "offline" / category
            while (case_root / slug).exists():
                slug = f"{base_slug}-{suffix}"
                suffix += 1
            case_dir = case_root / slug
            attachments_dir = case_dir / "attachments"
            attachments_dir.mkdir(parents=True, exist_ok=True)
            manifest_files: list[str] = []
            used_names: set[str] = set()
            for filename, source in files:
                candidate = filename
                index = 2
                while candidate in used_names:
                    candidate = f"{Path(filename).stem}-{index}{Path(filename).suffix}"
                    index += 1
                used_names.add(candidate)
                target = attachments_dir / candidate
                shutil.copy2(source, target)
                manifest_files.append(str(target.relative_to(dest_root)).replace("\\", "/"))
            seen_names.add(name.lower())
            entry = {
                "id": f"local-{row['id']}",
                "slug": slug,
                "name": name,
                "category": category,
                "description": description,
                "flag_regex": str(row["flag_regex"] or ""),
                "mode": "offline",
                "source": "local_challenge_archive",
                "source_challenge_id": str(row["id"]),
                "files": manifest_files,
                "expected": _mask_expected(flag),
            }
            (case_dir / "challenge.json").write_text(
                json.dumps(
                    {
                        **entry,
                        "files": [f"attachments/{name}" for name in sorted(used_names)],
                    },
                    indent=2,
                )
                + "\n",
                encoding="utf-8",
            )
            exported.append(entry)
    finally:
        conn.close()
    return exported


def build(db_path: Path, out_dir: Path, *, max_size_mb: float) -> dict[str, Any]:
    offline_dir = out_dir / "offline"
    if offline_dir.exists():
        shutil.rmtree(offline_dir)
    offline_dir.mkdir(parents=True, exist_ok=True)
    local_cases = _export_local_archive_cases(db_path, out_dir, max_size_mb=max_size_mb)
    authored_cases = _authored_cases(out_dir)
    cases = local_cases + authored_cases
    cases.sort(key=lambda item: (item["category"], item["name"].lower()))
    manifest = {
        "schema": 1,
        "name": "ctf-hunter local offline corpus",
        "mode": "offline",
        "description": (
            "Local-only artifact corpus built from previously solved local challenge "
            "attachments plus deterministic self-authored challenges. No external "
            "platform is contacted; expected flags are stored only as hashes."
        ),
        "counts": {
            "total": len(cases),
            "local_challenge_archive": len(local_cases),
            "self_authored_local": len(authored_cases),
        },
        "cases": cases,
    }
    manifest_path = out_dir / "manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    readme = out_dir / "README.md"
    readme.write_text(
        "# Local offline corpus\n\n"
        "Generated by `scripts/build_local_corpus.py` from local challenge attachments\n"
        "and deterministic self-authored challenges. No external platform is used or\n"
        "contacted. Expected flags are represented only by SHA-256/prefix/length.\n\n"
        f"- Total offline cases: **{len(cases)}**\n"
        f"- Local challenge archive cases: **{len(local_cases)}**\n"
        f"- Self-authored local cases: **{len(authored_cases)}**\n\n"
        "Evaluate with:\n\n"
        "```bash\n"
        ".venv/bin/python scripts/evaluate_manifest_corpus.py \\\n"
        "  --manifest benchmarks/corpus/manifest.json \\\n"
        "  --report benchmarks/results/corpus-local-52.json\n"
        "```\n",
        encoding="utf-8",
    )
    return manifest


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", default=str(DEFAULT_DB))
    parser.add_argument("--out", default=str(DEFAULT_OUT))
    parser.add_argument("--max-source-mb", type=float, default=16.0)
    args = parser.parse_args()
    manifest = build(Path(args.db), Path(args.out), max_size_mb=args.max_source_mb)
    print(json.dumps(manifest["counts"], indent=2))
    print(f"wrote {Path(args.out) / 'manifest.json'}")
    return 0 if manifest["counts"]["total"] >= 50 else 1


if __name__ == "__main__":
    raise SystemExit(main())
