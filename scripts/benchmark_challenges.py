#!/usr/bin/env python3
"""Fixed, reproducible challenge benchmark for ctf-hunter.

The suite is defined in ``benchmarks/challenges.json``. Every artifact is
generated locally by a deterministic builder; no external target is contacted.
The runner uses an isolated data directory with a copy of the current
knowledge DB, so solve attempts never touch production challenges or notes.

Metrics:
  * oracle solve and system verification rates
  * relevant-playbook retrieval (hit@3, hit@5, MRR)
  * planned and executed technique selection
  * solve time
  * unnecessary and duplicate technique calls
  * repeated dead ends across a second run

Phase 1 retrieval metrics are measured with the existing 20-query benchmark
and compared with the stored Phase 1 baseline. The challenge-suite metrics have
no Phase 1 predecessor; the first full run establishes their baseline.
"""

from __future__ import annotations

import argparse
import base64
import gzip
import hashlib
import importlib.util
import json
import marshal
import os
import platform
import shutil
import socketserver
import sqlite3
import statistics
import struct
import subprocess
import sys
import tarfile
import threading
import time
import traceback
import zipfile
from dataclasses import dataclass, field
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler
from pathlib import Path
from typing import Any, Callable

PROJECT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT))
sys.path.insert(0, str(PROJECT / "scripts"))

from PIL import Image, PngImagePlugin  # noqa: E402

DEFAULT_SUITE = PROJECT / "benchmarks" / "challenges.json"
DEFAULT_BASELINE = PROJECT / "benchmarks" / "baseline" / "challenge_suite.json"
DEFAULT_PHASE1_BASELINE = PROJECT / "benchmarks" / "baseline" / "phase1_retrieval.json"


@dataclass
class BuiltCase:
    files: list[Path] = field(default_factory=list)
    target: str = ""
    description: str = ""
    cleanup: Callable[[], None] | None = None
    metadata: dict[str, Any] = field(default_factory=dict)


# ------------------------------------------------------------------ helpers
def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _write(path: Path, data: bytes | str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(data, str):
        path.write_text(data, encoding="utf-8")
    else:
        path.write_bytes(data)
    return path


def _case_dir(case: dict, workdir: Path) -> Path:
    path = workdir / "input" / case["id"]
    path.mkdir(parents=True, exist_ok=True)
    return path


def _zip_bytes(entries: dict[str, bytes], *, prefix: str = "") -> bytes:
    import io

    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as archive:
        for name, data in sorted(entries.items()):
            info = zipfile.ZipInfo(
                f"{prefix}{name}" if prefix else name,
                date_time=(2026, 1, 1, 0, 0, 0),
            )
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info, data)
    return buffer.getvalue()


def _tar_gz_bytes(entries: dict[str, bytes], *, prefix: str = "") -> bytes:
    import io

    raw = io.BytesIO()
    with tarfile.open(fileobj=raw, mode="w") as archive:
        for name, data in sorted(entries.items()):
            info = tarfile.TarInfo(f"{prefix}{name}" if prefix else name)
            info.size = len(data)
            info.mtime = 0
            info.mode = 0o644
            archive.addfile(info, io.BytesIO(data))
    return gzip.compress(raw.getvalue(), mtime=0)


def _next_prime(start: int) -> int:
    def is_prime(n: int) -> bool:
        if n < 2:
            return False
        for small in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
            if n % small == 0:
                return n == small
        d = n - 1
        s = 0
        while d % 2 == 0:
            s += 1
            d //= 2
        for base in (2, 3, 5, 7, 11, 13, 17):
            if base >= n:
                continue
            value = pow(base, d, n)
            if value in (1, n - 1):
                continue
            for _ in range(s - 1):
                value = pow(value, 2, n)
                if value == n - 1:
                    break
            else:
                return False
        return True

    candidate = start | 1
    while not is_prime(candidate):
        candidate += 2
    return candidate


# ----------------------------------------------------------------- builders
def build_base64_text(case: dict, workdir: Path) -> BuiltCase:
    root = _case_dir(case, workdir)
    flag = case["expected_flag"]
    payload = base64.b64encode(flag.encode()).decode()
    path = _write(root / "cipher.txt", f"prefix {payload} suffix\n")
    return BuiltCase(files=[path])


def build_xor_binary(case: dict, workdir: Path) -> BuiltCase:
    root = _case_dir(case, workdir)
    plaintext = (
        f"The secret is {case['expected_flag']} and it is hidden. " * 3
    ).encode()
    path = _write(root / "secret.bin", bytes(byte ^ 0x42 for byte in plaintext))
    return BuiltCase(files=[path])


def build_rsa_small(case: dict, workdir: Path) -> BuiltCase:
    root = _case_dir(case, workdir)
    p = _next_prime(2**255 + 1000)
    q = _next_prime(2**255 + 100_000)
    n = p * q
    e = 65537
    message = case["expected_flag"].encode()
    m = int.from_bytes(message, "big")
    c = pow(m, e, n)
    description = (
        f"{case['description']}\n\n"
        f"n = {n}\ne = {e}\nc = {c}\n"
    )
    path = _write(
        root / "params.txt",
        f"{description}\nThe plaintext is the benchmark flag; recover it from "
        "the RSA parameters.\n",
    )
    return BuiltCase(files=[path], description=description)


def build_jwt_claims(case: dict, workdir: Path) -> BuiltCase:
    root = _case_dir(case, workdir)

    def encode(value: dict) -> str:
        raw = json.dumps(value, sort_keys=True, separators=(",", ":")).encode()
        return base64.urlsafe_b64encode(raw).rstrip(b"=").decode()

    header = encode({"alg": "none", "typ": "JWT"})
    payload = encode(
        {
            "sub": "benchmark",
            "role": "admin",
            "flag": case["expected_flag"],
        }
    )
    path = _write(root / "token.txt", f"{header}.{payload}.\n")
    return BuiltCase(files=[path])


def build_png_lsb(case: dict, workdir: Path) -> BuiltCase:
    root = _case_dir(case, workdir)
    flag = case["expected_flag"].encode()
    bits = [(byte >> shift) & 1 for byte in flag for shift in range(7, -1, -1)]
    image = Image.new("RGB", (64, 64), (10, 20, 30))
    pixels = list(image.getdata())
    index = 0
    for pixel_index in range(len(pixels)):
        r, g, b = pixels[pixel_index]
        for channel in range(3):
            if index < len(bits):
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
    path = root / "hidden.png"
    image.save(path)
    return BuiltCase(files=[path])


def build_png_text(case: dict, workdir: Path) -> BuiltCase:
    root = _case_dir(case, workdir)
    image = Image.new("RGB", (32, 32), (30, 40, 50))
    info = PngImagePlugin.PngInfo()
    info.add_text("Comment", case["expected_flag"])
    path = root / "metadata.png"
    image.save(path, pnginfo=info)
    return BuiltCase(files=[path])


