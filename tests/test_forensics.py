from __future__ import annotations

import base64
import hashlib
import marshal
import random
import zlib
from pathlib import Path

import pytest

from ctf_hunter_mcp import forensics


def _b32(data: bytes) -> str:
    return base64.b32encode(data).decode().rstrip("=").lower()


def _xor(data: bytes, key: bytes, nonce: bytes = b"", counter_bytes: int = 4) -> bytes:
    return forensics._xor_keystream(
        data, key, mode="sha256_counter", counter_bytes=counter_bytes, nonce=nonce
    )


def test_decode_dns_labels_reassembles_out_of_order_chunks():
    chunks = [b"A" * 28, b"B" * 28, b"C" * 28]
    secret = b"".join(chunks)
    names = [
        f"h-{_b32(b'12345678')}.exfil.test",
        f"002-{_b32(chunks[2])}.exfil.test",
        f"000-{_b32(chunks[0])}.exfil.test",
        f"001-{_b32(chunks[1])}.exfil.test",
        f"e-{len(chunks):03x}-{zlib.crc32(secret) & 0xffffffff:08x}.exfil.test",
    ]
    result = forensics.decode_dns_labels(names)
    assert result["suffix"] == "exfil.test"
    assert result["chunks"] == 3
    assert result["encoding"] == "base32"
    assert result["ciphertext_len"] == len(secret)
    assert bytes.fromhex(result["ciphertext_hex"]) == secret
    assert result["header"]["hex"] == b"12345678".hex()
    assert result["footer"]["count"] == 3
    assert result["count_ok"] is True
    assert result["crc32_ok"] is True


def test_decode_dns_labels_deduplicates_retransmits():
    chunk = b"X" * 28
    names = [
        f"000-{_b32(chunk)}.x.test",
        f"000-{_b32(chunk)}.x.test",  # retransmit
        f"e-001-{zlib.crc32(chunk) & 0xffffffff:08x}.x.test",
    ]
    result = forensics.decode_dns_labels(names)
    assert result["chunks"] == 1
    assert bytes.fromhex(result["ciphertext_hex"]) == chunk


def test_summarize_dns_clusters_detects_indexed_base32():
    names = [
        f"{index:03x}-{_b32(bytes([index]) * 28)}.196b659c.k7.example.net"
        for index in range(8)
    ]
    queries = [{"ts": float(index), "src": "10.0.0.2", "name": name} for index, name in enumerate(names)]
    clusters = forensics.summarize_dns_clusters(queries, min_labels=5)
    assert clusters
    top = clusters[0]
    assert top["suffix"] == "196b659c.k7.example.net"
    assert top["count"] == 8
    assert top["indexed"] == 8
    assert top["alphabets"].get("base32") == 8


def test_recover_prng_seed_from_nonce_label():
    rng = random.Random(1795884432381)
    salt = rng.randbytes(16)
    nonce = rng.randbytes(8)
    result = forensics.recover_prng_seed(
        f"h-{_b32(nonce)}",
        center_ms=1795884432381,
        window_ms=0,
        draws=["randbytes:16", "randbytes:8"],
        target_index=1,
    )
    assert result["match"]["seed"] == 1795884432381
    assert result["match"]["draws_hex"] == [salt.hex(), nonce.hex()]


def test_kdf_search_finds_sha256_counter_key_with_nonce():
    key = hashlib.sha256(b"alpha" + b"beta").digest()
    nonce = b"nonce123"
    plaintext = b"PK\x03\x04hello"
    ciphertext = _xor(plaintext, key, nonce=nonce)
    result = forensics.kdf_search(
        ["text:alpha", "text:beta"],
        ciphertext=ciphertext,
        nonce=nonce,
        verifier={"type": "magic", "value": "504b0304"},
    )
    assert result["match"]
    assert bytes.fromhex(result["match"]["data_hex"]) == plaintext
    assert result["match"]["recipe"]["hash"] == "sha256"
    assert result["match"]["recipe"]["mode"] == "xor_sha256_counter"


def test_palette_sampler_reads_explicit_points(tmp_path):
    Image = pytest.importorskip("PIL.Image")
    image = Image.new("RGB", (4, 1))
    colors = [(255, 0, 0), (0, 255, 0), (0, 0, 255), (255, 255, 0)]
    for index, color in enumerate(colors):
        image.putpixel((index, 0), color)
    path = tmp_path / "palette.png"
    image.save(path)
    result = forensics.stego_palette_sampler(
        path,
        colors=colors,
        points=[[0, 0], [1, 0], [2, 0], [3, 0]],
        neighborhood=1,
        mode="nearest",
        bits_per_pick=2,
    )
    assert result["bits"] == 8
    assert result["bytes_hex"] == "1b"
    assert result["class_histogram"] == {"0": 1, "1": 1, "2": 1, "3": 1}


def _build_loader_pyc(tmp_path: Path) -> Path:
    (tmp_path / "run.bat").write_bytes(b"run-bat")
    (tmp_path / "README.txt").write_bytes(b"readme")
    key = hashlib.sha256(b"run-batreadme").digest()

    stage = compile("value = 7\nx = '" + "A" * 500 + "'\n", "<stage>", "exec")
    stage_marshal = marshal.dumps(stage)
    blob = _xor(zlib.compress(stage_marshal), key)

    loader = compile("blob = None\n", "<loader>", "exec")
    loader = loader.replace(co_consts=(blob,))
    pyc = tmp_path / "loader.pyc"
    import importlib.util

    pyc.write_bytes(importlib.util.MAGIC_NUMBER + b"\x00" * 12 + marshal.dumps(loader))
    return pyc


def test_unpack_python_loader_recovers_stage(tmp_path):
    pyc = _build_loader_pyc(tmp_path)
    result = forensics._unpack_python_loader_inprocess(
        pyc, out_dir=tmp_path / "out", use_docker=False
    )
    assert result["stage_count"] >= 2
    recipes = [stage["recipe"] for stage in result["stages"]]
    assert any("sha256" in recipe and "zlib" in recipe for recipe in recipes)
    assert any("value" in stage["names"] for stage in result["stages"])


def test_unpack_python_loader_worker_survives_and_returns_json(tmp_path):
    pyc = _build_loader_pyc(tmp_path)
    result = forensics.unpack_python_loader(pyc, out_dir=tmp_path / "out2", use_docker=False)
    assert result["stage_count"] >= 2
    assert result["python_version"]
