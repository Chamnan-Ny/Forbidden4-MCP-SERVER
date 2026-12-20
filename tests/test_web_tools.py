from __future__ import annotations

import threading
from http.server import BaseHTTPRequestHandler, HTTPServer


def test_jwt_inspect_crack_forge():
    from ctf_hunter_mcp import tools_web as web

    token = web._sign_jwt({"alg": "HS256", "typ": "JWT"}, {"user": "guest"}, "secret", "HS256")
    inspected = web.jwt_inspect(token)
    assert inspected["ok"]
    assert inspected["algorithm"] == "HS256"
    assert inspected["payload"]["user"] == "guest"

    cracked = web.jwt_crack(token)
    assert cracked["ok"]
    assert cracked["result"]["secret"] == "secret"

    forged = web.jwt_forge(token, claims={"role": "admin"}, secret="secret", algorithms=["HS256"])
    assert forged["ok"]
    assert forged["payload"]["role"] == "admin"
    assert any(item["algorithm"] == "none" for item in forged["variants"])
    signed = [item for item in forged["variants"] if item["algorithm"] == "HS256"]
    assert signed
    assert web.jwt_inspect(signed[0]["token"])["payload"]["role"] == "admin"


class _CookieHandler(BaseHTTPRequestHandler):
    def do_GET(self):  # noqa: N802
        if self.path == "/set":
            self.send_response(200)
            self.send_header("Set-Cookie", "sid=abc123; Path=/")
            self.end_headers()
            self.wfile.write(b"cookie set")
            return
        body = self.headers.get("Cookie", "none").encode()
        self.send_response(200)
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):  # noqa: D401
        return


def test_http_session_keeps_cookies():
    from ctf_hunter_mcp import tools_web as web

    server = HTTPServer(("127.0.0.1", 0), _CookieHandler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        opened = web.http_session_start(base_url=f"http://127.0.0.1:{server.server_address[1]}")
        assert opened["ok"]
        session_id = opened["session_id"]
        assert web.http_request(session_id, path="/set")["status"] == 200
        who = web.http_request(session_id, path="/who")
        assert who["status"] == 200
        assert "sid=abc123" in who["body"]
        assert any(item["session_id"] == session_id for item in web.http_session_list()["sessions"])
        assert web.http_session_close(session_id)["closed"]
    finally:
        server.shutdown()


def test_barcode_decode_qr(tmp_path):
    import pytest

    qrcode = pytest.importorskip("qrcode")

    from ctf_hunter_mcp import web_runtime

    image = qrcode.make("AICA{qr_test_payload}")
    path = tmp_path / "qr.png"
    image.save(path)

    result = web_runtime.barcode_decode(path)
    assert result["ok"]
    assert any("AICA{qr_test_payload}" in payload for payload in result["payloads"])
