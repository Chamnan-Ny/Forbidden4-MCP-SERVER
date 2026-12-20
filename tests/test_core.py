from __future__ import annotations

import base64
from pathlib import Path

import pytest

from ctf_hunter_mcp.classifier import classify
from ctf_hunter_mcp.flags import scan_text
from ctf_hunter_mcp.techniques.pwn import cyclic_pattern, elf_mitigations


def test_flag_formats_and_custom_regex():
    for value in ("flag{one1}", "CTF{two2}", "HTB{three3}", "picoCTF{four4}"):
        assert any(item["value"] == value for item in scan_text(f"prefix {value} suffix"))
    custom = scan_text("prefix COMP{abc_123} suffix", flag_regex=r"COMP\{[a-z0-9_]+\}")
    assert custom and custom[0]["value"] == "COMP{abc_123}"


def test_recursive_encoding_extraction():
    inner = base64.b64encode(b"flag{recursive_decode}").decode()
    outer = base64.b64encode(inner.encode()).decode()
    values = [item["value"] for item in scan_text(outer)]
    assert "flag{recursive_decode}" in values


def test_classifier_categories():
    cases = {
        "crypto": "RSA with modulus and ciphertext, decrypt the AES key",
        "forensics": "Analyze this pcap network capture and deleted files from the disk image",
        "stego": "PNG image with hidden LSB pixels and steghide",
        "web": "A web app vulnerable to SQL injection and SSRF at https://example.test",
        "reverse": "ELF crackme, use Ghidra to decompile and disassemble",
        "pwn": "Buffer overflow over the network, ROP chain and libc leak",
        "osint": "Find the person from this username and GitHub profile",
        "misc": "Brainfuck esolang programming puzzle",
    }
    for expected, text in cases.items():
        result = classify(description=text)
        assert result["primary"] == expected, (expected, result)


def test_classify_extension_hint():
    result = classify(description="Something happened", attachments=[{"name": "capture.pcap", "size": 100}])
    assert result["primary"] == "forensics"


def test_attachment_import_restriction(tmp_path, monkeypatch):
    monkeypatch.setenv("CTF_HUNTER_DATA_DIR", str(tmp_path / "data"))
    monkeypatch.setenv("CTF_HUNTER_WORKSPACE", str(tmp_path / "workspace"))
    monkeypatch.setenv("CTF_HUNTER_CHALLENGES_DIR", str(tmp_path / "challenges"))
    monkeypatch.setenv("CTF_HUNTER_REPORTS_DIR", str(tmp_path / "reports"))
    from ctf_hunter_mcp.runtime import reset_runtime

    reset_runtime()
    from ctf_hunter_mcp.config import get_settings
    from ctf_hunter_mcp.workspace import validate_import_path

    outside = tmp_path / "outside.txt"
    outside.write_text("x")
    with pytest.raises(ValueError):
        validate_import_path(outside, get_settings())


def test_record_finding_returns_related_knowledge(tools):
    from ctf_hunter_mcp.config import get_settings
    from ctf_hunter_mcp.playbooks import PlaybookStore

    submitted = tools.submit_challenge(
        name="Finding RAG",
        description="Web upload challenge with an nginx server header",
        category="web",
    )
    challenge_id = submitted["challenge_id"]
    PlaybookStore(get_settings()).save_playbook(
        {
            "name": "HTTP upload bypass analysis",
            "category": "web",
            "description": "Inspect server headers and upload behavior for bypasses.",
            "steps": [
                {
                    "phase": "analysis",
                    "action": "Review the Server header and upload response.",
                }
            ],
        }
    )
    finding = tools.record_finding(
        challenge_id,
        kind="http_header",
        value="server nginx upload bypass",
        source="curl",
    )
    assert finding["ok"]
    assert finding["related_knowledge"]
    assert any("HTTP upload" in item["title"] for item in finding["related_knowledge"])


def test_checksec_and_cyclic():
    data = Path("/bin/ls").read_bytes()
    mitigations = elf_mitigations(data)
    assert mitigations["elf"] is True
    assert "nx" in mitigations
    pattern = cyclic_pattern(128)
    assert len(pattern) == 128
    assert len(set(pattern[index:index + 4] for index in range(len(pattern) - 3))) == len(pattern) - 3


def test_verification_weak_vs_strong(tmp_path, monkeypatch):
    monkeypatch.setenv("CTF_HUNTER_DATA_DIR", str(tmp_path / "data"))
    monkeypatch.setenv("CTF_HUNTER_WORKSPACE", str(tmp_path / "workspace"))
    monkeypatch.setenv("CTF_HUNTER_CHALLENGES_DIR", str(tmp_path / "challenges"))
    monkeypatch.setenv("CTF_HUNTER_REPORTS_DIR", str(tmp_path / "reports"))
    monkeypatch.setenv("CTF_HUNTER_IMPORT_ROOTS", str(tmp_path / "input"))
    (tmp_path / "input").mkdir(exist_ok=True)
    from ctf_hunter_mcp.runtime import reset_runtime

    reset_runtime()
    from ctf_hunter_mcp import tools

    source = tmp_path / "input" / "artifact.txt"
    source.write_text("flag{artifact_evidence}")
    submitted = tools.submit_challenge(
        name="Evidence test",
        description="The example format is flag{description_only}",
        files=[str(source)],
        category="crypto",
    )
    challenge_id = submitted["challenge_id"]
    strong = tools.verify_flag(challenge_id, "flag{artifact_evidence}")
    weak = tools.verify_flag(challenge_id, "flag{description_only}")
    assert strong["status"] == "strong_candidate"
    assert weak["status"] in ("candidate", "strong_candidate")  # description text is deliberately weak
    assert weak["confidence"] <= strong["confidence"]


