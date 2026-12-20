"""Central specialist-MCP registry and stdio/HTTP proxy.

The main ctf-hunter server is the MCP host for specialist servers. It keeps
their implementations untouched and exposes a small, searchable proxy surface
instead of mirroring hundreds of tools into the agent's context.

Transport support:
- stdio: launch a configured command, initialize, list tools, keep the session.
- http: connect to a Streamable HTTP endpoint when configured.
"""

from __future__ import annotations

import asyncio
import concurrent.futures
import hashlib
import json
import logging
import os
import re
import threading
import time
from contextlib import AsyncExitStack
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Any

from mcp import ClientSession
from mcp.client.sse import sse_client
from mcp.client.stdio import StdioServerParameters, stdio_client

from .config import Settings

LOG = logging.getLogger(__name__)

CATEGORY_ALIASES = {
    "cryptography": "crypto",
    "crypt": "crypto",
    "forensic": "forensics",
    "steganography": "stego",
    "rev": "reverse",
    "re": "reverse",
    "binexp": "pwn",
    "binary": "pwn",
    "miscellaneous": "misc",
}

CATEGORY_SERVER_ORDER = {
    "crypto": ["ctf-mcp", "reverselab", "steganography"],
    "web": [
        "burp-ultra",
        "praetor",
        "ptai",
        "playwright",
        "nuclei",
        "ctf-mcp",
        "reverselab",
        "openosint",
        "aynops",
    ],
    "pwn": ["ctf-mcp", "reverselab", "ptai", "praetor"],
    "reverse": ["reverselab", "file-scanner", "ctf-mcp"],
    "forensics": [
        "pcap",
        "volpilot",
        "wireshark",
        "file-scanner",
        "ctf-mcp",
        "steganography",
        "ptai",
    ],
    "stego": ["steganography", "ctf-mcp"],
    "osint": ["osint-mcp", "openosint", "aynops", "ptai"],
    "misc": [
        "ctf-mcp",
        "lotus",
        "steganography",
        "praetor",
        "ptai",
        "aynops",
        "file-scanner",
    ],
}

_CATEGORY_WORDS = {
    "crypto": (
        "base64", "base32", "base58", "base85", "xor", "aes", "des", "rc4", "rsa",
        "caesar", "vigenere", "atbash", "affine", "rail", "playfair", "hill",
        "hash", "frequency", "cipher", "encoding", "jwt", "crypto",
    ),
    "web": (
        "sql", "xss", "ssti", "ssrf", "xxe", "csrf", "jwt", "oauth", "cors",
        "http", "graphql", "deserialize", "smuggl", "websocket", "web",
    ),
    "pwn": (
        "shellcode", "cyclic", "pattern", "rop", "format", "heap", "tcache",
        "fastbin", "srop", "one_gadget", "libc", "pwn", "exploit",
    ),
    "reverse": (
        "disassembl", "decompil", "ghidra", "ida", "rizin", "binary", "elf",
        "pe_", "wasm", "apk", "dotnet", "reverse", "crackme", "unpack",
    ),
    "forensics": (
        "pcap", "packet", "memory", "volatility", "carv", "disk", "filesystem",
        "registry", "timeline", "log", "forensic", "http", "dns",
    ),
    "stego": (
        "steg", "lsb", "chi_square", "bitplane", "jpeg", "audio", "wav",
        "png", "gif", "zero_width", "zwc", "watermark", "embed",
    ),
    "osint": (
        "domain", "whois", "rdap", "dns", "subdomain", "certificate",
        "breach", "shodan", "censys", "username", "email", "osint", "gravity",
    ),
}


def normalize_category(value: str) -> str:
    lowered = (value or "").strip().lower()
    return CATEGORY_ALIASES.get(lowered, lowered)


def infer_tool_category(name: str, description: str, spec_categories: list[str]) -> str:
    text = f"{name} {description}".lower()
    for category, words in _CATEGORY_WORDS.items():
        if any(word in text for word in words):
            return category
    return spec_categories[0] if spec_categories else "misc"


@dataclass
class SpecialistSpec:
    id: str
    name: str
    description: str
    category: str
    categories: list[str]
    transport: str
    command: str
    args: list[str] = field(default_factory=list)
    cwd: str = ""
    url: str = ""
    headers: dict[str, str] = field(default_factory=dict)
    env: dict[str, str] = field(default_factory=dict)
    env_from: dict[str, str] = field(default_factory=dict)
    requires_env: list[str] = field(default_factory=list)
    include_tools: list[str] = field(default_factory=list)
    exclude_tools: list[str] = field(default_factory=list)
    enabled: bool = True
    priority: int = 50
    tags: list[str] = field(default_factory=list)
    examples: list[str] = field(default_factory=list)
    startup_timeout: int = 35
    call_timeout: int = 180