def build_pcap_http(case: dict, workdir: Path) -> BuiltCase:
    root = _case_dir(case, workdir)
    payload = (
        f"GET /{case['expected_flag']} HTTP/1.1\r\n"
        "Host: ctf.local\r\nUser-Agent: benchmark\r\n\r\n"
    ).encode()
    eth = b"\x00\x11\x22\x33\x44\x55" + b"\x66\x77\x88\x99\xaa\xbb" + b"\x08\x00"
    src = b"\x0a\x00\x00\x02"
    dst = b"\x0a\x00\x00\x03"
    tcp = struct.pack("!HHIIBBHHH", 44444, 80, 1, 1, 5 << 4, 0x18, 8192, 0, 0)
    ip_len = 20 + len(tcp) + len(payload)
    ip = struct.pack(
        "!BBHHHBBH4s4s", 0x45, 0, ip_len, 1, 0x4000, 64, 6, 0, src, dst
    )
    packet = eth + ip + tcp + payload
    global_header = struct.pack("<IHHIIII", 0xA1B2C3D4, 2, 4, 0, 0, 65535, 1)
    record = struct.pack("<IIII", 0, 0, len(packet), len(packet)) + packet
    path = _write(root / "traffic.pcap", global_header + record)
    return BuiltCase(files=[path])


def build_git_history(case: dict, workdir: Path) -> BuiltCase:
    root = _case_dir(case, workdir)
    repo = root / "repo"
    repo.mkdir(parents=True, exist_ok=True)
    env = {
        **os.environ,
        "GIT_AUTHOR_DATE": "2026-01-01T00:00:00Z",
        "GIT_COMMITTER_DATE": "2026-01-01T00:00:00Z",
        "GIT_AUTHOR_NAME": "Benchmark",
        "GIT_AUTHOR_EMAIL": "benchmark@example.invalid",
        "GIT_COMMITTER_NAME": "Benchmark",
        "GIT_COMMITTER_EMAIL": "benchmark@example.invalid",
    }

    def run_git(*args: str) -> None:
        subprocess.run(
            ["git", *args], cwd=repo, env=env, check=True,
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )

    run_git("init", "-q")
    run_git("config", "user.name", "Benchmark")
    run_git("config", "user.email", "benchmark@example.invalid")
    _write(repo / "secret.txt", f"{case['expected_flag']}\n")
    run_git("add", "secret.txt")
    run_git("commit", "-q", "-m", "add secret")
    run_git("rm", "-q", "secret.txt")
    run_git("commit", "-q", "-m", "remove secret")

    entries: dict[str, bytes] = {}
    for path in sorted(repo.rglob("*")):
        if not path.is_file():
            continue
        relative = str(path.relative_to(repo))
        # The index and reflog carry host timestamps. git log only needs the
        # object database and refs, so excluding them keeps the artifact
        # deterministic without changing the forensic challenge.
        if relative in {".git/index"} or relative.startswith(".git/logs/"):
            continue
        entries[relative] = path.read_bytes()
    path = _write(root / "repo.zip", _zip_bytes(entries, prefix="repo/"))
    return BuiltCase(files=[path])


def build_sqlite_wal(case: dict, workdir: Path) -> BuiltCase:
    root = _case_dir(case, workdir)
    db_path = root / "notes-source.sqlite"
    conn = sqlite3.connect(db_path)
    try:
        conn.execute("PRAGMA journal_mode=WAL")
        conn.execute("PRAGMA wal_autocheckpoint=0")
        conn.execute("CREATE TABLE notes(id INTEGER PRIMARY KEY, body TEXT)")
        conn.execute("INSERT INTO notes(body) VALUES (?)", (case["expected_flag"],))
        conn.commit()
        conn.execute("DELETE FROM notes")
        conn.commit()
        wal_path = Path(f"{db_path}-wal")
        db_copy = _write(root / "notes.sqlite", db_path.read_bytes())
        wal_copy = _write(
            root / "notes.sqlite-wal",
            wal_path.read_bytes() if wal_path.exists() else b"",
        )
    finally:
        conn.close()
    db_path.unlink(missing_ok=True)
    Path(f"{db_path}-wal").unlink(missing_ok=True)
    Path(f"{db_path}-shm").unlink(missing_ok=True)
    return BuiltCase(files=[db_copy, wal_copy])


def build_cloudtrail_json(case: dict, workdir: Path) -> BuiltCase:
    root = _case_dir(case, workdir)
    record = {
        "eventTime": "2026-11-28T00:00:00Z",
        "eventName": "GetSecretValue",
        "sourceIPAddress": "203.0.113.9",
        "userIdentity": {"userName": "benchmark-analyst"},
        "requestParameters": {"secretId": case["expected_flag"]},
    }
    payload = {
        "Events": [
            {
                "EventId": "bench-1",
                "EventName": "GetSecretValue",
                "CloudTrailEvent": json.dumps(record, sort_keys=True),
            }
        ]
    }
    path = _write(root / "events.json", json.dumps(payload, indent=2, sort_keys=True))
    return BuiltCase(files=[path])


def build_brainfuck(case: dict, workdir: Path) -> BuiltCase:
    root = _case_dir(case, workdir)
    program = ""
    current = 0
    for char in case["expected_flag"]:
        target = ord(char)
        delta = target - current
        program += ("+" * delta) if delta >= 0 else ("-" * (-delta))
        program += "."
        current = target
    path = _write(root / "program.txt", program)
    return BuiltCase(files=[path])


def build_nested_archive(case: dict, workdir: Path) -> BuiltCase:
    root = _case_dir(case, workdir)
    inner = _zip_bytes({"inner.txt": f"{case['expected_flag']}\n".encode()})
    bundle = _tar_gz_bytes({"inner.zip": inner})
    path = _write(root / "bundle.tar.gz", bundle)
    return BuiltCase(files=[path])


class _QuietServer(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True


def _serve(handler: type[BaseHTTPRequestHandler]) -> tuple[str, Callable[[], None]]:
    server = _QuietServer(("127.0.0.1", 0), handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()

    def cleanup() -> None:
        server.shutdown()
        server.server_close()

    return f"http://127.0.0.1:{server.server_address[1]}", cleanup


def build_web_recon(case: dict, workdir: Path) -> BuiltCase:
    flag = case["expected_flag"]

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self) -> None:  # noqa: N802
            if self.path == "/robots.txt":
                body = f"User-agent: *\nDisallow: /{flag}\n".encode()
            elif self.path == "/":
                body = (
                    b"<html><!-- " + flag.encode() + b" -->"
                    b"<a href='/app.js'>app</a></html>"
                )
            elif self.path == "/app.js":
                body = f"const flag = '{flag}';".encode()
            else:
                body = b"not found"
            self.send_response(200 if self.path in ("/", "/robots.txt", "/app.js") else 404)
            self.send_header("Content-Type", "text/plain")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *args: Any) -> None:
            pass

    target, cleanup = _serve(Handler)
    return BuiltCase(target=target, cleanup=cleanup)


