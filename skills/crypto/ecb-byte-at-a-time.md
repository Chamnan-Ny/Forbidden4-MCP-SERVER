---
id: ecb-byte-at-a-time
name: AES-ECB byte-at-a-time oracle (packed, parallel)
description: Recover a secret appended to a chosen prefix from a metered AES-ECB encryption oracle. Packs maximum candidate blocks per request and splits the alphabet across per-session token buckets.
category: crypto
triggers: [ecb, aes, oracle, chosen plaintext, byte-at-a-time, encryption service, nonce, seal, standing order]
tools: [python3]
requires: [target]
auto: true
trusted: true
priority: 92
network: true
validation: tested
version: 1.0.0
level: advanced
depends_on: [crypto-category-overview, challenge-tryhackme-writeup-27327e]
references: [skill:crypto-category-overview, skill:challenge-tryhackme-writeup-27327e]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---

# AES-ECB byte-at-a-time oracle

Use when a service returns `AES-ECB(your input || secret)` and meters requests
per block or per note. The banner usually says `filed_as`, `max_note`, and a
token-bucket rate. This skill recovers the whole secret, not just the flag.

Key points:

- Verify the nonce is a replay guard, not key derivation: the same note with
  two chained nonces must produce the same ciphertext.
- Find the block size from ciphertext-length steps, then the secret length from
  the PKCS#7 step (`S = len(ct(0)) - first_L_that_grows`).
- For byte `i`, use `L = (block - 1 - i) % block`, fetch the target block with
  a one-block note, then pack `slots` candidate blocks `known15 || guess` into
  one note.
- If the bucket is per connection, open several sessions and give each a
  disjoint slice of the 256-value alphabet.