@dataclass
class ToolInfo:
    server: str
    name: str
    description: str
    input_schema: dict[str, Any]
    category: str
    categories: list[str]
    qualified: str
    duplicate: bool = False

    def as_dict(self, *, include_schema: bool = True) -> dict[str, Any]:
        item = {
            "server": self.server,
            "tool": self.name,
            "qualified_name": self.qualified,
            "description": self.description,
            "category": self.category,
            "categories": self.categories,
            "duplicate": self.duplicate,
        }
        if include_schema:
            item["input_schema"] = self.input_schema
        return item


@dataclass
class LiveSession:
    spec: SpecialistSpec
    worker: "_SessionWorker"
    tools: list[ToolInfo]
    connected_at: float
    error: str = ""


class _AsyncLoop:
    def __init__(self) -> None:
        self.loop = asyncio.new_event_loop()
        self.thread = threading.Thread(target=self._run, name="ctf-specialists", daemon=True)
        self.thread.start()

    def _run(self) -> None:
        asyncio.set_event_loop(self.loop)
        self.loop.run_forever()

    def run(self, coro, timeout: float):
        future = asyncio.run_coroutine_threadsafe(coro, self.loop)
        return future.result(timeout=timeout)

    def close(self) -> None:
        self.loop.call_soon_threadsafe(self.loop.stop)
        self.thread.join(timeout=5)


class SpecialistError(RuntimeError):
    pass


class _SessionWorker:
    """Own a stdio session in one long-lived asyncio task.

    MCP/anyio context managers must be entered and exited in the same task.
    Keeping each session in its own task also makes timeouts and reconnects
    independent per specialist.
    """

    def __init__(self, spec: SpecialistSpec, env: dict[str, str], loop: _AsyncLoop) -> None:
        self.spec = spec
        self.env = env
        self.loop = loop
        self.queue: asyncio.Queue = asyncio.Queue()
        self.ready: concurrent.futures.Future = concurrent.futures.Future()
        self.task: concurrent.futures.Future | None = None
        self.tools: list[ToolInfo] = []

    def start(self) -> None:
        self.task = asyncio.run_coroutine_threadsafe(self._run(), self.loop.loop)

    async def _run(self) -> None:
        stack = AsyncExitStack()
        try:
            if self.spec.transport == "sse":
                if not self.spec.url:
                    raise SpecialistError("sse transport requires a url")
                url = _expand(self.spec.url, self.env)
                headers = {
                    key: _expand(value, self.env)
                    for key, value in (self.spec.headers or {}).items()
                }
                read, write = await stack.enter_async_context(
                    sse_client(url, headers=headers or None)
                )
            elif self.spec.transport in ("http", "streamable-http"):
                raise SpecialistError(
                    "streamable HTTP transport is not enabled; use stdio or sse"
                )
            else:
                params = StdioServerParameters(
                    command=self.spec.command,
                    args=self.spec.args,
                    env=self.env,
                    cwd=self.spec.cwd or None,
                )
                read, write = await stack.enter_async_context(stdio_client(params))
            session = await stack.enter_async_context(ClientSession(read, write))
            await asyncio.wait_for(session.initialize(), timeout=self.spec.startup_timeout)
            listed = await asyncio.wait_for(session.list_tools(), timeout=self.spec.startup_timeout)
            self.tools = _normalize_tools(self.spec, listed.tools)
            if not self.ready.done():
                self.ready.set_result(True)
            while True:
                item = await self.queue.get()
                if item is None:
                    break
                future, tool, arguments, timeout = item
                try:
                    result = await asyncio.wait_for(session.call_tool(tool, arguments), timeout=timeout)
                    if not future.done():
                        future.set_result(result)
                except Exception as exc:
                    if not future.done():
                        future.set_exception(exc)
        except BaseException as exc:
            if not self.ready.done():
                self.ready.set_exception(exc)
            else:
                LOG.warning("specialist worker %s stopped: %s", self.spec.id, exc)
        finally:
            try:
                await stack.aclose()
            except Exception:
                LOG.debug("specialist worker %s close error", self.spec.id, exc_info=True)

    def call(self, tool: str, arguments: dict[str, Any], timeout: float):
        future: concurrent.futures.Future = concurrent.futures.Future()
        self.loop.loop.call_soon_threadsafe(
            self.queue.put_nowait, (future, tool, arguments, max(1, min(timeout, 900)))
        )
        return future.result(timeout=max(2, timeout + 5))

    def stop(self) -> None:
        if self.task is None:
            return
        try:
            self.loop.loop.call_soon_threadsafe(self.queue.put_nowait, None)
            self.task.result(timeout=8)
        except Exception:
            LOG.debug("specialist worker %s did not stop cleanly", self.spec.id, exc_info=True)