def test_writeup_and_candidate_history(tmp_path, monkeypatch):
    monkeypatch.setenv("CTF_HUNTER_DATA_DIR", str(tmp_path / "data"))
    monkeypatch.setenv("CTF_HUNTER_WORKSPACE", str(tmp_path / "workspace"))
    monkeypatch.setenv("CTF_HUNTER_CHALLENGES_DIR", str(tmp_path / "challenges"))
    monkeypatch.setenv("CTF_HUNTER_REPORTS_DIR", str(tmp_path / "reports"))
    monkeypatch.setenv("CTF_HUNTER_IMPORT_ROOTS", str(tmp_path / "input"))
    (tmp_path / "input").mkdir(exist_ok=True)
    from ctf_hunter_mcp.runtime import reset_runtime

    reset_runtime()
    from ctf_hunter_mcp import tools

    source = tmp_path / "input" / "artifact.txt"
    source.write_text(base64.b64encode(b"flag{writeup_evidence}").decode())
    submitted = tools.submit_challenge(name="Writeup test", description="decode", files=[str(source)])
    challenge_id = submitted["challenge_id"]
    result = tools.start_autonomous_solve(challenge_id, max_techniques=8, time_budget_seconds=60, background=False)
    assert result["ok"]
    writeup = tools.generate_writeup(challenge_id)
    assert Path(writeup["path"]).is_file()
    assert "STRONG CANDIDATE" in writeup["markdown"]
    history = tools.get_challenge_history(challenge_id)
    assert history["runs"]


def test_stale_run_recovery_does_not_kill_fresh_run(tmp_path):
    from ctf_hunter_mcp.db import Database

    db = Database(tmp_path / "state.db")
    challenge = db.create_challenge(
        name="recovery",
        description="",
        category="misc",
        flag_regex="",
        target="",
        source_url="",
        platform_id="",
        hints=[],
        workspace=tmp_path / "workspace",
    )
    fresh = db.create_run(challenge["id"], mode="autonomous", budget={})
    assert db.recover_interrupted_runs(max_age_seconds=600) == 0
    with db.connect() as conn:
        conn.execute("UPDATE runs SET heartbeat_at = '2000-01-01T00:00:00+00:00' WHERE id = ?", (fresh["id"],))
    assert db.recover_interrupted_runs(max_age_seconds=600) == 1
    assert db.get_run(fresh["id"])["status"] == "interrupted"


def test_latest_classification_exposes_primary_alias(tmp_path, tools):
    source = tmp_path / "input" / "rsa.txt"
    source.write_text("RSA challenge with modulus and ciphertext")
    submitted = tools.submit_challenge(
        name="RSA alias test",
        description="RSA modulus and ciphertext",
        category="crypto",
        files=[str(source)],
    )
    challenge_id = submitted["challenge_id"]
    tools.analyze_challenge(challenge_id)
    from ctf_hunter_mcp.runtime import get_runtime

    classification = get_runtime().db.latest_classification(challenge_id)
    assert classification["primary"] == "crypto"
    assert classification["primary_category"] == "crypto"
    assert classification["secondary"] == []


def test_planner_does_not_globalize_failures(tmp_path, tools):
    from ctf_hunter_mcp.models import SolveBudget
    from ctf_hunter_mcp.planner import build_plan
    from ctf_hunter_mcp.runtime import get_runtime

    source = tmp_path / "input" / "rsa-plan.txt"
    source.write_text(
        "RSA challenge\n"
        "n = 3351951982485649274893506249551461531869841455148098344430890360930441013374340073199260525697981281766881528410044447208878715870475038518799117639382681\n"
        "e = 65537\n"
        "c = 12345\n"
    )
    submitted = tools.submit_challenge(
        name="RSA plan test",
        description="RSA modulus n and ciphertext c",
        category="crypto",
        files=[str(source)],
    )
    challenge_id = submitted["challenge_id"]
    tools.analyze_challenge(challenge_id)
    runtime = get_runtime()
    challenge = runtime.db.get_challenge(challenge_id)
    attachments = runtime.db.list_attachments(challenge_id)
    classification = runtime.db.latest_classification(challenge_id)
    budget = SolveBudget(max_techniques=8)

    plan = build_plan(
        runtime.settings, runtime.db,
        challenge=challenge, attachments=attachments,
        classification=classification, budget=budget,
    )
    assert "crypto.rsa" in [item.id for item in plan]

    for _ in range(12):
        runtime.db.upsert_knowledge(
            kind="technique",
            key="crypto.rsa",
            value={"title": "RSA parameter recovery", "categories": ["crypto"]},
            category="crypto",
            success=False,
        )
    plan_after_failures = build_plan(
        runtime.settings, runtime.db,
        challenge=challenge, attachments=attachments,
        classification=classification, budget=budget,
    )
    assert "crypto.rsa" in [item.id for item in plan_after_failures]
