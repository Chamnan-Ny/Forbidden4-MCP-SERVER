"""Skill metadata curation script: non-destructive, idempotent, guide creation."""

from __future__ import annotations

import importlib.util
from pathlib import Path

from ctf_hunter_mcp.config import Settings
from ctf_hunter_mcp.skill_manager import SkillManager
from ctf_hunter_mcp.skills import parse_skill

ROOT = Path(__file__).resolve().parents[1]


def _load_script():
    path = ROOT / "scripts" / "curate_skills.py"
    spec = importlib.util.spec_from_file_location("curate_skills", path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def test_curate_skills_adds_missing_fields_and_is_idempotent(tmp_path):
    script = _load_script()
    skills_dir = tmp_path / "skills"
    (skills_dir / "pwn").mkdir(parents=True)
    (skills_dir / "pwn" / "ret2win.md").write_text(
        "---\n"
        "name: Ret2win basic\n"
        "description: Basic ret2win\n"
        "category: pwn\n"
        "triggers: [ret2win]\n"
        "auto: true\n"
        "trusted: true\n"
        "validation: tested\n"
        "---\n"
        "## Steps\n```bash\necho ok\n```\n",
        encoding="utf-8",
    )
    existing = (
        "---\n"
        "id: crypto-custom\n"
        "name: Custom metadata\n"
        "description: Preserve existing values\n"
        "category: crypto\n"
        "version: 3.2.1\n"
        "level: advanced\n"
        "depends_on: []\n"
        "references: [https://example.test]\n"
        "created_at: 2020-01-01\n"
        "updated_at: 2021-02-02\n"
        "evaluation_status: verified\n"
        "validation: verified\n"
        "triggers: [rsa]\n"
        "auto: true\n"
        "trusted: true\n"
        "---\n"
        "## Steps\n```bash\necho custom\n```\n"
    )
    crypto_path = skills_dir / "crypto" / "custom.md"
    crypto_path.parent.mkdir(parents=True)
    crypto_path.write_text(existing, encoding="utf-8")

    dry = script.curate_skills(skills_dir, apply=False, create_guides=True)
    assert dry["apply"] is False
    assert dry["files_changed"] == 1
    assert dry["guides"]["created"]
    # Dry run must not modify the file or create guides.
    assert "version:" not in (skills_dir / "pwn" / "ret2win.md").read_text()
    assert not (skills_dir / "pwn" / "SKILL.md").exists()

    applied = script.curate_skills(skills_dir, apply=True, create_guides=True)
    assert applied["apply"] is True
    assert applied["files_changed"] == 1
    assert len(applied["guides"]["created"]) >= 9
    text = (skills_dir / "pwn" / "ret2win.md").read_text(encoding="utf-8")
    for line in (
        "version: 1.0.0",
        "level:",
        "depends_on: [pwn-category-overview]",
        "references: []",
        "evaluation_status: tested",
        "created_at:",
        "updated_at:",
    ):
        assert line in text
    assert "echo ok" in text
    guide = parse_skill(skills_dir / "pwn" / "SKILL.md")
    assert guide is not None
    assert guide.level == "category"
    assert guide.id in {"pwn-category-overview", "pwn-SKILL"}  # slug of id/category
    assert guide.auto is False and guide.trusted is True
    # Existing frontmatter values are preserved untouched.
    assert crypto_path.read_text(encoding="utf-8") == existing
    second = script.curate_skills(skills_dir, apply=True, create_guides=True)
    assert second["files_changed"] == 0
    third = script.curate_skills(skills_dir, apply=True, create_guides=True)
    assert third["files_changed"] == 0


def test_curated_skills_have_hierarchy_and_validate(tmp_path):
    script = _load_script()
    skills_dir = tmp_path / "skills"
    for category, filename, body in (
        ("pwn", "ret2win.md", "## Steps\n```bash\necho pwn\n```\n"),
        ("crypto", "rsa.md", "## Steps\n```bash\necho crypto\n```\n"),
    ):
        path = skills_dir / category / filename
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            "---\n"
            f"id: {category}-{filename.removesuffix('.md')}\n"
            f"name: {category} skill\n"
            "description: curated fixture\n"
            f"category: {category}\n"
            "triggers: [sample]\n"
            "auto: true\n"
            "trusted: true\n"
            "validation: tested\n"
            "---\n" + body,
            encoding="utf-8",
        )
    script.curate_skills(skills_dir, apply=True, create_guides=True)
    settings = Settings(
        workspace=tmp_path / "workspace",
        skills_dir=skills_dir,
        challenges_dir=tmp_path / "challenges",
        reports_dir=tmp_path / "reports",
        knowledge_dir=tmp_path / "knowledge",
        data_dir=tmp_path / "data",
        cache_dir=tmp_path / "cache",
    )
    manager = SkillManager(settings)
    overview = manager.overview()
    assert overview["metadata_coverage"]["version"]["count"] == overview["total_indexed"]
    assert overview["metadata_coverage"]["level"]["count"] == overview["total_indexed"]
    assert overview["metadata_coverage"]["depends_on"]["count"] == overview["total_indexed"]
    hierarchy = manager.hierarchy(category="pwn")
    assert hierarchy["categories"]["pwn"]["counts"]["category"] == 1
    resolved = manager.resolve_dependencies(["pwn-ret2win"])
    assert resolved["order"] == ["pwn-category-overview", "pwn-ret2win"]
    validation = manager.validate_all(category="pwn")
    by_id = {item["skill_id"]: item for item in validation["results"]}
    assert "missing_dependency" not in {
        issue["code"] for issue in by_id.get("pwn-ret2win", {}).get("issues", [])
    }