def _normalize_tools(spec: SpecialistSpec, tools: list[Any]) -> list[ToolInfo]:
    records: list[ToolInfo] = []
    include = set(spec.include_tools or [])
    exclude = set(spec.exclude_tools or [])
    for raw in tools:
        name = str(getattr(raw, "name", ""))
        if not name:
            continue
        if include and name not in include:
            continue
        if name in exclude:
            continue
        description = str(getattr(raw, "description", "") or "")
        schema = getattr(raw, "input_schema", None) or getattr(raw, "inputSchema", None) or {}
        if hasattr(schema, "model_dump"):
            schema = schema.model_dump()
        if not isinstance(schema, dict):
            schema = {}
        inferred = infer_tool_category(name, description, spec.categories or ["misc"])
        category = inferred if inferred != "misc" or spec.category in ("mixed", "all") else spec.category
        categories = list(dict.fromkeys([category, *spec.categories]))
        records.append(ToolInfo(
            server=spec.id,
            name=name,
            description=description[:2000],
            input_schema=schema,
            category=category,
            categories=categories,
            qualified=f"{spec.id}::{name}",
        ))
    by_name: dict[str, list[ToolInfo]] = {}
    for record in records:
        by_name.setdefault(record.name, []).append(record)
    for group in by_name.values():
        if len(group) > 1:
            for record in group:
                record.duplicate = True
    return records


def _dotenv_values(path: Path) -> dict[str, str]:
    values: dict[str, str] = {}
    if not path.is_file():
        return values
    try:
        for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            key = key.strip()
            if not key or not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", key):
                continue
            values[key] = value.strip().strip("'\"")
    except OSError:
        pass
    return values


def _expand(value: str, env: dict[str, str]) -> str:
    def replace(match: re.Match) -> str:
        return env.get(match.group(1) or match.group(2), "")

    return re.sub(r"\$\{([A-Za-z_][A-Za-z0-9_]*)\}|\$([A-Za-z_][A-Za-z0-9_]*)", replace, value)


_PROFILE_ENV_FORBIDDEN_RE = re.compile(
    r"(?i)(?:^|_)(?:KEY|TOKEN|PASSWORD|PASSWD|SECRET)$"
)


def profile_env_allowed(key: str) -> bool:
    """Profiles may configure behavior, not credentials or panel secrets."""
    normalized = str(key or "").strip()
    if not normalized or not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", normalized):
        return False
    if normalized.upper().startswith("CTF_HUNTER_"):
        return False
    return not _PROFILE_ENV_FORBIDDEN_RE.search(normalized)


