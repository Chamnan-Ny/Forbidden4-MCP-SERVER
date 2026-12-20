from __future__ import annotations

import socket
import threading
import time
from pathlib import Path

import pytest


class MockService:
    def __init__(self, handler):
        self.handler = handler
        self.sock = socket.socket()
        self.sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.sock.bind(("127.0.0.1", 0))
        self.sock.listen(1)
        self.port = self.sock.getsockname()[1]
        self.error: Exception | None = None
        self.thread = threading.Thread(target=self._serve, daemon=True)

    def _serve(self):
        try:
            conn, _ = self.sock.accept()
            conn.settimeout(10)
            try:
                self.handler(conn)
            finally:
                conn.close()
        except Exception as exc:  # pragma: no cover - surfaced by the test
            self.error = exc
        finally:
            self.sock.close()

    def __enter__(self):
        self.thread.start()
        return self

    def __exit__(self, exc_type, exc, tb):
        self.thread.join(timeout=5)
        if self.error and exc_type is None:
            raise self.error


def _campaign_server(expected):
    got = []

    def handle(conn):
        conn.sendall(b"== box 1/2 ==\nWRAP aa\nTARGET bb\nAPPLE? ")
        got.append(conn.recv(100).decode().strip())
        conn.sendall(b"ok\n== box 2/2 ==\nWRAP cc\nTARGET dd\nAPPLE? ")
        got.append(conn.recv(100).decode().strip())
        conn.sendall(b"GOOD\nFLAG{TEST_FLAG}\n")
        time.sleep(0.05)

    return handle, got


SOLVER = """import json, sys
payload = json.load(sys.stdin)
print("0301" if payload["stage"] == 1 else "0502")
"""


def _submit(tools, target: str):
    return tools.submit_challenge(
        name="runtime service test",
        description="multi-stage service",
        category="misc",
        target=target,
        flag_regex=r"FLAG\{[^}]+\}",
    )


def test_service_session_read_send(tools):
    from ctf_hunter_mcp import tools_runtime

    got = []

    def handle(conn):
        conn.sendall(b"hello\nworld\n")
        got.append(conn.recv(100).decode().strip())

    with MockService(handle) as server:
        opened = tools_runtime.service_session_start(
            host="127.0.0.1", port=server.port, tls=False, timeout=3
        )
        assert opened["ok"], opened
        session_id = opened["session"]["session_id"]
        first = tools_runtime.service_session_read(session_id, until="hello", timeout=3)
        assert first["ok"] and first["matched"] and "hello" in first["text"]
        second = tools_runtime.service_session_read(session_id, until="world", timeout=3)
        assert second["ok"] and second["matched"] and "world" in second["text"]
        sent = tools_runtime.service_session_send(session_id, "ping", newline=True)
        assert sent["ok"]
        assert tools_runtime.service_session_close(session_id)["ok"]
    assert got == ["ping"]


def test_campaign_solve_multi_stage(tools):
    from ctf_hunter_mcp import tools_runtime
    from ctf_hunter_mcp.runtime import get_runtime

    got = []

    def handle(conn):
        conn.sendall(b"== box 1/2 ==\nWRAP aa\nTARGET bb\nAPPLE? ")
        got.append(conn.recv(100).decode().strip())
        conn.sendall(b"ok\n== box 2/2 ==\nWRAP cc\nTARGET dd\nAPPLE? ")
        got.append(conn.recv(100).decode().strip())
        conn.sendall(b"GOOD\nFLAG{TEST_FLAG}\n")
        time.sleep(0.05)

    with MockService(handle) as server:
        submitted = _submit(tools, f"127.0.0.1:{server.port}")
        assert submitted["ok"], submitted
        challenge_id = submitted["challenge_id"]
        result = tools_runtime.campaign_solve(
            challenge_id=challenge_id,
            host="127.0.0.1",
            port=server.port,
            tls=False,
            solver_code=SOLVER,
            max_stages=2,
            per_stage_timeout=3,
            overall_timeout=20,
            allow_execution=True,
            background=False,
        )
        assert result["ok"], result
        assert result["campaign"]["status"] == "done"
        assert result["campaign"]["flag"] == "FLAG{TEST_FLAG}"
        stages = get_runtime().db.list_stages(challenge_id)
        assert [stage["stage_index"] for stage in stages] == [1, 2]
        assert stages[0]["fields_json"] == {"WRAP": "aa", "TARGET": "bb"}
        assert stages[1]["fields_json"] == {"WRAP": "cc", "TARGET": "dd"}
    assert got == ["0301", "0502"]


@pytest.mark.skipif(not hasattr(socket, "AF_INET"), reason="sockets unavailable")
def test_campaign_uses_existing_pwn_session(tools):
    from ctf_hunter_mcp import tools_pwn, tools_runtime

    got = []

    def handle(conn):
        conn.sendall(b"== box 1/2 ==\nWRAP aa\nTARGET bb\nAPPLE? ")
        got.append(conn.recv(100).decode().strip())
        conn.sendall(b"ok\n== box 2/2 ==\nWRAP cc\nTARGET dd\nAPPLE? ")
        got.append(conn.recv(100).decode().strip())
        conn.sendall(b"GOOD\nFLAG{TEST_FLAG}\n")
        time.sleep(0.05)

    with MockService(handle) as server:
        submitted = _submit(tools, f"127.0.0.1:{server.port}")
        challenge_id = submitted["challenge_id"]
        opened = tools_pwn.pwn_open(target=f"127.0.0.1:{server.port}", challenge_id=challenge_id)
        assert opened["ok"], opened
        session_id = opened["session"].get("session_id") or opened["session"].get("id")
        result = tools_runtime.campaign_solve(
            challenge_id=challenge_id,
            session_id=session_id,
            solver_code=SOLVER,
            max_stages=2,
            per_stage_timeout=3,
            overall_timeout=20,
            allow_execution=True,
            background=False,
        )
        assert result["ok"], result
        assert result["campaign"]["flag"] == "FLAG{TEST_FLAG}"
        tools_pwn.pwn_close(session_id, save_evidence=False)
    assert got == ["0301", "0502"]


def test_challenge_fingerprint_features(tools):
    from ctf_hunter_mcp import tools_runtime

    submitted = tools.submit_challenge(
        name="VM fingerprint",
        description="custom VM dispatch loop bytecode handler register machine",
        category="reverse",
        flag_regex=r"FLAG\{[^}]+\}",
    )
    assert submitted["ok"], submitted
    result = tools_runtime.challenge_fingerprint(
        challenge_id=submitted["challenge_id"], limit=3
    )
    assert result["ok"], result
    assert result["query"]
    assert any(term in result["query"] for term in ("custom", "vm", "bytecode", "dispatch"))
    assert isinstance(result["results"], list)

