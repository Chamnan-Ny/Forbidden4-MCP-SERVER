"""End-to-end tests for the live ECDH confirmation-oracle toolkit."""

from __future__ import annotations

import hashlib
import json
import socketserver
import threading
from pathlib import Path

import pytest

from ctf_hunter_mcp.ecb_oracle import probe_endpoint
from ctf_hunter_mcp.ecdh_oracle import (
    _mul,
    run_attack,
    run_tag_search,
)
from ctf_hunter_mcp.target_health import check_target

P = 1009
A = 37
FIELD_BYTES = 2
ROUND_PRIMES = [3, 5, 7, 11, 13]
Q = 1
for _prime in ROUND_PRIMES:
    Q *= _prime
SECRET = 9973  # odd, coprime to Q, < Q
TAG = b"desk-tag"
FLAG = "TEST{invalid_curve_desk}"


def _find_point(r: int) -> dict:
    squares = {pow(y, 2, P): y for y in range(P)}
    for b in range(1, 400):
        for x in range(1, 260):
            rhs = (pow(x, 3, P) + A * x + b) % P
            y = squares.get(rhs)
            if y is None:
                continue
            point = (x, y)
            if _mul(r, point, A, P) is not None:
                continue
            if any(_mul(k, point, A, P) is None for k in range(1, r)):
                continue
            return {"r": r, "b": b, "x": x, "y": y}
    raise AssertionError(f"no point of order {r} found")


def _toy_points() -> list[dict]:
    return [_find_point(r) for r in ROUND_PRIMES]


def _shared(point: tuple[int, int], secret: int = SECRET) -> tuple[int, int] | None:
    return _mul(secret, point, A, P)


def _confirm(point: tuple[int, int], secret: int = SECRET) -> str | None:
    shared = _shared(point, secret)
    if shared is None:
        return None
    x, y = shared
    payload = (
        TAG
        + x.to_bytes(FIELD_BYTES, "big")
        + y.to_bytes(FIELD_BYTES, "big")
    )
    return hashlib.sha256(payload).hexdigest()


class _DeskHandler(socketserver.StreamRequestHandler):
    def handle(self) -> None:
        server = self.server
        if server.banner:
            self.wfile.write((json.dumps(server.help) + "\n").encode())
        nonce = "00"
        while True:
            line = self.rfile.readline()
            if not line:
                return
            try:
                request = json.loads(line)
            except ValueError:
                return
            command = request.get("cmd")
            if command == "help":
                self.wfile.write((json.dumps(server.help) + "\n").encode())
                continue
            if command == "settle":
                try:
                    value = int(str(request.get("d", "")), 16)
                except ValueError:
                    value = -1
                if value == server.secret:
                    self.wfile.write(
                        (json.dumps({"settled": True, "flag": FLAG}) + "\n").encode()
                    )
                else:
                    self.wfile.write(
                        (json.dumps({"settled": False, "error": "wrong key"}) + "\n").encode()
                    )
                continue
            if command != "order":
                self.wfile.write((json.dumps({"ok": False, "error": "bad cmd"}) + "\n").encode())
                continue
            try:
                point_x = int(str(request.get("x", "")), 16)
                point_y = int(str(request.get("y", "")), 16)
            except ValueError:
                self.wfile.write((json.dumps({"ok": False, "error": "bad point"}) + "\n").encode())
                continue
            confirm = _confirm((point_x, point_y), server.secret)
            self.wfile.write(
                (
                    json.dumps(
                        {
                            "ok": True,
                            "confirm": confirm,
                            "next_nonce": nonce,
                        }
                    )
                    + "\n"
                ).encode()
            )