```python
import concurrent.futures
import json
import math
import socket
import ssl
import sys

TARGET = "{target}"
BLOCK = 16
SESSIONS = 16


def parse_target(value):
    raw = value.strip()
    if raw.lower().startswith(("ncat ", "nc ", "netcat ")):
        parts = raw.split()
        tls = "--ssl" in parts or "-C" in parts
        host, port = parts[-2], int(parts[-1])
        return host, port, tls
    if "://" in raw:
        scheme, rest = raw.split("://", 1)
        hostport = rest.split("/", 1)[0]
        host, _, port = hostport.rpartition(":")
        return host.strip("[]"), int(port), scheme.lower() in ("ssl", "tls", "https")
    host, _, port = raw.rpartition(":")
    return host, int(port), False


class Oracle:
    def __init__(self, host, port, tls):
        raw = socket.create_connection((host, port), timeout=60)
        if tls:
            ctx = ssl.create_default_context()
            ctx.check_hostname = False
            ctx.verify_mode = ssl.CERT_NONE
            raw = ctx.wrap_socket(raw, server_hostname=host)
        raw.settimeout(180)
        self.sock = raw
        self.buf = b""
        self.banner = self.recv_json()
        req = self.banner.get("counter_note", {}).get("request", "")
        template = json.loads(req) if isinstance(req, str) and req else (req or {})
        self.cmd_field = next((k for k in template if "cmd" in k.lower()), "cmd")
        self.note_field = next((k for k in template if "note" in k.lower()), "note")
        self.nonce_field = next((k for k in template if "nonce" in k.lower()), "nonce")
        self.file_cmd = template.get(self.cmd_field) or "file"
        self.nonce = self.banner.get("first_nonce", "")
        self.ct_field = ""
        self.max_note = int(self.banner.get("max_note") or self.banner.get("max_note_bytes") or 512)
        self.calls = 0

    def recv_line(self):
        while b"\n" not in self.buf:
            chunk = self.sock.recv(65536)
            if not chunk:
                raise EOFError("connection closed")
            self.buf += chunk
        line, self.buf = self.buf.split(b"\n", 1)
        return line

    def recv_json(self):
        return json.loads(self.recv_line().decode("utf-8", "replace"))

    def send_json(self, obj):
        self.sock.sendall(json.dumps(obj, separators=(",", ":")).encode() + b"\n")
        return self.recv_json()

    def file(self, note):
        body = {self.cmd_field: self.file_cmd, self.note_field: note.hex()}
        if self.nonce:
            body[self.nonce_field] = self.nonce
        response = self.send_json(body)
        self.calls += 1
        if response.get("ok") is False:
            raise RuntimeError(str(response))
        self.nonce = response.get("next_nonce", self.nonce)
        if not self.ct_field:
            for key, value in response.items():
                if isinstance(value, str) and len(value) >= 32 and len(value) % 2 == 0:
                    try:
                        bytes.fromhex(value)
                    except ValueError:
                        continue
                    self.ct_field = key
                    break
        if not self.ct_field:
            raise RuntimeError("no ciphertext field: " + ",".join(response))
        return bytes.fromhex(response[self.ct_field])

    def close(self):
        try:
            self.sock.close()
        except OSError:
            pass


def detect_block_size(oracle):
    previous = len(oracle.file(b""))
    for length in range(1, 33):
        current = len(oracle.file(b"\x00" * length))
        if current != previous:
            return abs(current - previous)
        previous = current
    return BLOCK


def secret_length(oracle, block):
    base = len(oracle.file(b""))
    for length in range(1, block + 1):
        if len(oracle.file(b"\x00" * length)) != base:
            return base - length
    return base - 1


def round_worker(oracle, index, prefix, values, block):
    length = (block - 1 - index) % block
    note = b"\x00" * length
    ct = oracle.file(note)
    position = length + index
    start = position - position % block
    known = (note + prefix)[start:start + block - 1]
    target = ct[start:start + block]
    blob = b"".join(known + bytes([value]) for value in values)
    response = oracle.file(blob)
    for offset, value in enumerate(values):
        if response[offset * block:(offset + 1) * block] == target:
            return value
    return None


def main():
    host, port, tls = parse_target(TARGET)
    oracle = Oracle(host, port, tls)
    block = detect_block_size(oracle)
    size = secret_length(oracle, block)
    slots = max(1, min(oracle.max_note // block, math.ceil(256 / SESSIONS)))
    print(f"[*] block={block} secret_len={size} slots={slots}", file=sys.stderr, flush=True)
    clients = [oracle]
    for _ in range(SESSIONS - 1):
        try:
            clients.append(Oracle(host, port, tls))
        except OSError:
            break
    print(f"[*] sessions={len(clients)}", file=sys.stderr, flush=True)
    order = list(range(256))
    prefix = bytearray()
    pool = concurrent.futures.ThreadPoolExecutor(max_workers=len(clients))
    for index in range(size):
        found = None
        for offset in range(0, len(order), slots * len(clients)):
            futures = []
            for worker, client in enumerate(clients):
                values = order[offset + worker * slots:offset + (worker + 1) * slots]
                if values:
                    futures.append(pool.submit(
                        round_worker, client, index, bytes(prefix), values, block
                    ))
            matches = [f.result() for f in futures]
            matches = [value for value in matches if value is not None]
            if len(set(matches)) > 1:
                raise RuntimeError("sessions disagree on the secret")
            if matches:
                found = matches[0]
                break
        if found is None:
            raise RuntimeError(f"no match at byte {index}")
        prefix.append(found)
        if index % 8 == 0 or index == size - 1:
            print(f"[*] {index + 1}/{size} bytes", file=sys.stderr, flush=True)
    pool.shutdown(wait=False, cancel_futures=True)
    text = bytes(prefix).decode("utf-8", "replace")
    print("RECOVERED_TEXT: " + text)
    print("RECOVERED_HEX: " + bytes(prefix).hex())
    for client in clients:
        client.close()


try:
    main()
except Exception as exc:
    print(f"[-] {type(exc).__name__}: {exc}", file=sys.stderr)
    raise
```
