"""AES known-plaintext seed oracle technique and signal-aware planner ranking."""

from __future__ import annotations

import hashlib
import io
import zipfile
from pathlib import Path

from ctf_hunter_mcp.config import Settings
from ctf_hunter_mcp.db import Database
from ctf_hunter_mcp.models import SolveBudget
from ctf_hunter_mcp.planner import build_plan
from ctf_hunter_mcp.techniques.base import TechniqueContext
from ctf_hunter_mcp.techniques.crypto import crypto_aes_seed_oracle


def _aes_ecb_encrypt(key: bytes, data: bytes) -> bytes:
    from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

    encryptor = Cipher(algorithms.AES(key), modes.ECB()).encryptor()
    return encryptor.update(data) + encryptor.finalize()


def _test_context(tmp_path: Path, *, seed: int = 4242):
    settings = Settings(
        workspace=tmp_path / "workspace",
        challenges_dir=tmp_path / "challenges",
        reports_dir=tmp_path / "reports",
        knowledge_dir=tmp_path / "knowledge",
        data_dir=tmp_path / "data",
        cache_dir=tmp_path / "cache",
        skill_sandbox=False,
        skill_host_fallback=True,
    )
    workspace = tmp_path / "workspace"
    att_dir = workspace / "attachments"
    att_dir.mkdir(parents=True)
    key = hashlib.sha256(str(seed).encode()).digest()[:16]
    oracle_line = f"AES(TESTTESTTESTTEST)={_aes_ecb_encrypt(key, b'TESTTESTTESTTEST').hex()}\n"
    flag = b"flag{aes_seed_oracle_test_ok}"
    pad = 16 - (len(flag) % 16)
    ciphertext = _aes_ecb_encrypt(key, flag + bytes([pad]) * pad)
    archive_buf = io.BytesIO()
    with zipfile.ZipFile(archive_buf, "w") as archive:
        archive.writestr("logged/debug.log", oracle_line)
        archive.writestr("logged/flag.enc", ciphertext)
    (att_dir / "logged.zip").write_bytes(archive_buf.getvalue())
    db = Database(settings.db_path)
    challenge = db.create_challenge(
        name="AES seed oracle fixture",
        description="logged.zip contains debug.log with AES(TESTTESTTESTTEST)=... and flag.enc",
        category="forensics",
        flag_regex=r"flag\{[^}]+\}",
        target="",
        source_url="",
        platform_id="",
        hints=[],
        workspace=workspace,
        challenge_id="ch-aes-seed",
    )
    attachments = [{
        "name": "logged.zip",
        "stored_path": "attachments/logged.zip",
        "sha256": hashlib.sha256(archive_buf.getvalue()).hexdigest(),
        "size": len(archive_buf.getvalue()),
        "kind": "archive",
    }]
    return settings, db, challenge, attachments


def test_crypto_aes_seed_oracle_solves_nested_known_plaintext(tmp_path):
    settings, db, challenge, attachments = _test_context(tmp_path, seed=4242)
    context = TechniqueContext(
        settings=settings,
        db=db,
        challenge=challenge,
        attachments=attachments,
        classification={"primary": "forensics", "secondary": ["crypto"]},
        run_id="run-aes-seed",
        budget={},
    )
    result = crypto_aes_seed_oracle(context)
    assert result.status == "ok", result.error
    assert any(
        item["value"] == "flag{aes_seed_oracle_test_ok}" for item in result.candidates
    ), result.candidates
    assert "seed=4242" in result.summary
    import json

    payload = json.loads(result.output)
    assert payload["seed"] == 4242


def test_planner_signal_boosts_rsa_and_aes_techniques_from_attachment_text(tmp_path):
    settings, db, challenge, attachments = _test_context(tmp_path, seed=4242)
    attachments[0]["kind"] = "text"
    plan = build_plan(
        settings,
        db,
        challenge=challenge,
        attachments=attachments,
        classification={"primary": "misc", "secondary": ["crypto", "forensics"], "signals": []},
        budget=SolveBudget(max_techniques=12, allow_execution=True),
    )
    ids = [item.id for item in plan]
    assert "crypto.aes_seed_oracle" in ids
    # A plain outputs.txt with RSA parameters must surface crypto.rsa early.
    rsa_file = tmp_path / "workspace" / "attachments" / "outputs.txt"
    rsa_file.write_text(
        "n = 90199151125424137780837485736084896855457912399675090245963131828276882451653\n"
        "e = 65537\n"
        "c = 64330646777391885516859901310914306114058621453010514340901737064715191800391\n",
        encoding="utf-8",
    )
    rsa_plan = build_plan(
        settings,
        db,
        challenge={**challenge, "description": "recover the sealed note"},
        attachments=[{
            "name": "outputs.txt",
            "stored_path": "attachments/outputs.txt",
            "sha256": "x",
            "size": rsa_file.stat().st_size,
            "kind": "text",
        }],
        classification={"primary": "misc", "secondary": ["crypto"], "signals": []},
        budget=SolveBudget(max_techniques=10, allow_execution=True),
    )
    assert "crypto.rsa" in [item.id for item in rsa_plan]
