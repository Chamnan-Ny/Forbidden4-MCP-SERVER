"""Minimal Ethereum JSON-RPC helpers for blockchain challenges."""

from __future__ import annotations

import logging
from typing import Any

import requests
import urllib3

LOG = logging.getLogger(__name__)
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


def rpc(url: str, method: str, params: list[Any] | None = None, timeout: float = 20.0) -> dict[str, Any]:
    payload = {"jsonrpc": "2.0", "id": 1, "method": method, "params": params or []}
    response = requests.post(url, json=payload, timeout=timeout, verify=False)
    response.raise_for_status()
    data = response.json()
    return {
        "ok": "error" not in data,
        "method": method,
        "result": data.get("result"),
        "error": data.get("error"),
        "status": response.status_code,
    }


def info(url: str, timeout: float = 20.0) -> dict[str, Any]:
    calls = {
        "chain_id": ("eth_chainId", []),
        "block_number": ("eth_blockNumber", []),
        "client": ("web3_clientVersion", []),
        "gas_price": ("eth_gasPrice", []),
        "accounts": ("eth_accounts", []),
    }
    results = {}
    for key, (method, params) in calls.items():
        try:
            results[key] = rpc(url, method, params, timeout)
        except Exception as exc:  # noqa: BLE001
            results[key] = {"ok": False, "error": str(exc)}
    return {
        "ok": any(item.get("ok") for item in results.values()),
        "url": url,
        "chain_id": (results.get("chain_id") or {}).get("result"),
        "block_number": (results.get("block_number") or {}).get("result"),
        "client": (results.get("client") or {}).get("result"),
        "gas_price": (results.get("gas_price") or {}).get("result"),
        "accounts": (results.get("accounts") or {}).get("result"),
        "calls": results,
    }


def _word_to_int(word: str) -> int:
    return int(word or "0", 16)


def _describe_word(word: str) -> dict[str, Any]:
    value = _word_to_int(word)
    out: dict[str, Any] = {"word": word, "uint": value, "hex": hex(value)}
    if 0 < value < 2**160:
        out["address"] = "0x" + word[-40:]
    return out


def decode_calldata(data: str) -> dict[str, Any]:
    clean = (data or "").removeprefix("0x")
    if len(clean) < 8:
        raise ValueError("calldata is too short")
    selector = clean[:8]
    body = clean[8:]
    words = [body[index:index + 64] for index in range(0, len(body), 64) if len(body[index:index + 64]) == 64]
    return {
        "selector": "0x" + selector,
        "words": [_describe_word(word) for word in words],
        "bytes": len(clean) // 2,
    }


def contract_summary(
    url: str,
    address: str,
    *,
    data: str = "",
    slots: list[int] | None = None,
    block: str = "latest",
    timeout: float = 20.0,
) -> dict[str, Any]:
    address = address if address.startswith("0x") else "0x" + address
    code = rpc(url, "eth_getCode", [address, block], timeout)
    balance = rpc(url, "eth_getBalance", [address, block], timeout)
    call = None
    if data:
        call = rpc(url, "eth_call", [{"to": address, "data": data}, block], timeout)
    storage = {}
    for slot in slots or []:
        key = hex(int(slot))
        storage[key] = rpc(url, "eth_getStorageAt", [address, key, block], timeout)
    return {
        "ok": True,
        "url": url,
        "address": address,
        "code": code.get("result"),
        "is_contract": bool(code.get("result") and code.get("result") != "0x"),
        "balance_wei": balance.get("result"),
        "call": call,
        "storage": storage,
        "calldata": decode_calldata(data) if data else None,
    }
