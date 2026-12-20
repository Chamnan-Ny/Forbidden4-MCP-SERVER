"""Structured Skill Manager tests: validation, dependencies, hierarchy, activation."""

from __future__ import annotations

from pathlib import Path

from ctf_hunter_mcp.config import Settings
from ctf_hunter_mcp.db import Database
from ctf_hunter_mcp.models import SolveBudget
from ctf_hunter_mcp.planner import build_plan
from ctf_hunter_mcp.skill_manager import SkillManager
from ctf_hunter_mcp.skills import SkillStore, parse_skill


def _settings(tmp_path: Path) -> Settings:
    skills = tmp_path / "skills"
    skills.mkdir(parents=True, exist_ok=True)
    return Settings(
        workspace=tmp_path / "workspace",
        skills_dir=skills,
        challenges_dir=tmp_path / "challenges",
        reports_dir=tmp_path / "reports",
        knowledge_dir=tmp_path / "knowledge",
        data_dir=tmp_path / "data",
        cache_dir=tmp_path / "cache",
        technique_timeout_seconds=30,
    )


def _write_skill(
    tmp_path: Path,
    filename: str,
    *,
    name: str,
    category: str,
    body: str,
    meta: dict[str, str] | None = None,
    auto: bool = True,
    trusted: bool = True,
    priority: int = 80,
) -> Path:
    skills = tmp_path / "skills"
    path = skills / category / filename
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "---",
        f"id: {category}-{filename.removesuffix('.md')}",
        f"name: {name}",
        "description: structured test skill",
        f"category: {category}",
        f"priority: {priority}",
        f"auto: {'true' if auto else 'false'}",
        f"trusted: {'true' if trusted else 'false'}",
    ]
    for key, value in (meta or {}).items():
        lines.append(f"{key}: {value}")
    lines += ["---", body]
    path.write_text("\n".join(lines), encoding="utf-8")
    return path


def _challenge(tmp_path: Path):
    settings = _settings(tmp_path)
    db = Database(settings.db_path)
    challenge = db.create_challenge(
        name="Hybrid skill test",
        description="buffer overflow ret2win exploit and reverse engineering ELF analysis",
        category="pwn",
        flag_regex=r"flag\{[^}]+\}",
        target="",
        source_url="",
        platform_id="",
        hints=[],
        workspace=tmp_path / "workspace",
        challenge_id="ch-skill-manager",
    )
    return settings, db, challenge


def test_structured_metadata_parse_and_registry(tmp_path):
    path = _write_skill(
        tmp_path,
        "adv-ret2libc.md",
        name="Advanced ret2libc",
        category="pwn",
        body="## Workflow\n```bash\nchecksec --file=binary\n```\n",
        meta={
            "version": "2.1.0",
            "level": "advanced",
            "depends_on": "[pwn-bin-recon]",
            "references": "[skill:pwn/bin-recon, https://example.test/ret2libc]",
            "triggers": "[buffer overflow, ret2libc, rop]",
            "tools": "[python3, checksec]",
            "evaluation_status": "tested",
        },
    )
    skill = parse_skill(path)
    assert skill is not None
    assert skill.version == "2.1.0"
    assert skill.level == "advanced"
    assert skill.depends_on == ["pwn-bin-recon"]
    assert skill.evaluation_status == "tested"
    assert len(skill.references) == 2

    settings = _settings(tmp_path)
    manager = SkillManager(settings)
    registry = manager.registry()
    assert registry["count"] == 1
    item = registry["skills"][0]
    assert item["version"] == "2.1.0"
    assert item["level"] == "advanced"
    assert item["depends_on"] == ["pwn-bin-recon"]
    overview = manager.overview()
    assert overview["total_indexed"] == 1
    assert overview["dependency_edges"] == 1
    assert overview["missing_dependencies"] == 1


def test_dependency_resolution_order_and_cycle(tmp_path):
    _write_skill(
        tmp_path, "base.md", name="Base", category="pwn",
        body="## Recon\n```bash\nfile target\n```\n",
        meta={"level": "category", "triggers": "[pwn]"},
    )
    _write_skill(
        tmp_path, "mid.md", name="Mid", category="pwn",
        body="## Mid\n```bash\necho mid\n```\n",
        meta={"level": "technique", "depends_on": "[pwn-base]", "triggers": "[pwn]"},
    )
    _write_skill(
        tmp_path, "adv.md", name="Adv", category="pwn",
        body="## Adv\n```bash\necho adv\n```\n",
        meta={"level": "advanced", "depends_on": "[pwn-mid]", "triggers": "[pwn]"},
    )
    _write_skill(
        tmp_path, "cycle-a.md", name="Cycle A", category="misc",
        body="## A\n```bash\necho a\n```\n",
        meta={"depends_on": "[misc-cycle-b]"},
    )
    _write_skill(
        tmp_path, "cycle-b.md", name="Cycle B", category="misc",
        body="## B\n```bash\necho b\n```\n",
        meta={"depends_on": "[misc-cycle-a]"},
    )
    settings = _settings(tmp_path)
    manager = SkillManager(settings)
    resolved = manager.resolve_dependencies(["pwn-adv"])
    assert resolved["order"] == ["pwn-base", "pwn-mid", "pwn-adv"]
    assert resolved["missing"] == []
    cycle = manager.resolve_dependencies(["misc-cycle-a"])
    assert cycle["cycles"]
    validation = manager.validate_all(skill_id="misc-cycle-a")
    codes = {issue["code"] for item in validation["results"] for issue in item["issues"]}
    assert "dependency_cycle" in codes


