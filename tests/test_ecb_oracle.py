"""Tests for the reusable ECB oracle toolkit, technique, probe, and skill."""

from __future__ import annotations

import hashlib
import json
import shutil
import socketserver
import threading
from pathlib import Path

import pytest

from ctf_hunter_mcp.ecb_oracle import (
    CostModel,
    JsonLineOracle,
    OracleError,
    detect_block_size,
    estimate_secret_length,
    parse_banner,
    parse_target,
    recover_parallel,
    strip_pkcs7,
)
from ctf_hunter_mcp.techniques.base import REGISTRY, TechniqueContext


# --------------------------------------------------------------------------- #
# fake AES-ECB oracle (hash-based block function; equality is all we need)
# --------------------------------------------------------------------------- #

KEY = b"K" * 16


def _encrypt_block(block: bytes) -> bytes:
    return hashlib.sha256(KEY + block).digest()[:16]


def encrypt_ecb(plaintext: bytes) -> bytes:
    pad = 16 - (len(plaintext) % 16)
    plaintext = plaintext + bytes([pad]) * pad
    return b"".join(
        _encrypt_block(plaintext[i: i + 16])
        for i in range(0, len(plaintext), 16)
    )


class MockOracle:
    """In-process oracle that only implements the two methods the attack uses."""

    def __init__(self, secret: bytes):
        self.secret = secret
        self.calls = 0
        self.tokens = 0

    def file(self, note: bytes) -> bytes:
        self.calls += 1
        self.tokens += max(1, (len(note) + 15) // 16)
        return encrypt_ecb(note + self.secret)


def _banner(secret: bytes, max_note: int = 512) -> dict:
    return {
        "cipher": "AES-128-ECB",
        "filed_as": "ECB(your note || the standing order)",
        "budget": 28672,
        "max_note": max_note,
        "first_nonce": "aabbccdd",
        "rate_limit": {
            "charged": "per 16-byte block of your note",
            "burst": 512,
            "refill_per_second": 20.0,
        },
        "counter_note": {
            "request": json.dumps({"cmd": "file", "note": "<hex>", "nonce": "<hex>"}),
            "budget_counts": "NOTES",
            "free": ["status", "help", "submit"],
        },
        "commands": ["file", "submit", "status", "help"],
    }


class _Handler(socketserver.StreamRequestHandler):
    def handle(self) -> None:  # noqa: C901 - small protocol
        server = self.server
        self.wfile.write((json.dumps(server.banner) + "\n").encode())
        nonce = server.banner["first_nonce"]
        while True:
            line = self.rfile.readline()
            if not line:
                return
            try:
                request = json.loads(line)
            except ValueError:
                return
            cmd = request.get("cmd")
            if cmd in ("help", "status"):
                self.wfile.write((json.dumps({"ok": True, "cmd": cmd}) + "\n").encode())
                continue
            if cmd != "file":
                self.wfile.write((json.dumps({"ok": False, "error": "bad cmd"}) + "\n").encode())
                continue
            if request.get("nonce") != nonce:
                self.wfile.write((json.dumps({"ok": False, "error": "stale nonce"}) + "\n").encode())
                continue
            try:
                note = bytes.fromhex(request.get("note", ""))
            except ValueError:
                self.wfile.write((json.dumps({"ok": False, "error": "bad hex"}) + "\n").encode())
                continue
            nonce = hashlib.sha256(nonce.encode()).hexdigest()[:16]
            self.wfile.write(
                (
                    json.dumps(
                        {
                            "ok": True,
                            "ct": encrypt_ecb(note + server.secret).hex(),
                            "next_nonce": nonce,
                        }
                    )
                    + "\n"
                ).encode()
            )


class MockServer(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True

    def __init__(self, secret: bytes, max_note: int = 512):
        self.secret = secret
        self.banner = _banner(secret, max_note=max_note)
        super().__init__(("127.0.0.1", 0), _Handler)

    @property
    def address_pair(self) -> tuple[str, int]:
        return self.server_address[0], int(self.server_address[1])


@pytest.fixture
def mock_server():
    secret = b"AICA{m0ck_0r4cl3_0k}"
    server = MockServer(secret)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield server
    finally:
        server.shutdown()
        server.server_close()


# --------------------------------------------------------------------------- #
# unit tests
# --------------------------------------------------------------------------- #


def test_parse_banner_cost_model_and_adapter():
    parsed = parse_banner(_banner(b"x"))
    assert parsed["oracle_like"] is True
    assert parsed["cipher"] == "AES-128-ECB"
    assert parsed["max_note"] == 512
    assert parsed["budget"] == 28672
    assert parsed["budget_unit"] == "notes"
    assert parsed["cost"].charge == "block"
    adapter = parsed["adapter"]
    assert adapter is not None
    assert (adapter.cmd_field, adapter.note_field, adapter.nonce_field) == ("cmd", "note", "nonce")
    estimate = parsed["cost"].estimate(96, sessions=16, slots=16)
    assert estimate["slots_per_note"] == 16
    assert estimate["fits_budget"] is True
    # 96 bytes * (1 target + 16 candidates) per session; burst 512 => ~56s
    assert 50 <= estimate["wall_seconds"] <= 70


def test_parse_target_forms():
    parsed = parse_target("ncat --ssl example.test 1337")
    assert parsed and parsed.host == "example.test" and parsed.tls and parsed.port == 1337
    assert parse_target("tcp://h:1").tls is False  # type: ignore[union-attr]
    assert parse_target("ssl://h:2").tls is True  # type: ignore[union-attr]
    assert parse_target("h:3").port == 3  # type: ignore[union-attr]
    assert parse_target("https://h/path").port == 443  # type: ignore[union-attr]
    assert parse_target("not a target") is None


def test_packed_recovery_uses_slots():
    secret = b"AICA{p4ck3d_byt3_4t_4_t1m3}"
    result = recover_parallel(
        [MockOracle(secret), MockOracle(secret)],
        len(secret),
        block_size=16,
        max_note=64,
        slots=4,
        order=list(range(256)),
    )
    assert result.secret == secret
    assert result.recovered == len(secret)
    assert result.calls > 0


def test_strip_pkcs7():
    assert strip_pkcs7(b"abc" + b"\x0d" * 13) == b"abc"
    assert strip_pkcs7(b"abc") == b"abc"


def test_technique_recovers_from_mock(mock_server):
    from ctf_hunter_mcp import tools
    from ctf_hunter_mcp.runtime import get_runtime

    host, port = mock_server.address_pair
    submitted = tools.submit_challenge(
        name="Mock ECB",
        description="AES-ECB encryption oracle seals note || standing order",
        category="crypto",
        flag_regex=r"AICA\{[^}]+\}",
        target=f"tcp://{host}:{port}",
    )
    challenge_id = submitted["challenge_id"]
    runtime = get_runtime()
    challenge = runtime.db.get_challenge(challenge_id)
    context = TechniqueContext(
        settings=runtime.settings,
        db=runtime.db,
        challenge=challenge,
        attachments=[],
        classification={"primary": "crypto", "secondary": [], "signals": ["ecb"]},
        run_id="test-ecb",
        budget={"allow_network": True},
    )
    result = REGISTRY["crypto.ecb_oracle"].runner(context)
    assert result.status == "ok", result.error
    values = {item["value"] for item in result.candidates}
    assert "AICA{m0ck_0r4cl3_0k}" in values


def test_probe_target_reports_cost_model(mock_server):
    from ctf_hunter_mcp import tools

    host, port = mock_server.address_pair
    submitted = tools.submit_challenge(
        name="Mock probe",
        description="AES-ECB encryption oracle",
        category="crypto",
        target=f"tcp://{host}:{port}",
    )
    result = tools.probe_target(submitted["challenge_id"], timeout_seconds=3)
    assert result["ok"] is True
    assert result["banner"]["oracle_like"] is True
    assert result["cost_model"]["charge"] == "block"
    assert "help" in result["responses"] and "status" in result["responses"]


def test_skill_runs_and_finds_flag(tmp_path, mock_server):
    from ctf_hunter_mcp import tools
    from ctf_hunter_mcp.config import get_settings

    skills_dir = Path(get_settings().skills_dir)
    (skills_dir / "crypto").mkdir(parents=True, exist_ok=True)
    shutil.copy(
        Path(__file__).resolve().parents[1] / "skills/crypto/ecb-byte-at-a-time.md",
        skills_dir / "crypto/ecb-byte-at-a-time.md",
    )
    host, port = mock_server.address_pair
    submitted = tools.submit_challenge(
        name="Mock skill",
        description="ECB encryption oracle with a metered token bucket",
        category="crypto",
        flag_regex=r"AICA\{[^}]+\}",
        target=f"tcp://{host}:{port}",
    )
    result = tools.run_skill(
        "ecb-byte-at-a-time",
        submitted["challenge_id"],
        allow_network=True,
        timeout_seconds=120,
    )
    assert result["ok"] is True, result
    values = {item["value"] for item in result["candidates"]}
    assert "AICA{m0ck_0r4cl3_0k}" in values
    listed = tools.list_skills(include_inactive=False)
    assert any(item["id"] == "ecb-byte-at-a-time" for item in listed["skills"])
    detail = tools.get_skill("ecb-byte-at-a-time")
    assert detail["ok"] is True and detail["steps"]
