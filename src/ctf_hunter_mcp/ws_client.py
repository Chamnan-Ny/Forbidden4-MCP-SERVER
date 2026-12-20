"""Minimal synchronous WebSocket probe."""

from __future__ import annotations

import logging
import ssl
import time
from typing import Any

LOG = logging.getLogger(__name__)


def probe(
    url: str,
    messages: list[str] | None = None,
    *,
    headers: dict[str, str] | None = None,
    subprotocols: list[str] | None = None,
    timeout: float = 10.0,
    receive_count: int = 5,
) -> dict[str, Any]:
    from websockets.sync.client import connect

    ssl_context = None
    if url.lower().startswith("wss://"):
        ssl_context = ssl._create_unverified_context()
    transcript: list[dict[str, Any]] = []
    received: list[str] = []
    started = time.time()
    try:
        with connect(
            url,
            additional_headers=headers or None,
            subprotocols=subprotocols or None,
            open_timeout=timeout,
            close_timeout=timeout,
            ssl=ssl_context,
            max_size=4 * 1024 * 1024,
        ) as connection:
            transcript.append({"event": "open", "subprotocol": connection.subprotocol})

            def drain(wait: float) -> None:
                while len(received) < max(1, min(receive_count, 100)):
                    try:
                        reply = connection.recv(timeout=wait)
                    except TimeoutError:
                        break
                    text = reply.decode("utf-8", errors="replace") if isinstance(reply, bytes) else str(reply)
                    received.append(text)
                    transcript.append({"event": "recv", "data": text[:4000]})

            drain(min(0.5, timeout))
            for message in messages or []:
                connection.send(message)
                transcript.append({"event": "send", "data": message[:2000]})
                drain(timeout)
            if not messages:
                drain(timeout)
        return {
            "ok": True,
            "url": url,
            "received": received,
            "transcript": transcript,
            "elapsed": round(time.time() - started, 2),
        }
    except Exception as exc:  # noqa: BLE001
        try:
            from websockets.exceptions import ConnectionClosedOK

            normal_close = isinstance(exc, ConnectionClosedOK)
        except ImportError:
            normal_close = False
        return {
            "ok": normal_close or bool(received),
            "url": url,
            "error": "" if normal_close else f"{type(exc).__name__}: {exc}",
            "received": received,
            "transcript": transcript,
            "elapsed": round(time.time() - started, 2),
        }