class SpecialistManager:
    def __init__(self, settings: Settings, config_path: Path | None = None) -> None:
        self.settings = settings
        self.config_path = Path(config_path or settings.specialists_config)
        self.specs: dict[str, SpecialistSpec] = {}
        self._sessions: dict[str, LiveSession] = {}
        self._locks: dict[str, threading.Lock] = {}
        self._lock = threading.RLock()
        self._loop: _AsyncLoop | None = None
        self._cache_path = settings.data_dir / "specialists_registry.json"
        self._cached_tools: dict[str, list[dict]] = {}
        self._result_cache: dict[str, tuple[float, dict]] = {}
        self.profile_path: Path | None = (
            settings.specialist_profile_path
            if hasattr(settings, "specialist_profile_path")
            else None
        )
        self.profile_errors: dict[str, str] = {}
        self.profile_count = 0
        self._load_config()
        self._apply_profiles()
        self._load_cache()

    # ---------------------------------------------------------------- config
    def _load_config(self) -> None:
        if not self.config_path.is_file():
            LOG.warning("specialist config not found: %s", self.config_path)
            return
        try:
            data = json.loads(self.config_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            LOG.error("could not load specialist config: %s", exc)
            return
        raw_specs = data.get("specialists", data)
        for spec_id, raw in raw_specs.items():
            if not isinstance(raw, dict):
                continue
            categories = [normalize_category(str(item)) for item in raw.get("categories", [raw.get("category", "misc")])]
            categories = list(dict.fromkeys(item for item in categories if item))
            self.specs[spec_id] = SpecialistSpec(
                id=spec_id,
                name=str(raw.get("name") or spec_id),
                description=str(raw.get("description") or ""),
                category=normalize_category(str(raw.get("category") or (categories[0] if categories else "misc"))),
                categories=categories,
                transport=str(raw.get("transport") or "stdio"),
                command=str(raw.get("command") or ""),
                args=[str(item) for item in raw.get("args", [])],
                cwd=str(raw.get("cwd") or ""),
                url=str(raw.get("url") or ""),
                headers={str(k): str(v) for k, v in raw.get("headers", {}).items()},
                env={str(k): str(v) for k, v in raw.get("env", {}).items()},
                env_from={str(k): str(v) for k, v in raw.get("env_from", {}).items()},
                requires_env=[str(item) for item in raw.get("requires_env", [])],
                include_tools=[str(item) for item in raw.get("include_tools", [])],
                exclude_tools=[str(item) for item in raw.get("exclude_tools", [])],
                enabled=bool(raw.get("enabled", True)),
                priority=int(raw.get("priority") or 50),
                tags=[str(item) for item in raw.get("tags", [])],
                examples=[str(item) for item in raw.get("examples", [])],
                startup_timeout=int(raw.get("startup_timeout") or 35),
                call_timeout=int(raw.get("call_timeout") or 180),
            )
            self._locks.setdefault(spec_id, threading.Lock())

    def reload_config(self) -> None:
        """Reload specs and re-apply administrator profiles."""
        with self._lock:
            self.specs = {}
            self.profile_errors = {}
            self.profile_count = 0
            self._load_config()
            self._apply_profiles()

    # ---------------------------------------------------------------- profiles
    def _apply_profiles(self) -> None:
        """Apply the optional administrator-owned profile file.

        Profile fields are authoritative for the named specialist. A malformed
        or unsafe profile disables that specialist and records an error instead
        of silently falling back to the config file's command.
        """
        self.profile_errors = {}
        self.profile_count = 0
        path = self.profile_path
        if not path:
            return
        if not path.is_file():
            self.profile_errors["_file"] = f"profile file not found: {path}"
            return
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            self.profile_errors["_file"] = f"invalid profile file: {exc}"
            return
        if not isinstance(data, dict):
            self.profile_errors["_file"] = "profile file must be a JSON object keyed by specialist name"
            return
        raw_profiles = data.get("profiles") if isinstance(data.get("profiles"), dict) else data
        for name, raw in raw_profiles.items():
            if not isinstance(raw, dict):
                self.profile_errors[str(name)] = "profile entry must be an object"
                self._disable_spec(str(name))
                continue
            spec = self.specs.get(str(name))
            if spec is None:
                self.profile_errors[str(name)] = "profile names an unknown specialist"
                continue
            profile_env = {}
            for key, value in (raw.get("env") or {}).items():
                if not profile_env_allowed(str(key)):
                    self.profile_errors[str(name)] = (
                        f"forbidden profile env name: {key} (credential-style and CTF_HUNTER_* names are refused)"
                    )
                    self._disable_spec(str(name))
                    profile_env = {}
                    break
                profile_env[str(key)] = str(value)
            if str(name) in self.profile_errors:
                continue
            profile_env_from = {}
            env_from_raw = raw.get("env_from") or {}
            if isinstance(env_from_raw, dict):
                for target, source in env_from_raw.items():
                    if not profile_env_allowed(str(target)):
                        self.profile_errors[str(name)] = (
                            f"forbidden profile env_from target: {target}"
                        )
                        self._disable_spec(str(name))
                        break
                    profile_env_from[str(target)] = str(source)
            if str(name) in self.profile_errors:
                continue
            changes: dict[str, Any] = {}
            if "command" in raw:
                changes["command"] = str(raw.get("command") or "")
            if "args" in raw:
                args = raw.get("args") or []
                if not isinstance(args, list):
                    self.profile_errors[str(name)] = "profile args must be a list"
                    self._disable_spec(str(name))
                    continue
                changes["args"] = [str(item) for item in args]
            if "cwd" in raw:
                changes["cwd"] = str(raw.get("cwd") or "")
            if "env" in raw:
                changes["env"] = profile_env
            if "env_from" in raw:
                changes["env_from"] = profile_env_from
            if "enabled" in raw:
                changes["enabled"] = bool(raw.get("enabled"))
            for timeout_field in ("startup_timeout", "call_timeout"):
                if timeout_field in raw:
                    try:
                        changes[timeout_field] = int(raw.get(timeout_field))
                    except (TypeError, ValueError):
                        self.profile_errors[str(name)] = f"profile {timeout_field} must be an integer"
                        self._disable_spec(str(name))
                        break
            if str(name) in self.profile_errors:
                continue
            self.specs[str(name)] = replace(spec, **changes)
            self.profile_count += 1

    def _disable_spec(self, name: str) -> None:
        spec = self.specs.get(name)
        if spec is not None:
            self.specs[name] = replace(spec, enabled=False)

    def profile_status(self) -> dict[str, Any]:
        return {
            "profile_file": str(self.profile_path) if self.profile_path else "",
            "profiles_applied": self.profile_count,
            "errors": dict(self.profile_errors),
        }

    def _load_cache(self) -> None:
        try:
            data = json.loads(self._cache_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            return
        if isinstance(data, dict):
            for server, tools in data.items():
                if isinstance(tools, list):
                    self._cached_tools[server] = [item for item in tools if isinstance(item, dict)]

    def _save_cache(self) -> None:
        try:
            self._cache_path.parent.mkdir(parents=True, exist_ok=True)
            self._cache_path.write_text(
                json.dumps(self._cached_tools, indent=2, ensure_ascii=False),
                encoding="utf-8",
            )
        except OSError as exc:
            LOG.warning("could not save specialist registry cache: %s", exc)

    # ---------------------------------------------------------------- env
    def _base_env(self) -> dict[str, str]:
        env = dict(os.environ)
        for key, value in _dotenv_values(self.settings.workspace / ".env").items():
            env.setdefault(key, value)
        return env

    def _resolved_env(self, spec: SpecialistSpec) -> tuple[dict[str, str] | None, str]:
        env = {**self._base_env(), **spec.env}
        for target, source in spec.env_from.items():
            value = env.get(source, "")
            if not value:
                attr = source.lower()
                if attr.startswith("ctf_hunter_"):
                    attr = attr[len("ctf_hunter_"):]
                value = str(getattr(self.settings, attr, "") or "")
            if value:
                env[target] = value
        env = {key: _expand(value, env) for key, value in env.items()}
        for key in spec.requires_env:
            if not env.get(key):
                return None, f"missing environment variable {key}"
        if spec.command:
            if "/" in spec.command and not Path(spec.command).is_file():
                return None, f"command not found: {spec.command}"
            if "/" not in spec.command and not any(
                (Path(root) / spec.command).is_file()
                for root in env.get("PATH", "").split(":")
                if root
            ):
                # Let the OS resolve it; report clearly if it fails at start.
                pass
        if spec.cwd and not Path(spec.cwd).is_dir():
            return None, f"working directory not found: {spec.cwd}"
        return env, ""

    # ---------------------------------------------------------------- loop/session
    def _ensure_loop(self) -> _AsyncLoop:
        with self._lock:
            if self._loop is None:
                self._loop = _AsyncLoop()
            return self._loop

    def connect(self, server: str, *, refresh: bool = False) -> dict:
        spec = self.specs.get(server)
        if not spec:
            return {"server": server, "status": "unknown", "error": "specialist not configured"}
        profile_error = self.profile_errors.get(server, "")
        if profile_error:
            return {"server": server, "status": "profile_error", "error": profile_error}
        if not spec.enabled:
            return {"server": server, "status": "disabled", "error": "specialist disabled in config"}
        env, env_error = self._resolved_env(spec)
        if env is None:
            return {"server": server, "status": "missing_env", "error": env_error}
        lock = self._locks.setdefault(server, threading.Lock())
        with lock:
            existing = self._sessions.get(server)
            if existing and not refresh:
                return self.status(server)
            if existing:
                self._close_session(server)
            loop = self._ensure_loop()
            started = time.time()
            worker = _SessionWorker(spec, env, loop)
            try:
                worker.start()
                worker.ready.result(timeout=spec.startup_timeout + 10)
                self._cached_tools[server] = [tool.as_dict(include_schema=True) for tool in worker.tools]
                live = LiveSession(spec=spec, worker=worker, tools=worker.tools, connected_at=time.time())
            except Exception as exc:
                LOG.warning("specialist %s failed to start: %s", server, exc)
                try:
                    worker.stop()
                except Exception:
                    pass
                self._cached_tools.pop(server, None)
                self._save_cache()
                return {
                    "server": server,
                    "status": "error",
                    "error": f"{type(exc).__name__}: {str(exc)[:1000]}",
                    "duration_ms": int((time.time() - started) * 1000),
                }
            self._sessions[server] = live
            self._save_cache()
            return self.status(server)

    def _close_session(self, server: str) -> None:
        live = self._sessions.pop(server, None)
        if not live:
            return
        try:
            live.worker.stop()
        except Exception:
            LOG.warning("error closing specialist %s", server, exc_info=True)

    def _cache_key(self, server: str, tool: str, arguments: dict[str, Any]) -> str:
        return hashlib.sha256(
            json.dumps(
                {"server": server, "tool": tool, "arguments": arguments},
                sort_keys=True,
                ensure_ascii=False,
                default=str,
            ).encode("utf-8")
        ).hexdigest()

    def cache_stats(self) -> dict:
        ttl = self.settings.specialist_cache_ttl_seconds
        now = time.time()
        with self._lock:
            fresh = (
                sum(1 for timestamp, _ in self._result_cache.values() if now - timestamp <= ttl)
                if ttl > 0
                else 0
            )
            return {
                "entries": len(self._result_cache),
                "fresh": fresh,
                "ttl_seconds": ttl,
                "max_entries": self.settings.specialist_cache_max_entries,
            }

    def clear_cache(self) -> dict:
        with self._lock:
            removed = len(self._result_cache)
            self._result_cache.clear()
        return {"ok": True, "removed": removed}

    def stop(self, server: str) -> dict:
        """Stop one live specialist session while keeping it available for lazy restart."""
        with self._lock:
            self._close_session(server)
        return self.status(server)

    def close(self) -> None:
        with self._lock:
            for server in list(self._sessions):
                self._close_session(server)
            if self._loop is not None:
                self._loop.close()
                self._loop = None

    # ---------------------------------------------------------------- status/registry
    def status(self, server: str = "") -> dict:
        if server:
            spec = self.specs.get(server)
            if not spec:
                return {"server": server, "status": "unknown"}
            live = self._sessions.get(server)
            _, env_error = self._resolved_env(spec)
            profile_error = self.profile_errors.get(server, "")
            return {
                "server": server,
                "name": spec.name,
                "category": spec.category,
                "categories": spec.categories,
                "enabled": spec.enabled and not profile_error,
                "status": (
                    "profile_error" if profile_error else
                    "connected" if live else
                    "missing_env" if env_error else
                    "available" if spec.enabled else "disabled"
                ),
                "error": profile_error or (env_error if not live else ""),
                "tools": len(live.tools) if live else len(self._cached_tools.get(server, [])),
                "priority": spec.priority,
                "tags": spec.tags,
                "examples": spec.examples,
            }
        return {"servers": [self.status(item) for item in self.specs]}

    def tools(self, server: str = "") -> list[dict]:
        if server:
            live = self._sessions.get(server)
            if live:
                return [tool.as_dict() for tool in live.tools]
            return list(self._cached_tools.get(server, []))
        result: list[dict] = []
        for spec_id in self.specs:
            live = self._sessions.get(spec_id)
            if live:
                result.extend(tool.as_dict() for tool in live.tools)
            else:
                result.extend(self._cached_tools.get(spec_id, []))
        return result

    def search(
        self,
        query: str = "",
        category: str = "",
        server: str = "",
        limit: int = 20,
    ) -> dict:
        category = normalize_category(category)
        terms = [term.lower() for term in re.findall(r"[A-Za-z0-9_]+", query or "") if len(term) > 1]
        pool = self.tools(server)
        ranked: list[tuple[int, dict]] = []
        for item in pool:
            category_ok = not category or category in item.get("categories", []) or item.get("category") == category
            if not category_ok:
                continue
            spec = self.specs.get(item.get("server", ""))
            server_words = " ".join(
                [spec.name if spec else "", " ".join(spec.tags) if spec else ""]
            )
            haystack = (
                f"{item.get('tool','')} {item.get('description','')} "
                f"{item.get('category','')} {server_words}"
            ).lower()
            if terms:
                matched = sum(1 for term in terms if term in haystack)
                if matched == 0:
                    continue
            else:
                matched = 0
            score = matched * 5
            name = str(item.get("tool", "")).lower()
            if query and query.lower() == name:
                score += 50
            for term in terms:
                if term in name:
                    score += 10
                if term in str(item.get("category", "")).lower():
                    score += 3
                if term in str(item.get("description", "")).lower():
                    score += 1
            score += self.specs.get(item.get("server", ""), SpecialistSpec("", "", "", "", [], "", "")).priority
            ranked.append((score, item))
        ranked.sort(key=lambda pair: (-pair[0], pair[1].get("qualified_name", "")))
        results = [item for _, item in ranked[: max(1, min(limit, 100))]]
        return {
            "query": query,
            "category": category,
            "count": len(results),
            "tools": results,
            "servers": self.status()["servers"],
        }

    def recommend(self, category: str = "", query: str = "", limit: int = 10) -> dict:
        category = normalize_category(category)
        wanted = CATEGORY_SERVER_ORDER.get(category, [])
        recommendations = []
        for server in wanted:
            spec = self.specs.get(server)
            if not spec:
                continue
            status = self.status(server)
            if not spec.enabled:
                continue
            recommendations.append({
                "server": server,
                "name": spec.name,
                "why": f"{spec.description}",
                "status": status["status"],
                "priority": spec.priority,
                "example_tools": spec.examples,
            })
        # Include search hits by keyword when no category map exists.
        if not wanted and query:
            search = self.search(query=query, limit=limit)
            for item in search["tools"]:
                recommendations.append({
                    "server": item["server"],
                    "name": self.specs[item["server"]].name if item["server"] in self.specs else item["server"],
                    "why": item.get("description", ""),
                    "status": self.status(item["server"])["status"],
                    "example_tools": [item.get("tool", "")],
                })
        # Add category-matching tools from connected/cached registries.
        for item in self.search(category=category, limit=limit)["tools"][:limit]:
            if not any(rec["server"] == item["server"] for rec in recommendations):
                recommendations.append({
                    "server": item["server"],
                    "name": self.specs[item["server"]].name if item["server"] in self.specs else item["server"],
                    "why": item.get("description", ""),
                    "status": self.status(item["server"])["status"],
                    "example_tools": [item.get("tool", "")],
                })
        return {
            "category": category,
            "query": query,
            "recommendations": recommendations[: max(1, min(limit, 50))],
            "note": "Use call_specialist_tool(server=..., tool=..., arguments=...).",
        }

    def call(
        self,
        tool: str,
        arguments: dict[str, Any] | None = None,
        server: str = "",
        timeout_seconds: int = 0,
    ) -> dict:
        value = (tool or "").strip()
        if "::" in value:
            prefix, value = value.split("::", 1)
            server = server or prefix
        if not value:
            return {"ok": False, "error": "tool is required"}
        candidates = []
        for item in self.tools(server or ""):
            if item.get("tool") == value:
                candidates.append(item)
        if server and not candidates:
            self.connect(server)
            candidates = [
                item for item in self.tools(server)
                if item.get("tool") == value
            ]
        if server:
            candidates = [item for item in candidates if item.get("server") == server]
        if not candidates:
            return {
                "ok": False,
                "error": "specialist tool not found",
                "tool": value,
                "server": server,
                "hint": "Use search_specialist_tools to discover a valid tool.",
            }
        unique_servers = {item["server"] for item in candidates}
        if not server and len(unique_servers) > 1:
            return {
                "ok": False,
                "error": "tool name is ambiguous",
                "tool": value,
                "servers": sorted(unique_servers),
                "hint": "Pass server=... or use server::tool.",
            }
        selected = candidates[0]
        server_id = selected["server"]
        cache_key = self._cache_key(server_id, value, arguments or {})
        with self._lock:
            cached = self._result_cache.get(cache_key)
        ttl = self.settings.specialist_cache_ttl_seconds
        if cached and ttl > 0 and time.time() - cached[0] <= ttl:
            return {
                **cached[1],
                "cached": True,
                "cache_age_seconds": round(time.time() - cached[0], 1),
            }
        connected = self.connect(server_id)
        if connected.get("status") != "connected":
            return {"ok": False, "tool": value, "server": server_id, "error": connected.get("error", "not connected")}
        live = self._sessions[server_id]
        spec = live.spec
        timeout = timeout_seconds or spec.call_timeout
        started = time.time()
        try:
            result = live.worker.call(value, arguments or {}, timeout)
        except Exception as exc:
            LOG.warning("specialist call %s::%s failed: %s", server_id, value, exc)
            self._close_session(server_id)
            return {
                "ok": False,
                "server": server_id,
                "tool": value,
                "error": f"{type(exc).__name__}: {str(exc)[:1000]}",
                "duration_ms": int((time.time() - started) * 1000),
            }
        is_error = bool(getattr(result, "is_error", False) or getattr(result, "isError", False))
        texts: list[str] = []
        for item in getattr(result, "content", []) or []:
            text = getattr(item, "text", None)
            if text is not None:
                texts.append(str(text))
            else:
                texts.append(json.dumps(item.model_dump() if hasattr(item, "model_dump") else str(item)))
        output = "\n".join(texts)
        structured = getattr(result, "structured_content", None) or getattr(result, "structuredContent", None)
        result_payload = {
            "ok": not is_error,
            "server": server_id,
            "tool": value,
            "is_error": is_error,
            "content": texts[:50],
            "text": output[:100_000],
            "truncated": len(output) > 100_000,
            "structured_content": structured,
            "duration_ms": int((time.time() - started) * 1000),
        }
        if result_payload["ok"] and len(output) <= 200_000:
            max_entries = self.settings.specialist_cache_max_entries
            if ttl > 0 and max_entries > 0:
                with self._lock:
                    self._result_cache[cache_key] = (time.time(), result_payload)
                    if len(self._result_cache) > max_entries:
                        oldest = sorted(
                            self._result_cache.items(), key=lambda item: item[1][0]
                        )[: len(self._result_cache) - max_entries]
                        for key, _ in oldest:
                            self._result_cache.pop(key, None)
        return result_payload


def static_recommendations(category: str, signals: list[str] | None = None, playbooks: list[dict] | None = None) -> list[dict]:
    """Pure category/playbook routing used by the planner without connecting."""
    category = normalize_category(category)
    servers = CATEGORY_SERVER_ORDER.get(category, CATEGORY_SERVER_ORDER["misc"])
    playbook_tools: list[str] = []
    for playbook in playbooks or []:
        for tool_name in playbook.get("tools", []) or []:
            playbook_tools.append(str(tool_name))
    return [
        {
            "server": server,
            "reason": f"Category match: {category}",
            "playbook_tool_hints": playbook_tools[:10],
        }
        for server in servers
    ]


def _qualified(item: dict[str, Any]) -> str:
    return str(item.get("qualified_name") or f"{item.get('server')}::{item.get('tool')}")


def _step_hints(step: dict[str, Any]) -> tuple[list[str], bool]:
    explicit = [
        str(item)
        for item in (step.get("tools") or [])
        if str(item).strip()
    ]
    tool = str(step.get("tool") or "").strip()
    if tool and tool not in explicit:
        explicit.append(tool)
    if explicit:
        return list(dict.fromkeys(explicit))[:4], True
    hints: list[str] = []
    for command in step.get("commands") or []:
        if isinstance(command, dict):
            shell = str(command.get("shell") or "").strip()
            if shell:
                hints.append(shell.split()[0])
    shell_command = str(step.get("command") or "").strip()
    if shell_command:
        hints.append(shell_command.split()[0])
    return list(dict.fromkeys(hints))[:4], False


def map_playbook_steps(
    playbook: dict[str, Any],
    manager: "SpecialistManager | None" = None,
    *,
    limit: int = 12,
) -> dict[str, Any]:
    """Map ordered playbook steps to specialist tools without calling them.

    The mapping is conservative: it prefers explicit step tools, then the step
    action text, then the category route. Duplicate ``(server, tool)`` pairs are
    marked and skipped. Tool errors are returned per step; mapping continues.
    """
    category = normalize_category(str(playbook.get("category") or "misc"))
    signals = [
        str(item)
        for item in ((playbook.get("when") or {}).get("signals") or [])
    ]
    routes = static_recommendations(
        category,
        signals,
        [playbook],
    )
    steps = [
        step for step in (playbook.get("steps") or playbook.get("phases") or [])
        if isinstance(step, dict)
    ][: max(1, min(limit, 50))]
    seen: dict[str, str] = {}
    mapped: list[dict[str, Any]] = []
    errors: list[dict[str, Any]] = []
    for index, step in enumerate(steps, start=1):
        step_id = str(step.get("id") or f"step-{index}")
        candidates: list[dict[str, Any]] = []
        step_errors: list[dict[str, Any]] = []
        hints, explicit = _step_hints(step)
        if manager is not None:
            for hint in hints:
                try:
                    found = manager.search(
                        query=hint,
                        category=category,
                        limit=3,
                    ).get("tools", [])
                except Exception as exc:  # noqa: BLE001 - mapping must continue
                    step_errors.append(
                        {"hint": hint, "error": f"{type(exc).__name__}: {exc}"}
                    )
                    continue
                for item in found:
                    haystack = (
                        f"{item.get('tool','')} {item.get('description','')}"
                    ).lower()
                    if hint.lower() not in haystack and str(
                        item.get("tool", "")
                    ).lower() not in hint.lower():
                        continue
                    qualified = _qualified(item)
                    if any(candidate["qualified_name"] == qualified for candidate in candidates):
                        continue
                    server = str(item.get("server") or "")
                    status = "unknown"
                    try:
                        status = str(manager.status(server).get("status") or "unknown")
                    except Exception:  # noqa: BLE001 - status is advisory
                        pass
                    candidates.append(
                        {
                            "server": server,
                            "tool": str(item.get("tool") or ""),
                            "qualified_name": qualified,
                            "category": str(item.get("category") or category),
                            "why": f"step hint: {hint}",
                            "status": status,
                            "available": status in {"connected", "ready", "unknown"},
                        }
                    )
        if not candidates:
            for route in routes[:2]:
                candidates.append(
                    {
                        "server": route["server"],
                        "tool": "",
                        "qualified_name": route["server"],
                        "category": category,
                        "why": route["reason"],
                        "status": "unknown",
                        "available": False,
                    }
                )
        for candidate in candidates:
            key = f"{candidate['server']}::{candidate['tool']}"
            if candidate["tool"] and key in seen:
                candidate["duplicate_of"] = seen[key]
                candidate["skip"] = True
            elif candidate["tool"]:
                seen[key] = step_id
        mapped.append(
            {
                "step_id": step_id,
                "order": int(step.get("order") or index),
                "title": str(step.get("title") or ""),
                "action": str(step.get("action") or "")[:500],
                "candidates": candidates,
                "errors": step_errors,
            }
        )
        errors.extend(step_errors)
    return {
        "category": category,
        "steps": mapped,
        "routes": routes,
        "errors": errors,
        "deduped_tools": len(seen),
        "note": "Mapping only. Use execute_mapped_steps(..., dry_run=false) to invoke.",
    }


def execute_mapped_steps(
    mapping: dict[str, Any],
    manager: "SpecialistManager",
    *,
    arguments_by_step: dict[str, dict[str, Any]] | None = None,
    dry_run: bool = True,
    limit: int = 5,
) -> dict[str, Any]:
    """Execute the first usable candidate per step, deduping identical calls.

    Tool exceptions and ``ok=false`` payloads are recorded and do not abort the
    remaining steps. Repeated ``(server, tool, arguments)`` calls are skipped and
    the existing specialist result cache is reused by ``SpecialistManager.call``.
    """
    arguments_by_step = arguments_by_step or {}
    selected: list[dict[str, Any]] = []
    seen: set[str] = set()
    for step in mapping.get("steps") or []:
        step_id = str(step.get("step_id") or "")
        candidate = next(
            (
                item
                for item in step.get("candidates") or []
                if item.get("tool") and not item.get("skip")
            ),
            None,
        )
        if not candidate:
            continue
        arguments = arguments_by_step.get(step_id, {})
        key = "|".join(
            [
                str(candidate.get("server") or ""),
                str(candidate.get("tool") or ""),
                json.dumps(arguments, sort_keys=True, ensure_ascii=False),
            ]
        )
        if key in seen:
            continue
        seen.add(key)
        selected.append({"step_id": step_id, **candidate, "arguments": arguments})
        if len(selected) >= max(1, min(limit, 20)):
            break
    if dry_run:
        return {
            "ok": True,
            "dry_run": True,
            "selected": selected,
            "deduped_calls": len(seen),
            "next": "Call again with dry_run=false to invoke.",
        }
    results: list[dict[str, Any]] = []
    for item in selected:
        try:
            result = manager.call(
                item["qualified_name"],
                arguments=item["arguments"],
                server=item["server"],
            )
        except Exception as exc:  # noqa: BLE001 - keep the remaining steps
            result = {
                "ok": False,
                "server": item["server"],
                "tool": item["tool"],
                "error": f"{type(exc).__name__}: {exc}",
            }
        results.append({"step_id": item["step_id"], "tool": item["qualified_name"], "result": result})
    return {
        "ok": all(entry["result"].get("ok") for entry in results),
        "dry_run": False,
        "results": results,
        "deduped_calls": len(seen),
        "errors": [
            {"step_id": entry["step_id"], "tool": entry["tool"], "error": entry["result"].get("error")}
            for entry in results
            if not entry["result"].get("ok")
        ],
    }
