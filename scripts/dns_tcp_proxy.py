#!/usr/bin/env python3
"""Localhost DNS forwarder for networks that block outbound UDP/53.

The VM's network path allows DNS over TCP/53 but drops UDP/53 to public
resolvers. This service listens on 127.0.0.1:53 over both UDP and TCP and
forwards every query to trusted DNS-over-TCP upstreams.

The VMware gateway resolver is intentionally NOT used by default: it rewrites
NXDOMAIN answers to a fake block-page address, which would poison CTF
subdomain enumeration. Public resolvers return correct NXDOMAIN. Add extra
upstreams (for example a CTF VPN resolver) in /etc/dns-tcp-proxy.upstreams.

Answers are cached briefly. Answers that are too large for the client's UDP
payload limit are returned with the TC bit set, so the client retries over TCP
against this same listener.
"""

from __future__ import annotations

import ipaddress
import os
import socket
import socketserver
import struct
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

LISTEN_ADDRESS = "127.0.0.1"
LISTEN_PORT = 53
UPSTREAM_PORT = 53
TIMEOUT = 4.0
MAX_DNS_SIZE = 65535
CACHE_TTL = 120.0
DEFAULT_UDP_PAYLOAD = 512
MAX_UDP_PAYLOAD = 4096
UPSTREAM_REFRESH = 300.0
UPSTREAM_CONFIG = "/etc/dns-tcp-proxy.upstreams"
DEFAULT_UPSTREAMS = ("8.8.8.8", "1.1.1.1")

_CACHE: dict[bytes, tuple[float, bytes]] = {}
_CACHE_LOCK = threading.Lock()

_UPSTREAM_LOCK = threading.Lock()
_UPSTREAM_HOSTS: tuple[str, ...] = ()
_UPSTREAM_EXPIRES = 0.0
_CONFIG_MTIME: float | None = None


def _recv_exact(sock: socket.socket, size: int) -> bytes:
    chunks: list[bytes] = []
    remaining = size
    while remaining > 0:
        chunk = sock.recv(remaining)
        if not chunk:
            raise ConnectionError("upstream closed the connection")
        chunks.append(chunk)
        remaining -= len(chunk)
    return b"".join(chunks)


class TCPUpstream:
    """Persistent DNS-over-TCP connection with reconnect and retry."""

    def __init__(self, host: str):
        self.host = host
        self.sock: socket.socket | None = None
        self.lock = threading.Lock()

    def _close(self) -> None:
        if self.sock is not None:
            try:
                self.sock.close()
            except OSError:
                pass
            self.sock = None

    def _connect(self) -> socket.socket:
        sock = socket.create_connection((self.host, UPSTREAM_PORT), timeout=TIMEOUT)
        sock.settimeout(TIMEOUT)
        self.sock = sock
        return sock

    def query(self, query: bytes) -> bytes:
        with self.lock:
            for attempt in range(2):
                try:
                    sock = self.sock or self._connect()
                    sock.sendall(len(query).to_bytes(2, "big") + query)
                    length = int.from_bytes(_recv_exact(sock, 2), "big")
                    if length <= 0 or length > MAX_DNS_SIZE:
                        raise ConnectionError("invalid DNS response length")
                    return _recv_exact(sock, length)
                except (OSError, ConnectionError):
                    self._close()
                    if attempt == 1:
                        break
            return b""


def _load_upstream_hosts() -> tuple[str, ...]:
    """Read trusted upstream IPs from the config file, falling back to defaults."""
    hosts: list[str] = []
    try:
        with open(UPSTREAM_CONFIG, encoding="utf-8") as handle:
            for raw in handle:
                value = raw.split("#", 1)[0].strip()
                if not value:
                    continue
                try:
                    ipaddress.ip_address(value)
                except ValueError:
                    print(
                        f"dns-tcp-proxy: ignoring invalid upstream {value!r}",
                        file=sys.stderr,
                        flush=True,
                    )
                    continue
                hosts.append(value)
    except FileNotFoundError:
        pass
    return tuple(dict.fromkeys(hosts)) or DEFAULT_UPSTREAMS


def _get_upstreams() -> list[TCPUpstream]:
    """Return upstream objects, reloading when the config file changes."""
    global _UPSTREAM_HOSTS, _UPSTREAM_EXPIRES, _UPSTREAMS, _CONFIG_MTIME

    now = time.monotonic()
    with _UPSTREAM_LOCK:
        try:
            mtime = os.stat(UPSTREAM_CONFIG).st_mtime
        except OSError:
            mtime = None
        config_changed = mtime != _CONFIG_MTIME
        if not _UPSTREAM_HOSTS or config_changed or now >= _UPSTREAM_EXPIRES:
            hosts = _load_upstream_hosts()
            if hosts != _UPSTREAM_HOSTS:
                _UPSTREAM_HOSTS = hosts
                _UPSTREAMS = [TCPUpstream(host) for host in hosts]
                with _CACHE_LOCK:
                    _CACHE.clear()
            _CONFIG_MTIME = mtime
            _UPSTREAM_EXPIRES = now + UPSTREAM_REFRESH
        return _UPSTREAMS


_UPSTREAMS: list[TCPUpstream] = []


def _race(query: bytes) -> bytes:
    upstreams = _get_upstreams()
    pool = ThreadPoolExecutor(max_workers=len(upstreams))
    futures = {pool.submit(upstream.query, query): upstream for upstream in upstreams}
    try:
        for future in as_completed(futures, timeout=TIMEOUT + 1.0):
            try:
                response = future.result()
            except (OSError, ConnectionError):
                response = b""
            if response:
                return response
    except TimeoutError:
        pass
    finally:
        for future in futures:
            future.cancel()
        pool.shutdown(wait=False, cancel_futures=True)
    return b""


