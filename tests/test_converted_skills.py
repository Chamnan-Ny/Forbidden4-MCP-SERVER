from __future__ import annotations

import base64
import importlib.util
import struct
import sys
from pathlib import Path

from ctf_hunter_mcp.config import Settings
from ctf_hunter_mcp.db import Database
from ctf_hunter_mcp.skills import SkillStore, parse_skill, run_skill
from ctf_hunter_mcp.techniques.base import TechniqueContext

PROJECT = Path(__file__).resolve().parents[1]


def _settings(tmp_path: Path) -> Settings:
    return Settings(
        workspace=tmp_path / "workspace",
        skills_dir=PROJECT / "skills",
        challenges_dir=tmp_path / "challenges",
        reports_dir=tmp_path / "reports",
        knowledge_dir=tmp_path / "knowledge",
        data_dir=tmp_path / "data",
        cache_dir=tmp_path / "cache",
        technique_timeout_seconds=30,
    )


def _context(tmp_path: Path, attachment: Path, category: str):
    settings = _settings(tmp_path)
    db = Database(settings.db_path)
    challenge = db.create_challenge(
        name="Converted skill test",
        description="Converted skill fixture",
        category=category,
        flag_regex=r"flag\{[^}]+\}",
        target="",
        source_url="",
        platform_id="",
        hints=[],
        workspace=tmp_path / "workspace",
        challenge_id=f"ch-converted-{category}",
    )
    return TechniqueContext(
        settings=settings,
        db=db,
        challenge=challenge,
        attachments=[{"name": attachment.name, "stored_path": str(attachment)}],
        classification={"primary": category},
        run_id="run-converted",
        budget={"allow_execution": True},
    )


def test_converted_base32_reverse_skill(tmp_path):
    flag = "flag{converted_base32}"
    encoded = base64.b32encode(flag.encode()).decode()[::-1]
    attachment = tmp_path / "ticket.txt"
    attachment.write_text(f"boarding pass {encoded}\n", encoding="utf-8")
    skill = parse_skill(PROJECT / "skills" / "crypto" / "base32-reverse-decode.md")
    assert skill is not None
    result = run_skill(skill, _context(tmp_path, attachment, "crypto"))
    assert result.status == "ok"
    assert flag in [item["value"] for item in result.candidates]


def _icmp_pcap(flag: str) -> bytes:
    payload = flag.encode()
    eth = b"\x00\x11\x22\x33\x44\x55" + b"\x66\x77\x88\x99\xaa\xbb" + b"\x08\x00"
    src = b"\x0a\x00\x00\x02"
    dst = b"\x0a\x00\x00\x03"
    icmp = struct.pack("!BBHHH", 8, 0, 0, 1, 1) + payload
    ip_len = 20 + len(icmp)
    ip = struct.pack(
        "!BBHHHBBH4s4s", 0x45, 0, ip_len, 1, 0x4000, 64, 1, 0, src, dst
    )
    packet = eth + ip + icmp
    return (
        struct.pack("<IHHIIII", 0xA1B2C3D4, 2, 4, 0, 0, 65535, 1)
        + struct.pack("<IIII", 0, 0, len(packet), len(packet))
        + packet
    )


def test_converted_icmp_skill(tmp_path):
    flag = "flag{converted_icmp}"
    attachment = tmp_path / "icmp.pcap"
    attachment.write_bytes(_icmp_pcap(flag))
    skill = parse_skill(PROJECT / "skills" / "stego" / "icmp-covert-channel.md")
    assert skill is not None
    result = run_skill(skill, _context(tmp_path, attachment, "stego"))
    assert result.status == "ok"
    assert flag in [item["value"] for item in result.candidates]


def test_converted_journald_skill(tmp_path):
    flag = "flag{converted_journald}"
    attachment = tmp_path / "system.log"
    attachment.write_text(f"Jan 01 00:00:00 host sshd[1]: login {flag}\n")
    skill = parse_skill(PROJECT / "skills" / "forensics" / "journald-log-triage.md")
    assert skill is not None
    result = run_skill(skill, _context(tmp_path, attachment, "forensics"))
    assert result.status == "ok"
    assert flag in [item["value"] for item in result.candidates]


def test_converter_marks_drafts_untrusted():
    spec = importlib.util.spec_from_file_location(
        "convert_playbooks_to_skills",
        PROJECT / "scripts" / "convert_playbooks_to_skills.py",
    )
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules["convert_playbooks_to_skills"] = module
    spec.loader.exec_module(module)

    playbook = {
        "name": "Test technique",
        "description": "A test technique.",
        "category": "crypto",
        "playbook_type": "technique",
        "technique_id": "TECH-TEST",
        "id": "test-technique",
        "verification": {"status": "tested"},
        "when": {"signals": ["base32", "reversed"]},
        "tools": ["python3"],
        "steps": [
            {
                "title": "Run it",
                "action": "Decode the input.",
                "command": "echo test",
                "language": "bash",
            }
        ],
    }
    slug, content = module._build_skill(playbook, Path("test-technique.json"))
    assert slug == "test-technique"
    assert "auto: false" in content
    assert "trusted: false" in content
    assert "source_playbook: test-technique" in content
    assert "```bash" in content


def test_untrusted_draft_is_not_selected(tmp_path):
    skills = tmp_path / "skills"
    skills.mkdir(exist_ok=True)
    (skills / "draft.md").write_text(
        "---\n"
        "name: draft-only\n"
        "description: draft\n"
        "category: misc\n"
        "triggers: [draft]\n"
        "auto: false\n"
        "trusted: false\n"
        "---\n"
        "```bash\necho draft\n```\n",
        encoding="utf-8",
    )
    (skills / "active.md").write_text(
        "---\n"
        "name: active-only\n"
        "description: active\n"
        "category: misc\n"
        "triggers: [draft]\n"
        "auto: true\n"
        "trusted: true\n"
        "---\n"
        "```bash\necho active\n```\n",
        encoding="utf-8",
    )
    settings = _settings(tmp_path)
    settings.skills_dir = skills
    store = SkillStore(settings)
    selected = store.select(
        {"name": "draft", "description": "draft", "category": "misc", "target": ""},
        {"primary": "misc"},
        attachments=[],
        limit=5,
    )
    assert [item.id for item in selected] == ["misc-active-only"]
