from __future__ import annotations

import base64
import json
import http.server
import socketserver
import struct
import threading
import time
import zipfile
from pathlib import Path

import pytest
from PIL import Image


def _submit(tools, tmp_path: Path, name: str, description: str, files=None, **kwargs):
    result = tools.submit_challenge(
        name=name,
        description=description,
        files=[str(item) for item in (files or [])],
        **kwargs,
    )
    assert result["ok"], result
    return result["challenge_id"]


def _solve(tools, challenge_id: str, max_techniques: int = 18, stop_on_strong: bool = True):
    return tools.start_autonomous_solve(
        challenge_id,
        max_techniques=max_techniques,
        time_budget_seconds=120,
        stop_on_strong_candidate=stop_on_strong,
        background=False,
    )


def test_crypto_base64(tmp_path, tools):
    source = tmp_path / "input" / "cipher.txt"
    source.write_text("prefix " + base64.b64encode(b"flag{base64_demo}").decode() + " suffix")
    challenge_id = _submit(tools, tmp_path, "Base64 demo", "Decode the attached text.", [source])
    result = _solve(tools, challenge_id)
    assert result["ok"], result
    candidates = tools.list_flag_candidates(challenge_id)["candidates"]
    assert any(item["value"] == "flag{base64_demo}" and item["status"] == "strong_candidate" for item in candidates)


def test_crypto_xor(tmp_path, tools):
    plaintext = b"The secret is flag{xor_key_42} and it is hidden." * 3
    source = tmp_path / "input" / "secret.bin"
    source.write_bytes(bytes(byte ^ 0x42 for byte in plaintext))
    challenge_id = _submit(tools, tmp_path, "XOR demo", "The file is XOR encrypted with a single-byte key.", [source])
    result = _solve(tools, challenge_id)
    assert result["ok"], result
    values = [item["value"] for item in tools.list_flag_candidates(challenge_id)["candidates"]]
    assert "flag{xor_key_42}" in values


def test_stego_png_lsb(tmp_path, tools):
    flag = b"flag{lsb_pixels_are_fun}"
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
    source = tmp_path / "input" / "hidden.png"
    image.save(source)
    challenge_id = _submit(tools, tmp_path, "LSB demo", "There is something hidden in the pixels.", [source])
    result = _solve(tools, challenge_id)
    assert result["ok"], result
    values = [item["value"] for item in tools.list_flag_candidates(challenge_id)["candidates"]]
    assert "flag{lsb_pixels_are_fun}" in values


def _make_pcap(path: Path, flag: str) -> None:
    payload = f"GET /{flag} HTTP/1.1\r\nHost: ctf.local\r\nUser-Agent: test\r\n\r\n".encode()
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


def test_forensics_pcap(tmp_path, tools):
    source = tmp_path / "input" / "traffic.pcap"
    _make_pcap(source, "flag{pcap_http_path}")
    challenge_id = _submit(tools, tmp_path, "PCAP demo", "Find the flag in this network capture.", [source])
    result = _solve(tools, challenge_id, max_techniques=14, stop_on_strong=False)
    assert result["ok"], result
    values = [item["value"] for item in tools.list_flag_candidates(challenge_id)["candidates"]]
    assert "flag{pcap_http_path}" in values


def test_misc_brainfuck(tmp_path, tools):
    flag = "flag{brainfuck_executed}"
    program = ""
    current = 0
    for char in flag:
        target = ord(char)
        delta = target - current
        program += ("+" * delta) if delta >= 0 else ("-" * (-delta))
        program += "."
        current = target
    source = tmp_path / "input" / "program.txt"
    source.write_text(program)
    challenge_id = _submit(tools, tmp_path, "Brainfuck demo", "The attached program prints the answer.", [source], category="misc")
    result = _solve(tools, challenge_id)
    assert result["ok"], result
    values = [item["value"] for item in tools.list_flag_candidates(challenge_id)["candidates"]]
    assert flag in values


def test_crypto_rsa_small(tmp_path, tools):
    p, q, e = 1000000007, 1000000009, 65537
    n = p * q
    message = b"flag{x}"
    m = int.from_bytes(message, "big")
    c = pow(m, e, n)
    description = f"RSA challenge: n = {n}\ne = {e}\nc = {c}"
    challenge_id = _submit(tools, tmp_path, "RSA demo", description, category="crypto", flag_regex=r"flag\{[^}]+\}")
    result = _solve(tools, challenge_id)
    assert result["ok"], result
    values = [item["value"] for item in tools.list_flag_candidates(challenge_id)["candidates"]]
    assert "flag{x}" in values