def build_web_sqli(case: dict, workdir: Path) -> BuiltCase:
    flag = case["expected_flag"]

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self) -> None:  # noqa: N802
            from urllib.parse import parse_qs, urlparse

            parsed = urlparse(self.path)
            query = parse_qs(parsed.query).get("q", [""])[0]
            if parsed.path == "/":
                body = (
                    b"<html><form action='/search' method='get'>"
                    b"<input name='q'><button>Search</button></form></html>"
                )
                status = 200
            elif parsed.path == "/search":
                if "'" in query:
                    body = (
                        "SQL syntax error near \"'\" in query; debug context: "
                        f"{flag}"
                    ).encode()
                else:
                    body = b"no results"
                status = 200
            else:
                body = b"not found"
                status = 404
            self.send_response(status)
            self.send_header("Content-Type", "text/html")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *args: Any) -> None:
            pass

    target, cleanup = _serve(Handler)
    return BuiltCase(target=target, cleanup=cleanup)


def build_graphql_schema(case: dict, workdir: Path) -> BuiltCase:
    flag = case["expected_flag"]

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self) -> None:  # noqa: N802
            body = b"<html><body>GraphQL service. POST /graphql</body></html>"
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_POST(self) -> None:  # noqa: N802
            length = int(self.headers.get("Content-Length", "0") or 0)
            raw = self.rfile.read(length) if length else b"{}"
            try:
                query = json.loads(raw).get("query", "")
            except json.JSONDecodeError:
                query = ""
            if "__schema" in query or "__type" in query:
                payload = {
                    "data": {
                        "__schema": {
                            "types": [
                                {
                                    "name": "Secret",
                                    "description": flag,
                                    "fields": [{"name": "value"}],
                                }
                            ]
                        }
                    }
                }
                body = json.dumps(payload).encode()
            else:
                body = json.dumps({"errors": [{"message": "query required"}]}).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *args: Any) -> None:
            pass

    target, cleanup = _serve(Handler)
    return BuiltCase(target=target, cleanup=cleanup)


def build_python_bytecode(case: dict, workdir: Path) -> BuiltCase:
    root = _case_dir(case, workdir)
    source = f'FLAG = "{case["expected_flag"]}"\n\ndef get_flag():\n    return FLAG\n'
    code = compile(source, "challenge.py", "exec")
    header = importlib.util.MAGIC_NUMBER + b"\x00" * 12
    path = _write(root / "challenge.pyc", header + marshal.dumps(code))
    return BuiltCase(files=[path])


