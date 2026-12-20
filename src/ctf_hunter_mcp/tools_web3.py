"""MCP tools for Ethereum JSON-RPC and calldata inspection."""

from __future__ import annotations

import logging
from typing import Any

from . import web3
from .app import mcp

LOG = logging.getLogger(__name__)


@mcp.tool()
def web3_rpc(
    url: str,
    method: str,
    params: list[Any] | None = None,
    timeout: float = 20.0,
) -> dict[str, Any]:
    """Send one Ethereum JSON-RPC request.

    Examples: ``eth_chainId``, ``eth_blockNumber``, ``eth_getBalance`` with
    ``["0xaddress","latest"]``, ``eth_getCode``, ``eth_call``, ``eth_getStorageAt``.
    """
    try:
        return web3.rpc(url, method, params, timeout)
    except Exception as exc:
        LOG.exception("web3_rpc failed")
        return {"ok": False, "error": {"code": "web3_rpc_failed", "message": f"{type(exc).__name__}: {exc}"}}


@mcp.tool()
def web3_info(url: str, timeout: float = 20.0) -> dict[str, Any]:
    """Read chain ID, block number, client, gas price, and unlocked accounts."""
    try:
        return web3.info(url, timeout)
    except Exception as exc:
        LOG.exception("web3_info failed")
        return {"ok": False, "error": {"code": "web3_info_failed", "message": f"{type(exc).__name__}: {exc}"}}


@mcp.tool()
def web3_contract(
    url: str,
    address: str,
    data: str = "",
    slots: str = "",
    block: str = "latest",
    timeout: float = 20.0,
) -> dict[str, Any]:
    """Inspect a contract: code, balance, optional eth_call, and storage slots.

    ``slots`` is a comma-separated list of slot indexes (for example
    ``0,1,2``). ``data`` is hex calldata; the selector and 32-byte words are
    decoded alongside the raw call result.
    """
    try:
        parsed_slots = [int(item.strip(), 0) for item in slots.split(",") if item.strip()]
        return web3.contract_summary(
            url,
            address,
            data=data,
            slots=parsed_slots,
            block=block,
            timeout=timeout,
        )
    except Exception as exc:
        LOG.exception("web3_contract failed")
        return {"ok": False, "error": {"code": "web3_contract_failed", "message": f"{type(exc).__name__}: {exc}"}}


@mcp.tool()
def web3_decode_calldata(data: str) -> dict[str, Any]:
    """Split calldata into a 4-byte selector and 32-byte argument words."""
    try:
        return {"ok": True, **web3.decode_calldata(data)}
    except Exception as exc:
        LOG.exception("web3_decode_calldata failed")
        return {"ok": False, "error": {"code": "web3_decode_calldata_failed", "message": f"{type(exc).__name__}: {exc}"}}
