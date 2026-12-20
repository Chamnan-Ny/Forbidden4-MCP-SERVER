"""Corpus cleanup: duplicate names, triggers, refs, unavailable tools moved to optional_tools."""

from __future__ import annotations

import importlib.util
from pathlib import Path

from ctf_hunter_mcp.config import Settings
from ctf_hunter_mcp.skill_manager import SkillManager

ROOT = Path(__file__).resolve().parents[1]


def _load_script():
    path = ROOT / "scripts" / "clean_skills.py"
    spec = importlib.util.spec_from_file_location("clean_skills", path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def test_clean_skills_fixes_duplicates_triggers_references_and_tools(tmp_path):
    script = _load_script()
    skills = tmp_path / "skills"
    _write(
        skills / "pwn" / "dup-a.md",
        "---\n"
        "id: pwn-dup-a\nname: Duplicate workflow\ndescription: first\ncategory: pwn\n"
        "version: 1.0.0\nlevel: technique\ndepends_on: [pwn-category-overview]\n"
        "references: []\ntriggers: [ret2win]\ntools: [python3, definitely-missing-zz]\n"
        "auto: true\ntrusted: true\nvalidation: tested\nevaluation_status: tested\n---\n"
        "## Steps\n```bash\necho a\n```\n",
    )
    _write(
        skills / "pwn" / "dup-b.md",
        "---\n"
        "id: pwn-dup-b\nname: Duplicate workflow\ndescription: second\ncategory: pwn\n"
        "version: 1.0.0\nlevel: technique\ndepends_on: [pwn-category-overview]\n"
        "references: []\ntriggers: [rop]\ntools: [python3]\n"
        "auto: true\ntrusted: true\nvalidation: authored\nevaluation_status: authored\n---\n"
        "## Steps\n```bash\necho b\n```\n",
    )
    _write(
        skills / "pwn" / "no-triggers.md",
        "---\n"
        "id: pwn-no-triggers\nname: PNG chunk extraction\ndescription: d\ncategory: pwn\n"
        "version: 1.0.0\nlevel: technique\ndepends_on: [pwn-category-overview]\n"
        "references: []\ntriggers: []\ntools: []\n"
        "auto: true\ntrusted: true\n---\n"
        "## Steps\n```bash\necho c\n```\n",
    )
    dry = script.clean_skills(skills, apply=False)
    assert dry["apply"] is False
    assert dry["duplicate_renamed"] == 1
    assert dry["triggers_added"] == 1
    assert dry["references_added"] == 3
    assert dry["tools_moved_to_optional"] == 1

    applied = script.clean_skills(skills, apply=True)
    dup_a_text = (skills / "pwn" / "dup-a.md").read_text()
    assert "tools: [python3]" in dup_a_text
    assert "optional_tools: [definitely-missing-zz]" in dup_a_text
    assert applied["duplicate_renamed"] == 1
    texts = {path.name: path.read_text(encoding="utf-8") for path in sorted((skills / "pwn").glob("*.md"))}
    names = []
    for text in texts.values():
        for line in text.splitlines():
            if line.startswith("name: "):
                names.append(line.removeprefix("name: ").strip())
    assert len(set(names)) == len(names) == 3
    assert any(name.startswith("Duplicate workflow (") for name in names)
    dup_a = texts["dup-a.md"]
    assert "triggers: [ret2win]" in dup_a
    assert "tools: [python3]" in dup_a
    assert "optional_tools: [definitely-missing-zz]" in dup_a
    assert "references: [skill:pwn-category-overview]" in dup_a
    no_trig = texts["no-triggers.md"]
    triggers_line = next(
        line for line in no_trig.splitlines() if line.startswith("triggers:")
    )
    assert all(token in triggers_line for token in ("png", "chunk", "extraction"))
    second = script.clean_skills(skills, apply=True)
    assert second["files_changed"] == 0
    assert second["duplicate_renamed"] == 0
    assert second["tools_moved_to_optional"] == 0

    settings = Settings(
        workspace=tmp_path / "workspace",
        skills_dir=skills,
        challenges_dir=tmp_path / "challenges",
        reports_dir=tmp_path / "reports",
        knowledge_dir=tmp_path / "knowledge",
        data_dir=tmp_path / "data",
        cache_dir=tmp_path / "cache",
    )
    manager = SkillManager(settings)
    validation = manager.validate_all(limit=100)
    # Required tool warnings are resolved; unavailable optional tool is info only.
    codes = {
        issue["code"]
        for item in validation["results"]
        for issue in item["issues"]
    }
    assert "missing_tool" not in codes
    assert "duplicate_name" not in codes
    assert "missing_triggers" not in codes
    assert "optional_tool_unavailable" in codes
    for item in validation["results"]:
        assert item["warning_count"] == 0 or "duplicate" not in str(item["issues"])
