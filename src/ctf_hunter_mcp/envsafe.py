"""Sanitized environment for host-side child processes.

Every host execution path (skill fallback, ``local_oracle``, campaign solver)
used to inherit ``os.environ`` wholesale.  That handed ``CTFD_TOKEN``,
``GITHUB_TOKEN``, ``NEO4J_PASSWORD``, provider API keys, and MCP transport
tokens to code that the model wrote.  This module builds a minimal environment
and refuses anything that looks like a credential unless it was passed
explicitly by the caller.
"""

from __future__ import annotations

import os
import re
from typing import Iterable, Mapping

# Keys that are safe and often required for a child process to start.
SAFE_KEYS = {
    "PATH",
    "HOME",
    "LANG",
    "LANGUAGE",
    "TZ",
    "TMPDIR",
    "TMP",
    "TEMP",
    "TERM",
    "USER",
    "LOGNAME",
    "SHELL",
    "PWD",
    "HOSTNAME",
    "PYTHONUNBUFFERED",
    "PYTHONDONTWRITEBYTECODE",
    "PYTHONIOENCODING",
    "PYTHONHASHSEED",
    "NODE_OPTIONS",
    "GIT_TERMINAL_PROMPT",
}

# Families that are safe even though they carry a prefix. CTF_HUNTER_* is the
# server's own configuration namespace, which skills legitimately read; any
# credential in that namespace still trips SENSITIVE_MARKERS below.
SAFE_PREFIXES = ("LC_", "CTF_HUNTER_")

# Substrings that mark a variable as credential-bearing.
SENSITIVE_MARKERS = (
    "TOKEN",
    "SECRET",
    "PASSWORD",
    "PASSWD",
    "API_KEY",
    "APIKEY",
    "ACCESS_KEY",
    "CREDENTIAL",
    "PRIVATE_KEY",
    "COOKIE",
    "SESSION",
    "AUTH",
    "CTFD",
    "NEO4J",
    "GITHUB",
    "GITLAB",
    "BURP",
    "WEBHOOK",
    "SMTP",
    "AWS_",
    "AZURE",
    "GCP_",
    "OPENAI",
    "ANTHROPIC",
    "GOOGLE_",
    "BING_",
    "MAPILLARY",
    "VLM_",
    "OLLAMA",
)

_ENV_NAME = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")


def is_sensitive(key: str) -> bool:
    upper = (key or "").upper()
    return any(marker in upper for marker in SENSITIVE_MARKERS)


def is_safe(key: str) -> bool:
    if not _ENV_NAME.match(key or ""):
        return False
    if is_sensitive(key):
        return False
    if key in SAFE_KEYS:
        return True
    return any(key.startswith(prefix) for prefix in SAFE_PREFIXES)


def child_env(
    extra: Mapping[str, str] | None = None,
    *,
    source: Mapping[str, str] | None = None,
    keep: Iterable[str] = (),
) -> dict[str, str]:
    """Return a minimal environment for a child process.

    ``extra`` is trusted caller-supplied configuration and is merged as-is
    (after validation of the variable names).  ``keep`` lists additional host
    variables the caller deliberately wants to forward; those are still checked
    against :func:`is_sensitive` so an accidental ``keep=["AWS_SECRET_ACCESS_KEY"]``
    cannot leak.
    """
    origin = source if source is not None else os.environ
    env: dict[str, str] = {key: value for key, value in origin.items() if is_safe(key)}

    for key in keep:
        if not _ENV_NAME.match(key or ""):
            continue
        if is_sensitive(key):
            continue
        if key in origin:
            env[key] = origin[key]

    for key, value in (extra or {}).items():
        if _ENV_NAME.match(str(key)):
            env[str(key)] = str(value)
    return env


def scrubbed(source: Mapping[str, str] | None = None) -> dict[str, str]:
    """Return a copy of an environment with sensitive values replaced."""
    origin = source if source is not None else os.environ
    return {
        key: ("<redacted>" if is_sensitive(key) else value)
        for key, value in origin.items()
    }