def test_web_scoped_recon(tmp_path, tools):
    flag = "flag{web_robots_secret}"

    class Handler(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            if self.path == "/robots.txt":
                body = f"User-agent: *\nDisallow: /{flag}\n".encode()
            elif self.path == "/":
                body = b"<html><!-- " + flag.encode() + b" --><a href='/app.js'>app</a></html>"
            elif self.path == "/app.js":
                body = f"const flag = '{flag}';".encode()
            else:
                body = b"not found"
            self.send_response(200 if self.path in ("/", "/robots.txt", "/app.js") else 404)
            self.send_header("Content-Type", "text/plain")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *args):
            pass

    server = socketserver.TCPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        target = f"http://127.0.0.1:{server.server_address[1]}"
        challenge_id = _submit(tools, tmp_path, "Web demo", "Find the flag on the authorized target.", target=target, category="web")
        result = tools.start_autonomous_solve(
            challenge_id, max_techniques=16, time_budget_seconds=120,
            allow_network=True, background=False,
        )
        assert result["ok"], result
        values = [item["value"] for item in tools.list_flag_candidates(challenge_id)["candidates"]]
        assert flag in values
    finally:
        server.shutdown()
        server.server_close()


def test_archive_and_background_status(tmp_path, tools):
    inner = tmp_path / "input" / "inner.txt"
    inner.write_text("flag{archive_nested}")
    archive = tmp_path / "input" / "bundle.zip"
    with zipfile.ZipFile(archive, "w") as handle:
        handle.write(inner, "nested/inner.txt")
    challenge_id = _submit(tools, tmp_path, "Archive demo", "Unpack the archive.", [archive], category="misc")
    result = tools.start_autonomous_solve(
        challenge_id, max_techniques=10, time_budget_seconds=60, background=True,
    )
    assert result["ok"], result
    run_id = result["run_id"]
    deadline = time.time() + 30
    status = None
    while time.time() < deadline:
        status = tools.get_solving_status(challenge_id=challenge_id)
        if status["run"]["status"] != "running" and (
            status.get("writeup_path") or status["run"].get("result_json")
        ):
            break
        time.sleep(0.2)
    assert status and status["run"]["status"] != "running"
    values = [item["value"] for item in status["candidates"]]
    assert "flag{archive_nested}" in values
    assert Path(status["writeup_path"]).is_file() or status["run"]["result_json"].get("writeup_path")


def test_web_injection_probes(tmp_path, tools):
    class Handler(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            from urllib.parse import urlparse, parse_qs
            parsed = urlparse(self.path)
            q = parse_qs(parsed.query).get("q", [""])[0]
            if parsed.path == "/":
                body = b"<html><form action='/search' method='get'><input name='q'></form></html>"
                code = 200
            elif parsed.path == "/search":
                if q == "{{7*7}}":
                    body, code = b"result=49", 200
                elif "../../../../etc/passwd" in q:
                    body, code = b"root:x:0:0:root:/root:/bin/bash", 200
                elif q == "'":
                    body, code = b"SQL syntax error near your query", 200
                else:
                    body, code = b"normal result", 200
            else:
                body, code = b"not found", 404
            self.send_response(code)
            self.send_header("Content-Type", "text/html")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        def log_message(self, *args):
            pass

    server = socketserver.TCPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        target = f"http://127.0.0.1:{server.server_address[1]}"
        challenge_id = _submit(tools, tmp_path, "Web probe demo", "Test the authorized search form.", target=target, category="web")
        result = tools.start_autonomous_solve(
            challenge_id, max_techniques=20, time_budget_seconds=120,
            allow_network=True, stop_on_strong_candidate=False, background=False,
        )
        assert result["ok"], result
        findings = tools.list_findings(challenge_id)["findings"]
        probes = [item for item in findings if item["kind"] == "web_probe"]
        status = tools.get_solving_status(challenge_id=challenge_id)
        assert len(probes) >= 2, (probes, findings, [(s["technique_id"], s["status"], s["summary"]) for s in status["steps"]])
    finally:
        server.shutdown()
        server.server_close()


def test_ctfd_submission_verification(tmp_path, tools, monkeypatch):
    from urllib.parse import parse_qs

    class Handler(http.server.BaseHTTPRequestHandler):
        def do_POST(self):
            length = int(self.headers.get("Content-Length", "0"))
            payload = json.loads(self.rfile.read(length) or b"{}")
            accepted = payload.get("submission") == "flag{ctfd_verified}"
            body = json.dumps({"success": True, "data": {
                "status": "correct" if accepted else "incorrect",
                "message": "accepted" if accepted else "nope",
            }}).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        def log_message(self, *args):
            pass

    server = socketserver.TCPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        monkeypatch.setenv("CTF_HUNTER_CTFD_URL", f"http://127.0.0.1:{server.server_address[1]}")
        monkeypatch.setenv("CTF_HUNTER_CTFD_TOKEN", "test-token")
        from ctf_hunter_mcp.runtime import reset_runtime
        reset_runtime()
        challenge_id = _submit(tools, tmp_path, "CTFd demo", "Submit to CTFd.", platform_id="7", category="misc")
        result = tools.submit_flag_ctfd(challenge_id, "flag{ctfd_verified}", confirm=True)
        assert result["ok"], result
        assert result["status"] == "verified", result
        assert tools.list_flag_candidates(challenge_id)["verified_flag"] == "flag{ctfd_verified}"
        knowledge = result.get("knowledge_update") or {}
        assert knowledge.get("knowledge_confirmed"), knowledge
    finally:
        server.shutdown()
        server.server_close()
