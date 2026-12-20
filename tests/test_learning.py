"""Tests for automatic knowledge capture after a verified solve."""

from __future__ import annotations

from ctf_hunter_mcp.config import Settings
from ctf_hunter_mcp.db import Database
from ctf_hunter_mcp.learning import learn_from_solve
from ctf_hunter_mcp.playbooks import PlaybookStore


def settings(tmp_path):
    return Settings(
        workspace=tmp_path,
        challenges_dir=tmp_path / "challenges",
        reports_dir=tmp_path / "reports",
        knowledge_dir=tmp_path / "knowledge",
        data_dir=tmp_path / "data",
        cache_dir=tmp_path / "cache",
    )


def test_learn_from_verified_solve_is_flag_free_and_stable(tmp_path):
    config = settings(tmp_path)
    store = PlaybookStore(config)
    db = Database(config.db_path)
    workspace = tmp_path / "challenge"
    workspace.mkdir()
    challenge = db.create_challenge(
        name="RSA practice",
        description="Two RSA moduli share a prime. Recover the plaintext.",
        category="crypto",
        flag_regex="FLAG\\{[^}]+\\}",
        target="",
        source_url="https://example.test/challenges/rsa",
        platform_id="1",
        hints=["common modulus"],
        workspace=workspace,
    )
    run = db.create_run(challenge["id"], mode="sync", budget={})
    step_id = db.add_step(
        run["id"], challenge["id"], "crypto.rsa", title="RSA parameter recovery"
    )
    db.finish_step(
        step_id,
        status="ok",
        result={"summary": "Recovered factors and decrypted the plaintext."},
        summary="Recovered factors and decrypted the plaintext.",
    )

    result = learn_from_solve(
        store,
        db,
        challenge["id"],
        run_id=run["id"],
        evidence="Platform accepted the flag.",
    )
    assert result["ok"]
    assert result["knowledge_confirmed"]
    assert result["created"]
    assert result["technique_ids"]

    playbook = store.get_playbook(result["created"][0])
    assert playbook is not None
    assert playbook["technique_id"] == result["technique_ids"][0]
    assert playbook["validation_status"] == "partially_verified"
    assert playbook["source"]["challenge_id"] == challenge["id"]
    assert playbook["source_urls"] == ["https://example.test/challenges/rsa"]
    serialized = str(playbook)
    assert "FLAG{" not in serialized

    again = learn_from_solve(
        store,
        db,
        challenge["id"],
        run_id=run["id"],
        evidence="Platform accepted the flag.",
    )
    assert again["updated"]
    assert again["technique_ids"] == result["technique_ids"]
    assert again["created"] == []
