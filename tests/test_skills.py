from __future__ import annotations

import json
from pathlib import Path

from ctf_hunter_mcp.config import Settings
from ctf_hunter_mcp.db import Database
from ctf_hunter_mcp.models import SolveBudget
from ctf_hunter_mcp.planner import build_plan, strategy
from ctf_hunter_mcp.skills import (
    SkillStore,
    _extract_steps,
    _render,
    parse_skill,
    run_skill,
)
from ctf_hunter_mcp.techniques.base import TechniqueContext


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


def _write_skill(tmp_path: Path, name: str, body: str, **meta: str) -> Path:
    skills = tmp_path / "skills"
    skills.mkdir(parents=True, exist_ok=True)
    lines = ["---", f"name: {name}", "description: test skill", "category: misc"]
    for key, value in meta.items():
        lines.append(f"{key}: {value}")
    lines += ["auto: true", "trusted: true", "priority: 90", "---", body]
    path = skills / f"{name}.md"
    path.write_text("\n".join(lines), encoding="utf-8")
    return path


def _challenge(tmp_path: Path, db: Database, description: str, category: str = "misc"):
    return db.create_challenge(
        name="Skill test",
        description=description,
        category=category,
        flag_regex=r"flag\{[^}]+\}",
        target="",
        source_url="",
        platform_id="",
        hints=[],
        workspace=tmp_path / "workspace",
        challenge_id="ch-skill-test",
    )


def _context(settings: Settings, db: Database, challenge: dict, attachments: list[dict]):
    return TechniqueContext(
        settings=settings,
        db=db,
        challenge=challenge,
        attachments=attachments,
        classification={"primary": challenge["category"]},
        run_id="run-skill-test",
        budget={"allow_network": False, "allow_execution": True},
    )


def test_parse_skill_frontmatter_and_steps(tmp_path):
    path = _write_skill(
        tmp_path,
        "parse-me",
        "## Step\n\n```bash\necho flag{parsed}\n```\n",
        triggers="[alpha, beta]",
        artifacts="[.pcap, .pcapng]",
        requires="[attachment]",
    )
    skill = parse_skill(path)
    assert skill is not None
    assert skill.id == "misc-parse-me"
    assert skill.triggers == ["alpha", "beta"]
    assert skill.artifacts == [".pcap", ".pcapng"]
    assert skill.requires == ["attachment"]
    assert skill.auto and skill.trusted
    assert len(_extract_steps(skill.body)) == 1


def test_skill_sync_and_search(tmp_path):
    settings = _settings(tmp_path)
    _write_skill(tmp_path, "search-me", "```bash\necho hi\n```\n", triggers="[needle]")
    store = SkillStore(settings)
    assert store.sync() == 1
    assert store.load("misc-search-me") is not None
    docs = store.search("needle", limit=5)
    assert docs and docs[0]["doc_id"] == "skill:misc-search-me"


def test_skill_sync_detects_edit_of_older_file_with_future_mtime(tmp_path):
    import os

    settings = _settings(tmp_path)
    older = _write_skill(tmp_path, "older", "```bash\necho old\n```\n", triggers="[old]")
    future = _write_skill(tmp_path, "future", "```bash\necho future\n```\n", triggers="[future]")
    future_time = 4_000_000_000
    os.utime(future, (future_time, future_time))
    store = SkillStore(settings)
    assert store.sync() == 2
    # Edit the older file while the newer/future mtime file stays untouched.
    older.write_text(
        older.read_text(encoding="utf-8").replace("echo old", "echo new"),
        encoding="utf-8",
    )
    os.utime(older, (1_900_000_000, 1_900_000_000))
    from ctf_hunter_mcp import skills as skills_module

    skills_module._SYNC_CACHE.clear()
    refreshed = SkillStore(settings)
    assert refreshed.sync() == 1
    assert "echo new" in refreshed.load("misc-older")["body"]
    assert refreshed.load("misc-future") is not None


def test_skill_sync_refreshes_stale_source_metadata(tmp_path):
    settings = _settings(tmp_path)
    _write_skill(
        tmp_path,
        "source-meta",
        "```bash\necho source\n```\n",
        triggers="[source]",
        source_type="documentation",
        source_url='"https://example.test/spec"',
        source_license='"Reference-documentation"',
    )
    store = SkillStore(settings)
    assert store.sync() == 1
    doc = store.load("misc-source-meta")
    assert doc["metadata"]["source_type"] == "documentation"
    assert doc["metadata"]["source_url"] == "https://example.test/spec"
    with store.store._connect() as conn:
        row = conn.execute(
            "SELECT metadata_json FROM documents WHERE doc_id = ?",
            ("skill:misc-source-meta",),
        ).fetchone()
        meta = json.loads(row["metadata_json"])
        meta.pop("source_url", None)
        meta.pop("source_license", None)
        conn.execute(
            "UPDATE documents SET metadata_json = ? WHERE doc_id = ?",
            (json.dumps(meta), "skill:misc-source-meta"),
        )
        conn.commit()
    store.sync(force=True)
    refreshed = store.load("misc-source-meta")["metadata"]
    assert refreshed["source_url"] == "https://example.test/spec"
    assert refreshed["source_license"] == "Reference-documentation"