class _DeskServer(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True

    def __init__(self, *, banner: bool = False, secret: int = SECRET):
        self.banner = banner
        self.secret = secret
        self.help = {
            "desk": "test clearing desk",
            "p": format(P, "x"),
            "a": format(A, "x"),
            "b": "1",
            "g": ["2", "3"],
            "q": format(Q, "x"),
            "n": format(Q, "x"),
            "h": 1,
            "first_nonce": "00",
            "commands": ["help", "order", "settle"],
        }
        super().__init__(("127.0.0.1", 0), _DeskHandler)

    @property
    def endpoint(self) -> str:
        host, port = self.server_address
        return f"tcp://{host}:{port}"


@pytest.fixture
def desk():
    server = _DeskServer(banner=False)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield server
    finally:
        server.shutdown()
        server.server_close()


class _HttpHandler(socketserver.StreamRequestHandler):
    def handle(self) -> None:
        self.wfile.write(b"HTTP/1.1 404 Not Found\r\nContent-Length: 0\r\n\r\n")


class _HttpServer(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True


@pytest.fixture
def http_fallback():
    server = _HttpServer(("127.0.0.1", 0), _HttpHandler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield server
    finally:
        server.shutdown()
        server.server_close()


def test_run_attack_recovers_static_key_and_settles(desk, tmp_path: Path):
    points_path = tmp_path / "points.json"
    points_path.write_text(json.dumps(_toy_points()), encoding="utf-8")
    result = run_attack(
        desk.endpoint,
        points_path=points_path,
        tag_candidates=[TAG],
        max_queries=40,
        timeout=30,
        tag_search_seconds=10,
    )
    assert result.ok, result.as_dict()
    assert result.flag == FLAG
    assert result.d == SECRET
    assert result.tag_hex == TAG.hex()
    assert result.queries_used <= 40
    assert result.settle_response.get("settled") is True
    assert any(item["r"] == 3 for item in result.residues)


def test_run_attack_recovers_even_static_key(tmp_path: Path):
    even_secret = 10006
    server = _DeskServer(secret=even_secret)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        points_path = tmp_path / "points.json"
        points_path.write_text(json.dumps(_toy_points()), encoding="utf-8")
        result = run_attack(
            server.endpoint,
            points_path=points_path,
            tag_candidates=[TAG],
            max_queries=40,
            timeout=30,
            tag_search_seconds=10,
        )
        assert result.ok, result.as_dict()
        assert result.d == even_secret
        assert result.flag == FLAG
        assert result.queries_used <= 40
    finally:
        server.shutdown()
        server.server_close()


def test_tag_search_recovers_fixed_tag(desk, tmp_path: Path):
    points_path = tmp_path / "points.json"
    points_path.write_text(json.dumps(_toy_points()), encoding="utf-8")
    result = run_tag_search(
        desk.endpoint,
        words=["desk-tag"],
        points_path=points_path,
        sample_count=2,
        max_seconds=10,
    )
    assert result["ok"] is True
    assert result["tag_hex"] == TAG.hex()
    assert result["queries_used"] >= 1


def test_probe_endpoint_supports_request_driven_desk(desk):
    probe = probe_endpoint(
        "127.0.0.1",
        desk.server_address[1],
        timeout=5,
        send_first=['{"cmd":"help"}'],
        commands=["status"],
    )
    assert probe["protocol"] == "ecdh_confirmation_oracle"
    assert probe["send_first"] is True
    assert probe["responses"]["send_first_1"]["p"] == format(P, "x")


def test_probe_endpoint_survives_silent_banner(desk):
    probe = probe_endpoint(
        "127.0.0.1",
        desk.server_address[1],
        timeout=3,
        banner_timeout=0.4,
        commands=["help"],
    )
    assert probe["banner_absent"] is True
    assert probe["protocol"] == "ecdh_confirmation_oracle"


def test_target_health_detects_http_fallback(http_fallback):
    health = check_target(
        f"tcp://127.0.0.1:{http_fallback.server_address[1]}",
        timeout=3,
        attempts=1,
        send_first="",
    )
    assert health.status == "fallback_http"
    assert health.healthy is False
    assert health.recommended_backoff_seconds > 0


def test_mcp_service_classify_and_probe_send_first(tools, desk):
    submitted = tools.submit_challenge(
        name="Mock ECDH desk",
        description="ECDH confirmation desk over a short Weierstrass curve",
        category="crypto",
        flag_regex=r"TEST\{[^}]+\}",
        target=desk.endpoint,
    )
    classified = tools.service_classify(
        submitted["challenge_id"], send_first=True, timeout_seconds=5
    )
    assert classified["ok"] is True, classified
    assert classified["protocol"] == "ecdh_confirmation_oracle"
    probed = tools.probe_target(
        submitted["challenge_id"],
        send_first=True,
        banner_timeout_seconds=0.5,
        timeout_seconds=5,
    )
    assert probed["ok"] is True, probed
    assert probed["protocol"] == "ecdh_confirmation_oracle"


def test_mcp_ecdh_tool_verifies_service_acceptance(tools, desk, tmp_path: Path):
    points_path = tmp_path / "points.json"
    points_path.write_text(json.dumps(_toy_points()), encoding="utf-8")
    submitted = tools.submit_challenge(
        name="Mock ECDH desk",
        description="ECDH confirmation desk over a short Weierstrass curve",
        category="crypto",
        flag_regex=r"TEST\{[^}]+\}",
        target=desk.endpoint,
    )
    result = tools.ecdh_oracle_attack(
        submitted["challenge_id"],
        points_path=str(points_path),
        tag_hex=TAG.hex(),
        allow_network=True,
        max_queries=40,
        timeout_seconds=30,
    )
    assert result["ok"] is True, result
    assert result["flag"] == FLAG
    assert result["d"] == format(SECRET, "x")
    assert result["verification"]["status"] == "verified"
    assert result["verification"]["service_response_sha256"]


def test_mcp_tag_search_tool(tools, desk, tmp_path: Path):
    points_path = tmp_path / "points.json"
    points_path.write_text(json.dumps(_toy_points()), encoding="utf-8")
    submitted = tools.submit_challenge(
        name="Mock ECDH desk",
        description="ECDH confirmation desk over a short Weierstrass curve",
        category="crypto",
        flag_regex=r"TEST\{[^}]+\}",
        target=desk.endpoint,
    )
    result = tools.tag_search(
        submitted["challenge_id"],
        words="desk-tag",
        points_path=str(points_path),
        allow_network=True,
        max_seconds=10,
    )
    assert result["ok"] is True, result
    assert result["tag_hex"] == TAG.hex()


def test_live_ecdh_skill_runs_and_verifies(tools, desk, tmp_path, monkeypatch):
    source = (
        Path(__file__).resolve().parents[1]
        / "skills"
        / "crypto"
        / "ecdh-confirmation-oracle.md"
    )
    target_dir = tmp_path / "skills" / "crypto"
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "ecdh-confirmation-oracle.md").write_text(
        source.read_text(encoding="utf-8"), encoding="utf-8"
    )
    monkeypatch.setenv("CTF_HUNTER_ECDH_WORDS", "desk-tag")
    submitted = tools.submit_challenge(
        name="Mock ECDH desk",
        description="ECDH confirmation desk over a short Weierstrass curve",
        category="crypto",
        flag_regex=r"TEST\{[^}]+\}",
        target=desk.endpoint,
    )
    workspace = Path(submitted["challenge"]["workspace"])
    workspace.mkdir(parents=True, exist_ok=True)
    (workspace / "ecdh_points.json").write_text(
        json.dumps(_toy_points()), encoding="utf-8"
    )
    result = tools.run_skill(
        "crypto-ecdh-confirmation-oracle",
        submitted["challenge_id"],
        allow_network=True,
        timeout_seconds=60,
    )
    assert result["ok"] is True, result
    assert result["service_acceptance"]["status"] == "verified"
    assert FLAG in result["output"]


def test_extract_nested_service_acceptance():
    from ctf_hunter_mcp.verification import extract_service_acceptance

    transcript = (
        '{"stage": "attack", "ok": true, "settle_response": '
        '{"settled": true, "flag": "TEST{nested_acceptance}"}}'
    )
    found = extract_service_acceptance(transcript)
    assert found is not None
    assert found["candidate"] == "TEST{nested_acceptance}"
    assert '"settled": true' in found["response"]


def test_live_ecdh_skill_requires_target(tmp_path: Path):
    from ctf_hunter_mcp.skills import _missing_requirement, parse_skill

    skill_path = (
        Path(__file__).resolve().parents[1]
        / "skills"
        / "crypto"
        / "ecdh-confirmation-oracle.md"
    )
    skill = parse_skill(skill_path)
    assert skill is not None
    assert skill.network is True
    assert skill.sandbox is False
    assert "target" in skill.requires
    assert _missing_requirement(skill, {"target": ""}, []) == "no target"
    assert _missing_requirement(skill, {"target": "tcp://127.0.0.1:1"}, []) == ""
