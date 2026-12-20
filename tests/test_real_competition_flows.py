"""End-to-end real-competition style network flow using a local HTTP server."""

from __future__ import annotations

import shutil
import ssl
import subprocess
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import urlparse

import pytest


class _ChallengeHandler(BaseHTTPRequestHandler):
    flag = "FLAG{network_crawl_header_ok}"

    def _send(self, status: int, body: bytes, headers: dict[str, str] | None = None) -> None:
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        for key, value in (headers or {}).items():
            self.send_header(key, value)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):  # noqa: N802
        path = urlparse(self.path).path
        if path == "/":
            self._send(302, b"", {"Location": "/landing"})
        elif path == "/landing":
            self._send(200, b'<html><body><a href="/vault">Vault</a></body></html>')
        elif path == "/vault":
            self._send(200, b'<html><script src="/static/app.js"></script></html>')
        elif path == "/static/app.js":
            self._send(200, b'fetch("/api/secret").then(r => r.text());')
        elif path == "/api/secret":
            self._send(200, b'{"status":"sealed"}', {"X-Challenge-Flag": self.flag})
        else:
            self._send(404, b"not found")

    def log_message(self, *args):
        return


def test_autonomous_network_web_crawl_and_header_flag(tools):
    server = HTTPServer(("127.0.0.1", 0), _ChallengeHandler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        port = server.server_address[1]
        submitted = tools.submit_challenge(
            name="Local network vault",
            description="Authorized local web challenge; inspect the linked vault page and API.",
            category="web",
            target=f"http://127.0.0.1:{port}/",
            flag_regex=r"FLAG\{[^}]+\}",
        )
        assert submitted["ok"], submitted
        challenge_id = submitted["challenge_id"]
        solve = tools.start_autonomous_solve(
            challenge_id,
            max_techniques=18,
            time_budget_seconds=30,
            background=False,
            allow_network=True,
            allow_execution=False,
            stop_on_strong_candidate=True,
        )
        assert solve["ok"], solve
        candidates = tools.get_challenge(challenge_id)["candidates"]
        match = [item for item in candidates if item["value"] == _ChallengeHandler.flag]
        assert match, candidates
        assert match[0]["status"] == "strong_candidate"
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=3)


def test_self_signed_https_target_is_solvable(tools, tmp_path):
    if not shutil.which("openssl"):
        pytest.skip("openssl is not installed")
    cert = tmp_path / "cert.pem"
    key = tmp_path / "key.pem"
    subprocess.run(
        [
            "openssl", "req", "-x509", "-newkey", "rsa:2048", "-nodes",
            "-keyout", str(key), "-out", str(cert), "-days", "1",
            "-subj", "/CN=127.0.0.1",
        ],
        capture_output=True,
        check=True,
    )
    server = HTTPServer(("127.0.0.1", 0), _ChallengeHandler)
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain(str(cert), str(key))
    server.socket = context.wrap_socket(server.socket, server_side=True)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        port = server.server_address[1]
        submitted = tools.submit_challenge(
            name="Self-signed HTTPS vault",
            description="Authorized HTTPS lab with a self-signed certificate.",
            category="web",
            target=f"https://127.0.0.1:{port}/",
            flag_regex=r"FLAG\{[^}]+\}",
        )
        assert submitted["ok"], submitted
        challenge_id = submitted["challenge_id"]
        solve = tools.start_autonomous_solve(
            challenge_id,
            max_techniques=18,
            time_budget_seconds=30,
            background=False,
            allow_network=True,
            allow_execution=False,
            stop_on_strong_candidate=True,
        )
        assert solve["ok"], solve
        candidates = tools.get_challenge(challenge_id)["candidates"]
        match = [
            item for item in candidates
            if item["value"] == _ChallengeHandler.flag
        ]
        assert match and match[0]["status"] == "strong_candidate"
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=3)