def test_validate_all_issues_and_missing_tools(tmp_path):
    _write_skill(
        tmp_path, "broken.md", name="Broken", category="pwn",
        body="short",
        meta={
            "version": "bad-version!",
            "level": "weird",
            "depends_on": "[pwn-ghost]",
            "references": "[skill:pwn-missing-ref]",
            "triggers": "[]",
            "tools": "[definitely-missing-tool-xyz]",
            "requires": "[attachment, unknown-flag]",
        },
    )
    _write_skill(
        tmp_path, "dupe-one.md", name="Duplicate", category="misc",
        body="## Steps\n```bash\necho same\n```\n",
        meta={"triggers": "[dup]"},
    )
    _write_skill(
        tmp_path, "dupe-two.md", name="Duplicate", category="misc",
        body="## Steps\n```bash\necho same\n```\n",
        meta={"triggers": "[dup]"},
    )
    _write_skill(
        tmp_path, "good.md", name="Good", category="crypto",
        body="## Steps\n```bash\necho good\n```\n",
        meta={"version": "1.0.0", "level": "technique", "triggers": "[rsa]",
              "tools": "[python3]"},
    )
    settings = _settings(tmp_path)
    manager = SkillManager(settings)
    result = manager.validate_all(limit=100, include_ok=True)
    assert result["checked"] == 4
    by_id = {item["skill_id"]: item for item in result["results"]}
    broken_codes = {issue["code"] for issue in by_id["pwn-broken"]["issues"]}
    assert {
        "missing_instructions", "invalid_version", "invalid_level",
        "missing_dependency", "broken_reference", "missing_triggers",
        "missing_tool", "unknown_requirement",
    } <= broken_codes
    dupe = by_id["misc-dupe-one"]
    codes = {issue["code"] for issue in dupe["issues"]}
    assert "duplicate_name" in codes
    assert "duplicate_content" in codes
    assert by_id["crypto-good"]["ok"] is True
    assert by_id["crypto-good"]["error_count"] == 0


def test_activate_ranks_category_triggers_dependencies_and_evidence(tmp_path):
    _write_skill(
        tmp_path, "base.md", name="PWN base", category="pwn",
        body="## Recon\n```bash\nfile target\n```\n",
        meta={"level": "category", "triggers": "[base-recon-only]", "priority": "90"},
    )
    _write_skill(
        tmp_path, "ret2win.md", name="Ret2win exploit", category="pwn",
        body="## Exploit\n```bash\necho ret2win\n```\n",
        meta={
            "level": "advanced",
            "depends_on": "[pwn-base]",
            "triggers": "[buffer overflow, ret2win, exploit]",
            "priority": "95",
        },
    )
    _write_skill(
        tmp_path, "reverse.md", name="Reverse ELF", category="reverse",
        body="## Reverse\n```bash\necho reverse\n```\n",
        meta={"triggers": "[reverse engineering, elf]", "priority": "85"},
    )
    _write_skill(
        tmp_path, "custom.md", name="Custom trigger", category="misc",
        body="## Custom\n```bash\necho custom\n```\n",
        meta={"triggers": "[special-evidence]"},
    )
    settings, db, challenge = _challenge(tmp_path)
    manager = SkillManager(settings)
    classification = {"primary": "pwn", "secondary": ["reverse"], "signals": []}
    activated = manager.activate(
        challenge,
        classification,
        attachments=[],
        limit=3,
        include_dependencies=True,
    )
    by_id = {item["id"]: item for item in activated}
    assert by_id["pwn-ret2win"]["selected"] is True
    assert by_id["reverse-reverse"]["selected"] is True
    assert by_id["pwn-base"]["selected"] is False
    assert by_id["pwn-base"]["dependency_of"] == ["pwn-ret2win"]
    assert any("trigger_hits" in reason for reason in by_id["pwn-ret2win"]["reasons"])
    assert "primary_category" in by_id["pwn-ret2win"]["reasons"]
    assert "secondary_category" in by_id["reverse-reverse"]["reasons"]
    assert "misc-custom" not in by_id

    with_evidence = manager.activate(
        challenge,
        classification,
        attachments=[],
        evidence_terms=["special-evidence"],
        limit=3,
    )
    assert any(item["id"] == "misc-custom" for item in with_evidence)
    hierarchy = manager.hierarchy()
    assert hierarchy["categories"]["pwn"]["counts"]["advanced"] == 1
    assert hierarchy["categories"]["pwn"]["counts"]["category"] == 1
    assert any(
        edge == {"from": "pwn-ret2win", "to": "pwn-base"}
        for edge in hierarchy["dependency_edges"]
    )

    # Planner includes activated executable skill and respects priority boost.
    plan = build_plan(
        settings,
        db,
        challenge=challenge,
        attachments=[],
        classification=classification,
        budget=SolveBudget(allow_execution=True),
    )
    ids = [item.id for item in plan]
    assert "skill.pwn-ret2win" in ids or "skill.pwn/ret2win" in ids or any(
        item.startswith("skill.") and "ret2win" in item for item in ids
    )


def test_weak_skills_report_and_recommendations(tmp_path):
    _write_skill(
        tmp_path, "flaky.md", name="Flaky skill", category="misc",
        body="## Steps\n```bash\necho flaky\n```\n",
        meta={"triggers": "[flaky]"},
    )
    settings = _settings(tmp_path)
    manager = SkillManager(settings)
    manager.store.sync()
    for _ in range(3):
        manager.store.record_usage(
            skill_id="misc-flaky",
            challenge_id="ch",
            run_id="r",
            status="failed",
            candidates=0,
            duration_ms=10,
            error="boom",
        )
    weak = manager.weak_skills(limit=5)
    assert weak["count"] == 1
    item = weak["weak"][0]
    assert item["id"] == "misc-flaky"
    assert "failing_without_success" in item["reasons"]
    assert item["recommendations"]