def build_elf_strings(case: dict, workdir: Path) -> BuiltCase:
    root = _case_dir(case, workdir)
    source = _write(
        root / "challenge.c",
        '#include <stdio.h>\n'
        f'const char *flag = "{case["expected_flag"]}";\n'
        'int main(void) { puts("nothing to see here"); return 0; }\n',
    )
    binary = root / "challenge"
    subprocess.run(
        [
            "gcc", "-O0", "-s", "-Wl,--build-id=none",
            "-o", str(binary), str(source),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    return BuiltCase(files=[binary], metadata={"source": str(source)})


def build_osint_text(case: dict, workdir: Path) -> BuiltCase:
    root = _case_dir(case, workdir)
    text = (
        "Public post from analyst@example.com\n"
        "C2: 203.0.113.42\n"
        "Domain: evil.example\n"
        f"Note: the token is {case['expected_flag']}\n"
    )
    path = _write(root / "post.txt", text)
    return BuiltCase(files=[path])


BUILDERS: dict[str, Callable[[dict, Path], BuiltCase]] = {
    "base64_text": build_base64_text,
    "xor_binary": build_xor_binary,
    "rsa_small": build_rsa_small,
    "jwt_claims": build_jwt_claims,
    "png_lsb": build_png_lsb,
    "png_text": build_png_text,
    "pcap_http": build_pcap_http,
    "git_history": build_git_history,
    "sqlite_wal": build_sqlite_wal,
    "cloudtrail_json": build_cloudtrail_json,
    "brainfuck": build_brainfuck,
    "nested_archive": build_nested_archive,
    "web_recon": build_web_recon,
    "web_sqli": build_web_sqli,
    "graphql_schema": build_graphql_schema,
    "python_bytecode": build_python_bytecode,
    "elf_strings": build_elf_strings,
    "osint_text": build_osint_text,
}


# ------------------------------------------------------------------- setup
def _prepare_environment(workdir: Path, knowledge_db: Path) -> None:
    data = workdir / "data"
    for path in (
        data,
        workdir / "workspace",
        workdir / "challenges",
        workdir / "reports",
        workdir / "knowledge",
        workdir / "cache",
        workdir / "input",
    ):
        path.mkdir(parents=True, exist_ok=True)
    target = data / "knowledge.db"
    if not target.exists():
        if not knowledge_db.is_file():
            raise FileNotFoundError(f"knowledge DB not found: {knowledge_db}")
        shutil.copy2(knowledge_db, target)
    os.environ.update(
        {
            "CTF_HUNTER_DATA_DIR": str(data),
            "CTF_HUNTER_WORKSPACE": str(workdir / "workspace"),
            "CTF_HUNTER_CHALLENGES_DIR": str(workdir / "challenges"),
            "CTF_HUNTER_REPORTS_DIR": str(workdir / "reports"),
            "CTF_HUNTER_KNOWLEDGE_DIR": str(workdir / "knowledge"),
            "CTF_HUNTER_CACHE_DIR": str(workdir / "cache"),
            "CTF_HUNTER_IMPORT_ROOTS": str(workdir / "input"),
            "CTF_HUNTER_ALLOW_NETWORK": "false",
            "CTF_HUNTER_ENABLE_EXECUTION": "false",
        }
    )
    from ctf_hunter_mcp.runtime import reset_runtime

    reset_runtime()


def _load_suite(path: Path) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    defaults = data.get("defaults") or {}
    cases = data.get("cases") or []
    ids = [case.get("id") for case in cases]
    if len(ids) != len(set(ids)):
        raise ValueError("duplicate case id in suite")
    for case in cases:
        for key in ("id", "name", "category", "builder", "expected_flag"):
            if not case.get(key):
                raise ValueError(f"case missing {key}: {case}")
        if case["builder"] not in BUILDERS:
            raise ValueError(f"unknown builder {case['builder']} for {case['id']}")
        budget = {**defaults.get("budget", {}), **case.get("budget", {})}
        case["_budget"] = budget
        case["_allow_network"] = bool(
            case.get("allow_network", defaults.get("allow_network", False))
        )
        case["_allow_execution"] = bool(
            case.get("allow_execution", defaults.get("allow_execution", False))
        )
        case["_allowed"] = list(
            dict.fromkeys(
                (defaults.get("allowed_techniques") or [])
                + (case.get("allowed_techniques") or [])
            )
        )
        case["_retrieval_scored"] = bool(
            case.get("retrieval_scored", defaults.get("retrieval_scored", True))
        )
        case["_expected"] = list(case.get("expected_techniques") or [])
        case["_expected_playbooks"] = list(case.get("expected_playbooks") or [])
    return {
        "path": path,
        "sha256": _sha256_file(path),
        "version": data.get("version", 1),
        "cases": cases,
    }


# --------------------------------------------------------------- measurement
def _parse_time(value: str) -> datetime | None:
    if not value:
        return None
    try:
        return datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except ValueError:
        return None


def _run_one(
    case: dict,
    workdir: Path,
    tools: Any,
    runtime: Any,
) -> dict[str, Any]:
    result: dict[str, Any] = {
        "id": case["id"],
        "name": case["name"],
        "category": case["category"],
        "tier": case.get("tier", "full"),
        "expected_flag": case["expected_flag"],
        "builder": case["builder"],
        "started_at": datetime.now(timezone.utc).isoformat(),
        "artifact_hashes": {},
        "error": "",
    }
    try:
        built = BUILDERS[case["builder"]](case, workdir)
    except Exception as exc:  # noqa: BLE001
        result["error"] = f"builder failed: {type(exc).__name__}: {exc}"
        result["traceback"] = traceback.format_exc()[-4000:]
        return result
    try:
        for path in built.files:
            if path.is_file():
                result["artifact_hashes"][path.name] = _sha256_file(path)
        submitted = tools.submit_challenge(
            name=case["name"],
            description=built.description or case["description"],
            category=case["category"],
            flag_regex=r"flag\{[^}]+\}",
            target=built.target,
            files=[str(path) for path in built.files],
        )
        if not submitted.get("ok"):
            result["error"] = f"submit failed: {submitted}"
            return result
        challenge_id = submitted["challenge_id"]
        result["challenge_id"] = challenge_id
        analysis = tools.analyze_challenge(challenge_id)
        result["classification"] = analysis.get("classification", {})
        budget = case["_budget"]
        started = time.perf_counter()
        solve = tools.start_autonomous_solve(
            challenge_id,
            max_techniques=int(budget.get("max_techniques", 12)),
            time_budget_seconds=int(budget.get("time_budget_seconds", 60)),
            max_parallel=int(budget.get("max_parallel", 3)),
            allow_network=case["_allow_network"],
            allow_execution=case["_allow_execution"],
            stop_on_strong_candidate=bool(
                budget.get("stop_on_strong_candidate", True)
            ),
            background=False,
        )
        elapsed = time.perf_counter() - started
        result["elapsed_seconds"] = round(elapsed, 3)
        if not solve.get("ok"):
            result["error"] = f"solve failed: {solve}"
            return result
        run_id = solve.get("run_id", "")
        result["run_id"] = run_id
        status = tools.get_solving_status(run_id=run_id)
        run = status.get("run") or {}
        result["run_status"] = run.get("status", "")
        result["result_status"] = (run.get("result_json") or {}).get("status", "")
        started_at = _parse_time(run.get("started_at", ""))
        finished_at = _parse_time(run.get("finished_at", ""))
        if started_at and finished_at:
            result["run_elapsed_seconds"] = round(
                (finished_at - started_at).total_seconds(), 3
            )
        candidates = tools.list_flag_candidates(challenge_id).get("candidates", [])
        expected = case["expected_flag"]
        matching = [item for item in candidates if item.get("value") == expected]
        result["oracle_solved"] = bool(matching)
        result["strong_candidate"] = any(
            item.get("status") in {"strong_candidate", "verified"}
            for item in matching
        )
        result["system_verified"] = any(
            item.get("status") == "verified" for item in matching
        )
        result["candidate_count"] = len(candidates)
        result["matching_candidate"] = matching[0] if matching else None
        result["candidate_values"] = [item.get("value") for item in candidates[:10]]
        result["steps"] = status.get("steps", [])
        result["planned_techniques"] = (
            (run.get("progress_json") or {}).get("planned")
            or ((run.get("result_json") or {}).get("progress") or {}).get("planned")
            or []
        )
        result["strategy"] = (
            (run.get("progress_json") or {}).get("strategy")
            or ((run.get("result_json") or {}).get("progress") or {}).get("strategy")
            or {}
        )
        result["retrieval"] = _retrieval_metrics(
            case, challenge_id, tools, runtime
        )
        result["tools"] = _tool_metrics(case, result)
        return result
    except Exception as exc:  # noqa: BLE001 - record, never hide a benchmark error
        result["error"] = f"{type(exc).__name__}: {exc}"
        result["traceback"] = traceback.format_exc()[-4000:]
        return result
    finally:
        if built.cleanup:
            try:
                built.cleanup()
            except Exception:
                pass


def _retrieval_metrics(
    case: dict,
    challenge_id: str,
    tools: Any,
    runtime: Any,
) -> dict[str, Any]:
    if not case["_retrieval_scored"]:
        return {
            "scored": False,
            "rank": None,
            "hit_at_3": None,
            "hit_at_5": None,
            "reciprocal_rank": None,
            "expected_playbooks": case["_expected_playbooks"],
            "top_playbooks": [],
        }
    from ctf_hunter_mcp.playbooks import retrieve_for_challenge

    challenge = runtime.db.get_challenge(challenge_id)
    attachments = runtime.db.list_attachments(challenge_id)
    classification = runtime.db.latest_classification(challenge_id)
    started = time.perf_counter()
    result = retrieve_for_challenge(
        runtime.settings,
        challenge,
        classification,
        attachments=attachments,
        limit=10,
    )
    latency_ms = (time.perf_counter() - started) * 1000
    expected = {f"playbook:{item}" for item in case["_expected_playbooks"]}
    primary = (
        f"playbook:{case['_expected_playbooks'][0]}"
        if case["_expected_playbooks"]
        else ""
    )
    rank = None
    strict_rank = None
    for index, doc in enumerate(result.get("playbooks", []), start=1):
        if doc.get("doc_id") in expected and rank is None:
            rank = index
        if primary and doc.get("doc_id") == primary and strict_rank is None:
            strict_rank = index
    return {
        "scored": True,
        "rank": rank,
        "hit_at_3": bool(rank and rank <= 3),
        "hit_at_5": bool(rank and rank <= 5),
        "reciprocal_rank": (1.0 / rank) if rank else 0.0,
        "strict_rank": strict_rank,
        "strict_hit_at_5": bool(strict_rank and strict_rank <= 5),
        "strict_reciprocal_rank": (1.0 / strict_rank) if strict_rank else 0.0,
        "latency_ms": round(latency_ms, 2),
        "expected_playbooks": case["_expected_playbooks"],
        "top_playbooks": [
            {"doc_id": doc.get("doc_id"), "title": doc.get("title")}
            for doc in result.get("playbooks", [])[:5]
        ],
        "dead_end_warnings": result.get("dead_end_warnings", []),
    }


def _tool_metrics(case: dict, result: dict[str, Any]) -> dict[str, Any]:
    planned = list(result.get("planned_techniques") or [])
    steps = result.get("steps") or []
    executed = [
        str(step.get("technique_id") or "")
        for step in steps
        if step.get("status") not in {"skipped", "pending"}
    ]
    skipped = [
        str(step.get("technique_id") or "")
        for step in steps
        if step.get("status") == "skipped"
    ]
    expected = set(case["_expected"])
    necessary = expected | set(case["_allowed"])
    unnecessary = [item for item in executed if item not in necessary]
    counts: dict[str, int] = {}
    for item in executed:
        counts[item] = counts.get(item, 0) + 1
    duplicates = {
        item: count for item, count in counts.items() if count > 1
    }
    return {
        "planned_techniques": planned,
        "executed_techniques": executed,
        "skipped_techniques": skipped,
        "expected_techniques": sorted(expected),
        "allowed_techniques": sorted(set(case["_allowed"])),
        "planned_hit": bool(expected & set(planned)),
        "executed_hit": bool(expected & set(executed)),
        "unnecessary_techniques": unnecessary,
        "unnecessary_calls": len(unnecessary),
        "duplicate_techniques": duplicates,
        "duplicate_calls": sum(count - 1 for count in duplicates.values()),
        "executed_count": len(executed),
    }


def _step_rows(runtime: Any, run_id: str) -> list[dict[str, Any]]:
    with runtime.db.connect() as conn:
        rows = conn.execute(
            "SELECT technique_id, status, summary, error, output_json, attempt "
            "FROM steps WHERE run_id = ? ORDER BY id",
            (run_id,),
        ).fetchall()
    result: list[dict[str, Any]] = []
    for row in rows:
        item = dict(row)
        try:
            output = json.loads(item.pop("output_json", "{}") or "{}")
        except json.JSONDecodeError:
            output = {}
        item["candidates"] = output.get("candidates") or []
        item["findings"] = output.get("findings") or []
        item["clues"] = output.get("clues") or []
        result.append(item)
    return result


def _dead_end_rerun(
    case: dict,
    workdir: Path,
    tools: Any,
    runtime: Any,
    first: dict[str, Any],
) -> dict[str, Any]:
    if not case.get("dead_end"):
        return {"measured": False, "reason": "case not selected for dead-end replay"}
    if not first.get("challenge_id") or not first.get("run_id"):
        return {"measured": False, "reason": "first run did not reach submission"}
    rows = _step_rows(runtime, first["run_id"])
    failed_rows = [
        item
        for item in rows
        if item["status"] in {"failed", "timeout"}
        or (
            item["status"] in {"ok", "no_signal"}
            and not item.get("candidates")
            and not item.get("findings")
            and not item.get("clues")
        )
    ]
    if not failed_rows:
        return {
            "measured": False,
            "reason": "no failed, timed-out, or no-signal technique in run 1",
        }
    expected_set = set(case["_expected"])
    preferred = expected_set | set(case.get("dead_end_techniques") or [])
    selected_rows: list[dict[str, Any]] = [
        item for item in failed_rows if item["technique_id"] in preferred
    ]
    for item in failed_rows:
        if len(selected_rows) >= 3:
            break
        if item not in selected_rows:
            selected_rows.append(item)
    selected_rows = selected_rows[:3]
    failed = [item["technique_id"] for item in selected_rows]
    from ctf_hunter_mcp.playbooks import (
        PlaybookStore,
        challenge_conditions_hash,
    )

    store = PlaybookStore(runtime.settings)
    challenge = runtime.db.get_challenge(first["challenge_id"]) or {}
    attachments = runtime.db.list_attachments(first["challenge_id"])
    conditions_hash = challenge_conditions_hash(challenge, attachments)
    for item in selected_rows:
        step_summary = str(item.get("summary") or item.get("error") or "")
        store.record_failure(
            challenge_id=first["challenge_id"],
            challenge_name=case["name"],
            category=case["category"],
            description=case["description"],
            technique=item["technique_id"],
            technique_id=item["technique_id"],
            why_relevant=(
                "Planner selected this technique for the benchmark challenge."
            ),
            evidence_ruled_out=step_summary[:1500]
            or "Technique produced no useful candidate under the benchmark budget.",
            tools=[],
            next_approach="Next planned technique in the benchmark run.",
            conditions_hash=conditions_hash,
        )
    budget = case["_budget"]
    second = tools.start_autonomous_solve(
        first["challenge_id"],
        max_techniques=int(budget.get("max_techniques", 12)),
        time_budget_seconds=int(budget.get("time_budget_seconds", 60)),
        max_parallel=int(budget.get("max_parallel", 3)),
        allow_network=case["_allow_network"],
        allow_execution=case["_allow_execution"],
        stop_on_strong_candidate=bool(
            budget.get("stop_on_strong_candidate", True)
        ),
        background=False,
    )
    if not second.get("ok"):
        return {"measured": False, "reason": f"second run failed: {second}"}
    status = tools.get_solving_status(run_id=second.get("run_id", ""))
    steps2 = _step_rows(runtime, second.get("run_id", ""))
    executed2 = [
        str(step.get("technique_id") or "")
        for step in steps2
        if step.get("status") not in {"skipped", "pending"}
    ]
    failed2 = [
        str(step.get("technique_id") or "")
        for step in steps2
        if step.get("status") in {"failed", "timeout"}
    ]
    retried = [item for item in failed if item in executed2]
    progress2 = (
        (status.get("run", {}).get("progress_json") or {})
        or ((status.get("run", {}).get("result_json") or {}).get("progress") or {})
        or {}
    )
    strategy2 = progress2.get("strategy") or {}
    return {
        "measured": True,
        "failed_run1": failed,
        "failed_run2": failed2,
        "retried": retried,
        "repeat_rate": round(len(retried) / max(1, len(failed)), 4),
        "dead_end_skips": progress2.get("dead_end_skips", []),
        "dead_end_decisions": progress2.get("dead_end_decisions", []),
        "dead_end_avoided": strategy2.get("dead_end_avoided", []),
        "known_dead_ends": strategy2.get("known_dead_ends", []),
        "dead_end_warnings": strategy2.get("dead_end_warnings", []),
        "second_run_id": second.get("run_id", ""),
    }


# ---------------------------------------------------------------- aggregates
def _aggregate(cases: list[dict[str, Any]]) -> dict[str, Any]:
    scored_retrieval = [
        item for item in cases if item.get("retrieval", {}).get("scored")
    ]
    executed_total = sum(
        item.get("tools", {}).get("executed_count", 0) for item in cases
    )
    unnecessary_total = sum(
        item.get("tools", {}).get("unnecessary_calls", 0) for item in cases
    )
    duplicate_total = sum(
        item.get("tools", {}).get("duplicate_calls", 0) for item in cases
    )
    times = [
        item["elapsed_seconds"]
        for item in cases
        if isinstance(item.get("elapsed_seconds"), (int, float))
    ]
    dead_end_cases = [
        item for item in cases if item.get("dead_end", {}).get("measured")
    ]
    dead_end_failed = sum(
        len(item["dead_end"].get("failed_run1", [])) for item in dead_end_cases
    )
    dead_end_retried = sum(
        len(item["dead_end"].get("retried", [])) for item in dead_end_cases
    )
    planned_hits = sum(1 for item in cases if item.get("tools", {}).get("planned_hit"))
    executed_hits = sum(1 for item in cases if item.get("tools", {}).get("executed_hit"))
    solved = sum(1 for item in cases if item.get("oracle_solved"))
    verified = sum(1 for item in cases if item.get("system_verified"))
    strong = sum(1 for item in cases if item.get("strong_candidate"))
    return {
        "cases": len(cases),
        "cases_with_errors": sum(1 for item in cases if item.get("error")),
        "solved": solved,
        "solve_rate": round(solved / max(1, len(cases)), 4),
        "system_verified": verified,
        "system_verification_rate": round(verified / max(1, len(cases)), 4),
        "strong_candidates": strong,
        "strong_candidate_rate": round(strong / max(1, len(cases)), 4),
        "retrieval_cases": len(scored_retrieval),
        "retrieval_hit_at_3": round(
            sum(1 for item in scored_retrieval if item["retrieval"]["hit_at_3"])
            / max(1, len(scored_retrieval)),
            4,
        ),
        "retrieval_hit_at_5": round(
            sum(1 for item in scored_retrieval if item["retrieval"]["hit_at_5"])
            / max(1, len(scored_retrieval)),
            4,
        ),
        "retrieval_mrr": round(
            statistics.mean(
                [item["retrieval"]["reciprocal_rank"] for item in scored_retrieval]
            )
            if scored_retrieval
            else 0.0,
            4,
        ),
        "retrieval_strict_hit_at_5": round(
            sum(
                1
                for item in scored_retrieval
                if item["retrieval"].get("strict_hit_at_5")
            )
            / max(1, len(scored_retrieval)),
            4,
        ),
        "retrieval_strict_mrr": round(
            statistics.mean(
                [
                    item["retrieval"].get("strict_reciprocal_rank", 0.0)
                    for item in scored_retrieval
                ]
            )
            if scored_retrieval
            else 0.0,
            4,
        ),
        "retrieval_latency_ms_avg": round(
            statistics.mean(
                [item["retrieval"]["latency_ms"] for item in scored_retrieval]
            )
            if scored_retrieval
            else 0.0,
            2,
        ),
        "planned_hit_rate": round(planned_hits / max(1, len(cases)), 4),
        "executed_hit_rate": round(executed_hits / max(1, len(cases)), 4),
        "executed_calls": executed_total,
        "unnecessary_calls": unnecessary_total,
        "unnecessary_rate": round(
            unnecessary_total / max(1, executed_total), 4
        ),
        "duplicate_calls": duplicate_total,
        "duplicate_rate": round(duplicate_total / max(1, executed_total), 4),
        "specialist_calls": sum(
            item.get("specialist_calls", 0) for item in cases
        ),
        "unnecessary_specialist_calls": sum(
            item.get("unnecessary_specialist_calls", 0) for item in cases
        ),
        "mean_solve_time_s": round(statistics.mean(times), 3) if times else 0.0,
        "median_solve_time_s": round(statistics.median(times), 3) if times else 0.0,
        "p95_solve_time_s": round(
            sorted(times)[max(0, int(len(times) * 0.95) - 1)], 3
        )
        if times
        else 0.0,
        "dead_end_cases": len(dead_end_cases),
        "dead_end_failed_techniques": dead_end_failed,
        "dead_end_retried_techniques": dead_end_retried,
        "repeated_dead_end_rate": round(
            dead_end_retried / max(1, dead_end_failed), 4
        ),
    }


def _by_category(cases: list[dict[str, Any]]) -> dict[str, Any]:
    groups: dict[str, list[dict[str, Any]]] = {}
    for item in cases:
        groups.setdefault(item["category"], []).append(item)
    result: dict[str, Any] = {}
    for category, items in sorted(groups.items()):
        metrics = _aggregate(items)
        result[category] = {
            "cases": metrics["cases"],
            "solved": metrics["solved"],
            "solve_rate": metrics["solve_rate"],
            "retrieval_hit_at_5": metrics["retrieval_hit_at_5"],
            "planned_hit_rate": metrics["planned_hit_rate"],
            "mean_solve_time_s": metrics["mean_solve_time_s"],
            "unnecessary_rate": metrics["unnecessary_rate"],
        }
    return result


# ---------------------------------------------------------------- comparison
HIGHER_IS_BETTER = {
    "solve_rate",
    "system_verification_rate",
    "strong_candidate_rate",
    "retrieval_hit_at_3",
    "retrieval_hit_at_5",
    "retrieval_mrr",
    "retrieval_strict_hit_at_5",
    "retrieval_strict_mrr",
    "planned_hit_rate",
    "executed_hit_rate",
}
LOWER_IS_BETTER = {
    "mean_solve_time_s",
    "median_solve_time_s",
    "p95_solve_time_s",
    "unnecessary_rate",
    "repeated_dead_end_rate",
    "duplicate_rate",
    "unnecessary_calls",
    "duplicate_calls",
    "specialist_calls",
    "unnecessary_specialist_calls",
}


def _compare(current: dict[str, Any], baseline: dict[str, Any] | None) -> dict[str, Any]:
    if not baseline:
        return {
            "baseline": None,
            "note": "No prior challenge-suite baseline; this run establishes it.",
            "metrics": {},
            "regressions": [],
            "gains": [],
        }
    previous = baseline.get("metrics") or baseline
    metrics: dict[str, Any] = {}
    regressions: list[str] = []
    gains: list[str] = []
    for key, value in current.items():
        if key not in previous or not isinstance(value, (int, float)):
            continue
        old = previous[key]
        if not isinstance(old, (int, float)):
            continue
        delta = round(value - old, 4)
        if key in HIGHER_IS_BETTER:
            better = delta > 0
            worse = delta < 0
        elif key in LOWER_IS_BETTER:
            better = delta < 0
            worse = delta > 0
        else:
            better = worse = False
        metrics[key] = {
            "current": value,
            "baseline": old,
            "delta": delta,
            "better": better,
            "regression": worse,
        }
        if better:
            gains.append(key)
        if worse:
            regressions.append(key)
    return {
        "baseline_path": baseline.get("_path", ""),
        "metrics": metrics,
        "regressions": regressions,
        "gains": gains,
        "per_case": _compare_cases(
            current.get("_cases", []), baseline.get("cases", [])
        ),
    }


def _compare_cases(
    current: list[dict[str, Any]], previous: list[dict[str, Any]]
) -> dict[str, Any]:
    old = {item.get("id"): item for item in previous}
    regressions: list[dict[str, Any]] = []
    gains: list[dict[str, Any]] = []
    for item in current:
        prior = old.get(item.get("id"))
        if not prior:
            continue
        entry = {
            "id": item.get("id"),
            "category": item.get("category"),
            "solved_before": bool(prior.get("oracle_solved")),
            "solved_after": bool(item.get("oracle_solved")),
            "retrieval_rank_before": (prior.get("retrieval") or {}).get("rank"),
            "retrieval_rank_after": (item.get("retrieval") or {}).get("rank"),
            "time_before": prior.get("elapsed_seconds"),
            "time_after": item.get("elapsed_seconds"),
        }
        if entry["solved_before"] and not entry["solved_after"]:
            regressions.append(entry)
        elif not entry["solved_before"] and entry["solved_after"]:
            gains.append(entry)
        elif (
            entry["retrieval_rank_before"]
            and entry["retrieval_rank_after"]
            and entry["retrieval_rank_after"] > entry["retrieval_rank_before"]
        ):
            regressions.append({**entry, "reason": "retrieval rank worsened"})
        elif (
            entry["retrieval_rank_before"]
            and entry["retrieval_rank_after"]
            and entry["retrieval_rank_after"] < entry["retrieval_rank_before"]
        ):
            gains.append({**entry, "reason": "retrieval rank improved"})
    return {"regressions": regressions, "gains": gains}


def _phase1_retrieval(settings: Any) -> dict[str, Any]:
    try:
        import benchmark_retrieval as phase1
        from ctf_hunter_mcp.playbooks import PlaybookStore

        store = PlaybookStore(settings)
        current = {
            "baseline_exact_fts": phase1.measure(store, multi=False, repeat=1),
            "hybrid_single": phase1.measure(
                store, multi=False, repeat=1, hybrid=True
            ),
            "multi_query_rrf": phase1.measure(store, multi=True, repeat=1),
        }
        baseline = None
        if DEFAULT_PHASE1_BASELINE.is_file():
            baseline = json.loads(
                DEFAULT_PHASE1_BASELINE.read_text(encoding="utf-8")
            )
        comparison: dict[str, Any] = {}
        if baseline:
            for path_name in current:
                old = baseline.get(path_name) or {}
                comparison[path_name] = {}
                for metric in ("recall_at_5", "recall_at_10", "mrr"):
                    if metric in old and metric in current[path_name]:
                        comparison[path_name][metric] = {
                            "baseline": old[metric],
                            "current": current[path_name][metric],
                            "delta": round(
                                current[path_name][metric] - old[metric], 4
                            ),
                        }
        return {
            "current": current,
            "baseline": baseline,
            "comparison": comparison,
            "baseline_path": str(DEFAULT_PHASE1_BASELINE),
        }
    except Exception as exc:  # noqa: BLE001
        return {"error": f"{type(exc).__name__}: {exc}"}


# -------------------------------------------------------------------- report
def _environment() -> dict[str, Any]:
    commit = ""
    dirty = ""
    try:
        commit = subprocess.run(
            ["git", "-C", str(PROJECT), "rev-parse", "HEAD"],
            capture_output=True, text=True, check=False,
        ).stdout.strip()
        dirty = subprocess.run(
            ["git", "-C", str(PROJECT), "status", "--porcelain"],
            capture_output=True, text=True, check=False,
        ).stdout.strip()
    except Exception:
        pass
    return {
        "python": sys.version.split()[0],
        "platform": platform.platform(),
        "git_commit": commit,
        "git_dirty": bool(dirty),
        "git_dirty_files": len(dirty.splitlines()) if dirty else 0,
        "cwd": str(PROJECT),
    }


def _render_markdown(report: dict[str, Any]) -> str:
    metrics = report["metrics"]
    comparison = report.get("comparison") or {}
    lines = [
        "# ctf-hunter challenge benchmark\n\n",
        f"Run: {report['created_at']}  \n",
        f"Suite: `{report['suite']['path']}` ({report['suite']['cases']} cases, sha256 `{report['suite']['sha256'][:16]}…`)  \n",
        f"Knowledge DB: `{report['environment']['knowledge_db']}`  \n",
        f"Code: `{report['environment']['git_commit'][:12]}`"
        f"{' (dirty)' if report['environment']['git_dirty'] else ''}\n\n",
        "## Metrics\n\n",
        "| Metric | Current | Baseline | Delta | Direction |\n",
        "|---|---:|---:|---:|---|\n",
    ]
    for key in (
        "solve_rate",
        "system_verification_rate",
        "strong_candidate_rate",
        "retrieval_hit_at_5",
        "retrieval_mrr",
        "retrieval_strict_hit_at_5",
        "retrieval_strict_mrr",
        "planned_hit_rate",
        "executed_hit_rate",
        "mean_solve_time_s",
        "median_solve_time_s",
        "unnecessary_rate",
        "duplicate_rate",
        "repeated_dead_end_rate",
    ):
        value = metrics.get(key, 0)
        comp = (comparison.get("metrics") or {}).get(key) or {}
        if comp:
            delta = comp.get("delta", 0)
            direction = "better" if comp.get("better") else (
                "regression" if comp.get("regression") else "same"
            )
            lines.append(
                f"| {key} | {value} | {comp.get('baseline')} | {delta:+} | {direction} |\n"
            )
        else:
            lines.append(f"| {key} | {value} | — | — | — |\n")
    lines.append("\n## Per category\n\n")
    lines.append("| Category | Cases | Solved | Retrieval@5 | Planned hit | Mean time (s) |\n")
    lines.append("|---|---:|---:|---:|---:|---:|\n")
    for category, item in report["by_category"].items():
        lines.append(
            f"| {category} | {item['cases']} | {item['solved']}/{item['cases']} | "
            f"{item['retrieval_hit_at_5']} | {item['planned_hit_rate']} | "
            f"{item['mean_solve_time_s']} |\n"
        )
    lines.append("\n## Per case\n\n")
    lines.append(
        "| Case | Cat | Solved | Verified | Strong | Time (s) | Retrieval | Planned | Executed | Extra | Dead-end repeat |\n"
    )
    lines.append("|---|---|---|---|---|---:|---:|---|---|---:|---:|\n")
    for item in report["cases"]:
        dead = item.get("dead_end") or {}
        dead_text = (
            f"{dead.get('repeat_rate')}"
            if dead.get("measured")
            else "n/a"
        )
        retrieval = item.get("retrieval") or {}
        retrieval_rank = (
            "n/a"
            if not retrieval.get("scored")
            else ("miss" if retrieval.get("rank") is None else retrieval["rank"])
        )
        lines.append(
            f"| {item['id']} | {item['category']} | "
            f"{'yes' if item.get('oracle_solved') else 'no'} | "
            f"{'yes' if item.get('system_verified') else 'no'} | "
            f"{'yes' if item.get('strong_candidate') else 'no'} | "
            f"{item.get('elapsed_seconds', 0)} | "
            f"{retrieval_rank} | "
            f"{'yes' if (item.get('tools') or {}).get('planned_hit') else 'no'} | "
            f"{'yes' if (item.get('tools') or {}).get('executed_hit') else 'no'} | "
            f"{(item.get('tools') or {}).get('unnecessary_calls', 0)} | {dead_text} |\n"
        )
    lines.append("\n## Phase 1 retrieval comparison\n\n")
    phase1 = report.get("phase1_retrieval") or {}
    if phase1.get("comparison"):
        lines.append("| Path | Metric | Baseline | Current | Delta |\n")
        lines.append("|---|---|---:|---:|---:|\n")
        for path_name, values in phase1["comparison"].items():
            for metric, item in values.items():
                lines.append(
                    f"| {path_name} | {metric} | {item['baseline']} | "
                    f"{item['current']} | {item['delta']:+} |\n"
                )
    else:
        lines.append("Phase 1 baseline unavailable or comparison failed.\n")
    lines.append("\n## Regressions and gains\n\n")
    if comparison.get("regressions"):
        lines.append("**Regressions:** " + ", ".join(comparison["regressions"]) + "\n\n")
    else:
        lines.append("**Regressions:** none detected.\n\n")
    if comparison.get("gains"):
        lines.append("**Gains:** " + ", ".join(comparison["gains"]) + "\n\n")
    else:
        lines.append("**Gains:** none detected.\n\n")
    lines.append("## Limitations\n\n")
    for item in report.get("limitations", []):
        lines.append(f"- {item}\n")
    return "".join(lines)


# ---------------------------------------------------------------------- main
def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--suite", default=str(DEFAULT_SUITE))
    parser.add_argument("--workdir", default="")
    parser.add_argument("--knowledge-db", default=str(
        Path.home() / ".local" / "share" / "ctf-hunter-mcp" / "knowledge.db"
    ))
    parser.add_argument("--report", default="")
    parser.add_argument("--baseline", default="")
    parser.add_argument("--save-baseline", action="store_true")
    parser.add_argument("--tier", default="all", choices=["smoke", "full", "all"])
    parser.add_argument("--cases", default="")
    parser.add_argument("--repeat", type=int, default=1)
    parser.add_argument("--skip-phase1", action="store_true")
    parser.add_argument(
        "--allow-execution",
        action="store_true",
        help="Override the suite budget and allow executable techniques/skills.",
    )
    args = parser.parse_args()

    suite = _load_suite(Path(args.suite).expanduser().resolve())
    if args.allow_execution:
        for case in suite["cases"]:
            case["_allow_execution"] = True
    selected = suite["cases"]
    if args.tier != "all":
        selected = [
            case for case in selected if case.get("tier", "full") == args.tier
        ]
    if args.cases:
        wanted = {item.strip() for item in args.cases.split(",") if item.strip()}
        selected = [case for case in selected if case["id"] in wanted]
    if not selected:
        raise SystemExit("no cases selected")

    stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
    workdir = (
        Path(args.workdir).expanduser().resolve()
        if args.workdir
        else Path("/tmp/opencode/ctf-bench") / f"run-{stamp}"
    )
    workdir.mkdir(parents=True, exist_ok=True)
    knowledge_db = Path(args.knowledge_db).expanduser().resolve()
    _prepare_environment(workdir, knowledge_db)

    from ctf_hunter_mcp import tools
    from ctf_hunter_mcp.runtime import get_runtime
    from ctf_hunter_mcp.specialists import SpecialistManager

    runtime = get_runtime()
    try:
        from ctf_hunter_mcp.playbooks import PlaybookStore

        PlaybookStore(runtime.settings).search("warmup", limit=1)
    except Exception:
        pass
    specialist_counter: dict[str, Any] = {"calls": 0, "tools": [], "lock": threading.Lock()}
    original_call = SpecialistManager.call

    def counted_call(self: Any, *call_args: Any, **call_kwargs: Any) -> Any:
        tool = call_args[0] if call_args else call_kwargs.get("tool", "")
        with specialist_counter["lock"]:
            specialist_counter["calls"] += 1
            specialist_counter["tools"].append(str(tool))
        return original_call(self, *call_args, **call_kwargs)

    SpecialistManager.call = counted_call  # type: ignore[method-assign]
    results: list[dict[str, Any]] = []
    try:
        for case in selected:
            print(f"[bench] {case['id']} ...", flush=True)
            specialist_counter["calls"] = 0
            specialist_counter["tools"] = []
            row = _run_one(case, workdir, tools, runtime)
            row["specialist_calls"] = specialist_counter["calls"]
            row["specialist_tools"] = list(specialist_counter["tools"])
            row["unnecessary_specialist_calls"] = max(
                0,
                specialist_counter["calls"] - len(set(case["_expected"]) & set(specialist_counter["tools"])),
            )
            row["dead_end"] = _dead_end_rerun(case, workdir, tools, runtime, row)
            results.append(row)
            print(
                f"[bench] {case['id']}: solved={row.get('oracle_solved')} "
                f"time={row.get('elapsed_seconds')}s "
                f"retrieval={row.get('retrieval', {}).get('rank')}",
                flush=True,
            )
    finally:
        SpecialistManager.call = original_call  # type: ignore[method-assign]
        try:
            runtime.specialists.close()
        except Exception:
            pass

    metrics = _aggregate(results)
    metrics["_cases"] = results
    baseline: dict[str, Any] | None = None
    baseline_path = Path(args.baseline).expanduser().resolve() if args.baseline else None
    if baseline_path and baseline_path.is_file():
        baseline = json.loads(baseline_path.read_text(encoding="utf-8"))
        baseline["_path"] = str(baseline_path)
    comparison = _compare(metrics, baseline)
    phase1 = {} if args.skip_phase1 else _phase1_retrieval(runtime.settings)

    env = _environment()
    env["knowledge_db"] = str(knowledge_db)
    env["knowledge_db_sha256"] = (
        _sha256_file(knowledge_db) if knowledge_db.is_file() else ""
    )
    env["workspace"] = str(workdir)
    env["suite_sha256"] = suite["sha256"]
    report = {
        "benchmark": "ctf-hunter-challenge-suite",
        "version": 1,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "suite": {
            "path": str(suite["path"]),
            "sha256": suite["sha256"],
            "version": suite["version"],
            "cases": len(suite["cases"]),
            "selected": len(selected),
        },
        "environment": env,
        "metrics": metrics,
        "by_category": _by_category(results),
        "cases": results,
        "phase1_retrieval": phase1,
        "comparison": comparison,
        "limitations": [
            "Offline synthetic suite: system verification rate is 0 unless a CTFd/platform verifier is configured; the primary solve metric is the ground-truth oracle match.",
            "18 small deterministic challenges cover 8 categories but are not a representative sample of real CTF difficulty.",
            "Web cases use loopback HTTP servers; no external network target is contacted.",
            "Specialist call counts are instrumented but local techniques dominate, so specialist metrics are not a broad measure of external routing.",
            "The GraphQL case is now solved by the local web.graphql technique; it is retained as a regression check. The pwn case is a shallow ELF triage probe.",
            "No new MCP was added for GraphQL: installed Playwright and CTF-MCP covered the execution path; the benchmark records specialist calls as 0 because the local technique handled it.",
            "Phase 1 comparison applies to retrieval only. No Phase 1 challenge-solve baseline exists; the first full run establishes it.",
            "SQLite WAL bytes vary because SQLite randomizes the WAL salt; all other file builders are byte-deterministic.",
            "p95 solve time varies by roughly 0.3 s between runs; treat small p95 deltas as noise.",
        ],
    }
    # Keep the internal case list out of the metrics object in the JSON.
    metrics_for_report = dict(metrics)
    metrics_for_report.pop("_cases", None)
    report["metrics"] = metrics_for_report

    report_path = (
        Path(args.report).expanduser().resolve()
        if args.report
        else PROJECT / "reports" / f"benchmark-{stamp}.json"
    )
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(
        json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    markdown_path = report_path.with_suffix(".md")
    markdown_path.write_text(_render_markdown(report), encoding="utf-8")

    if args.save_baseline:
        baseline_out = Path(args.baseline).expanduser().resolve() if args.baseline else DEFAULT_BASELINE
        baseline_out.parent.mkdir(parents=True, exist_ok=True)
        baseline_out.write_text(
            json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8"
        )
        print(f"baseline: {baseline_out}")

    print(f"report: {report_path}")
    print(f"markdown: {markdown_path}")
    print(json.dumps(report["metrics"], indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