def forward(query: bytes) -> bytes:
    """Return a cached answer or race the persistent TCP upstreams."""
    # DNS transaction IDs differ between retries; normalize them so the cache
    # matches the same question.
    cache_key = b"\x00\x00" + query[2:] if len(query) >= 2 else query
    now = time.monotonic()
    with _CACHE_LOCK:
        cached = _CACHE.get(cache_key)
        if cached and now - cached[0] < CACHE_TTL:
            # Restore the caller's transaction ID.
            if len(query) >= 2 and len(cached[1]) >= 2:
                return query[:2] + cached[1][2:]
            return cached[1]
    response = _race(query)
    if response:
        with _CACHE_LOCK:
            _CACHE[cache_key] = (now, response)
            if len(_CACHE) > 2048:
                oldest = sorted(_CACHE.items(), key=lambda item: item[1][0])[:512]
                for key, _ in oldest:
                    _CACHE.pop(key, None)
    return response


def _skip_name(message: bytes, offset: int) -> int:
    """Skip a DNS name, handling compression pointers."""
    while offset < len(message):
        length = message[offset]
        if length == 0:
            return offset + 1
        if length & 0xC0 == 0xC0:
            return offset + 2
        offset += 1 + length
    return offset


def _question_end(message: bytes) -> int:
    if len(message) < 12:
        return 12
    try:
        qdcount = int.from_bytes(message[4:6], "big")
        offset = 12
        for _ in range(qdcount):
            offset = _skip_name(message, offset) + 4
        return min(offset, len(message))
    except (IndexError, ValueError):
        return 12


def _udp_payload_limit(query: bytes) -> int:
    """Return the EDNS0 advertised UDP payload size, or the 512-byte default."""
    if len(query) < 12:
        return DEFAULT_UDP_PAYLOAD
    try:
        qdcount, ancount, nscount, arcount = struct.unpack("!HHHH", query[4:12])
        offset = 12
        for _ in range(qdcount):
            offset = _skip_name(query, offset) + 4
        for _ in range(ancount + nscount):
            offset = _skip_name(query, offset)
            rdlength = int.from_bytes(query[offset + 8 : offset + 10], "big")
            offset += 10 + rdlength
        for _ in range(arcount):
            offset = _skip_name(query, offset)
            rtype = int.from_bytes(query[offset : offset + 2], "big")
            rclass = int.from_bytes(query[offset + 2 : offset + 4], "big")
            rdlength = int.from_bytes(query[offset + 8 : offset + 10], "big")
            if rtype == 41:  # OPT
                return max(DEFAULT_UDP_PAYLOAD, min(rclass, MAX_UDP_PAYLOAD))
            offset += 10 + rdlength
    except (IndexError, ValueError):
        pass
    return DEFAULT_UDP_PAYLOAD


def _truncated(query: bytes, response: bytes) -> bytes:
    """Return a TC=1 response containing only the header and question."""
    if len(response) < 12:
        return response
    end = _question_end(query)
    header = bytearray(response[:12])
    flags = int.from_bytes(header[2:4], "big") | 0x0200  # TC
    header[2:4] = flags.to_bytes(2, "big")
    header[6:12] = b"\x00" * 6  # ANCOUNT, NSCOUNT, ARCOUNT
    return bytes(header) + query[12:end]


class UDPHandler(socketserver.BaseRequestHandler):
    def handle(self) -> None:
        data, sock = self.request
        response = forward(data)
        if not response:
            return
        if len(response) > _udp_payload_limit(data):
            response = _truncated(data, response)
        sock.sendto(response, self.client_address)


class TCPHandler(socketserver.BaseRequestHandler):
    def handle(self) -> None:
        sock: socket.socket = self.request
        sock.settimeout(10.0)
        try:
            length = int.from_bytes(_recv_exact(sock, 2), "big")
            if length <= 0 or length > MAX_DNS_SIZE:
                return
            query = _recv_exact(sock, length)
            response = forward(query)
            if response:
                sock.sendall(len(response).to_bytes(2, "big") + response)
        except (OSError, ConnectionError):
            pass


class UDPServer(socketserver.ThreadingUDPServer):
    allow_reuse_address = True
    daemon_threads = True
    max_packet_size = MAX_DNS_SIZE


class TCPServer(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True
    request_queue_size = 64


def _get_upstream_hosts() -> tuple[str, ...]:
    _get_upstreams()
    return _UPSTREAM_HOSTS


def main() -> int:
    try:
        udp_server = UDPServer((LISTEN_ADDRESS, LISTEN_PORT), UDPHandler)
        tcp_server = TCPServer((LISTEN_ADDRESS, LISTEN_PORT), TCPHandler)
    except OSError as exc:
        print(f"dns-tcp-proxy failed: {exc}", file=sys.stderr, flush=True)
        return 1

    tcp_thread = threading.Thread(target=tcp_server.serve_forever, daemon=True)
    tcp_thread.start()
    print(
        f"dns-tcp-proxy listening on {LISTEN_ADDRESS}:{LISTEN_PORT} "
        f"(udp+tcp, upstreams={','.join(_get_upstream_hosts())})",
        flush=True,
    )
    try:
        udp_server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        udp_server.server_close()
        tcp_server.shutdown()
        tcp_server.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