def test_skill_selection_requires_matching_artifact(tmp_path):
    settings = _settings(tmp_path)
    _write_skill(
        tmp_path,
        "pcap-only",
        "```bash\necho pcap\n```\n",
        category="forensics",
        triggers="[pcap, capture]",
        artifacts="[.pcap, .pcapng]",
        requires="[attachment]",
    )
    db = Database(settings.db_path)
    challenge = _challenge(tmp_path, db, "pcap capture analysis", "forensics")
    store = SkillStore(settings)

    matching = tmp_path / "traffic.pcap"
    matching.write_bytes(b"pcap")
    selected = store.select(
        challenge,
        {"primary": "forensics"},
        attachments=[{"name": "traffic.pcap", "stored_path": str(matching)}],
        limit=3,
    )
    assert [item.id for item in selected] == ["forensics-pcap-only"]

    other = tmp_path / "notes.txt"
    other.write_text("not a capture")
    selected = store.select(
        challenge,
        {"primary": "forensics"},
        attachments=[{"name": "notes.txt", "stored_path": str(other)}],
        limit=3,
    )
    assert selected == []


def test_run_skill_extracts_flag_from_bash(tmp_path):
    settings = _settings(tmp_path)
    _write_skill(
        tmp_path,
        "bash-flag",
        '```bash\nprintf "prefix flag{skill_bash} suffix\\n"\n```\n',
        requires="[attachment]",
    )
    db = Database(settings.db_path)
    challenge = _challenge(tmp_path, db, "bash skill")
    attachment = tmp_path / "input.txt"
    attachment.write_text("x")
    skill = parse_skill(tmp_path / "skills" / "bash-flag.md")
    assert skill is not None
    result = run_skill(
        skill,
        _context(
            settings,
            db,
            challenge,
            [{"name": "input.txt", "stored_path": str(attachment)}],
        ),
    )
    assert result.status == "ok"
    assert any(item["value"] == "flag{skill_bash}" for item in result.candidates)


def test_run_skill_extracts_flag_from_python(tmp_path):
    settings = _settings(tmp_path)
    _write_skill(
        tmp_path,
        "python-flag",
        '```python\nprint("flag{skill_python}")\n```\n',
    )
    db = Database(settings.db_path)
    challenge = _challenge(tmp_path, db, "python skill")
    skill = parse_skill(tmp_path / "skills" / "python-flag.md")
    assert skill is not None
    result = run_skill(skill, _context(settings, db, challenge, []))
    assert result.status == "ok"
    assert any(item["value"] == "flag{skill_python}" for item in result.candidates)


def test_run_skill_skips_missing_attachment(tmp_path):
    settings = _settings(tmp_path)
    _write_skill(
        tmp_path,
        "needs-file",
        "```bash\ncat \"{attachment}\"\n```\n",
        requires="[attachment]",
    )
    db = Database(settings.db_path)
    challenge = _challenge(tmp_path, db, "needs file")
    skill = parse_skill(tmp_path / "skills" / "needs-file.md")
    assert skill is not None
    result = run_skill(skill, _context(settings, db, challenge, []))
    assert result.status == "skipped"
    assert "no attachment" in result.error


def test_render_replaces_attachments_before_attachment(tmp_path):
    settings = _settings(tmp_path)
    _write_skill(tmp_path, "render-me", "```bash\ntrue\n```\n")
    db = Database(settings.db_path)
    challenge = _challenge(tmp_path, db, "render")
    first = tmp_path / "a.txt"
    second = tmp_path / "b.txt"
    first.write_text("a")
    second.write_text("b")
    skill = parse_skill(tmp_path / "skills" / "render-me.md")
    assert skill is not None
    context = _context(
        settings,
        db,
        challenge,
        [
            {"name": "a.txt", "stored_path": str(first)},
            {"name": "b.txt", "stored_path": str(second)},
        ],
    )
    rendered = _render("echo {attachments}", context, skill)
    assert str(first) in rendered and str(second) in rendered
    assert "{attachment}" not in rendered


def test_skill_runs_demote_failing_skill(tmp_path):
    settings = _settings(tmp_path)
    _write_skill(tmp_path, "good", "```bash\necho ok\n```\n", triggers="[demo]")
    _write_skill(tmp_path, "bad", "```bash\necho bad\n```\n", triggers="[demo]")
    db = Database(settings.db_path)
    challenge = _challenge(tmp_path, db, "demo")
    store = SkillStore(settings)
    for _ in range(3):
        store.record_usage(
            skill_id="misc-good",
            challenge_id=challenge["id"],
            run_id="r",
            status="ok",
            candidates=1,
            duration_ms=10,
        )
        store.record_usage(
            skill_id="misc-bad",
            challenge_id=challenge["id"],
            run_id="r",
            status="failed",
            candidates=0,
            duration_ms=10,
        )
    selected = store.select(challenge, {"primary": "misc"}, limit=1)
    assert [item.id for item in selected] == ["misc-good"]


def test_planner_includes_executable_skill(tmp_path):
    settings = _settings(tmp_path)
    _write_skill(
        tmp_path,
        "planner-skill",
        '```bash\necho "flag{planner_skill}"\n```\n',
        triggers="[planner, skill]",
    )
    db = Database(settings.db_path)
    challenge = _challenge(tmp_path, db, "planner skill challenge")
    plan = build_plan(
        settings,
        db,
        challenge=challenge,
        attachments=[],
        classification={"primary": "misc", "secondary": [], "signals": ["planner"]},
        budget=SolveBudget(allow_execution=True),
    )
    assert "skill.misc-planner-skill" in [item.id for item in plan]
    skill_technique = next(
        item for item in plan if item.id == "skill.misc-planner-skill"
    )
    assert skill_technique.priority >= 95

    result = strategy(
        settings,
        db,
        challenge=challenge,
        attachments=[],
        classification={"primary": "misc", "secondary": [], "signals": ["planner"]},
        budget=SolveBudget(allow_execution=True),
    )
    assert any(
        item["id"] == "misc-planner-skill" for item in result["retrieved_skills"]
    )
