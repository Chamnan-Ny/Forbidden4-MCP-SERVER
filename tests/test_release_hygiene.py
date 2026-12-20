"""Release hygiene: version consistency and backup retention policy."""

from __future__ import annotations

import importlib.util
import os
import time
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _load_backup_script():
    path = ROOT / "scripts" / "manage_knowledge_backups.py"
    spec = importlib.util.spec_from_file_location("manage_knowledge_backups", path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def _make_backup(folder: Path, index: int, age_days: int, now: float) -> Path:
    path = folder / f"knowledge.db.pre-{index}.bak"
    path.write_text("backup", encoding="utf-8")
    stamp = now - age_days * 86400
    os.utime(path, (stamp, stamp))
    return path


def test_retention_keeps_newest_and_recent(tmp_path):
    script = _load_backup_script()
    now = time.time()
    _make_backup(tmp_path, 1, 1, now)
    _make_backup(tmp_path, 2, 5, now)
    _make_backup(tmp_path, 3, 20, now)
    _make_backup(tmp_path, 4, 30, now)
    _make_backup(tmp_path, 5, 60, now)
    found = script.find_backups(tmp_path)
    assert [path.name for path in found] == [
        "knowledge.db.pre-1.bak", "knowledge.db.pre-2.bak", "knowledge.db.pre-3.bak",
        "knowledge.db.pre-4.bak", "knowledge.db.pre-5.bak",
    ]
    kept, retired = script.retention_plan(found, keep=2, days=14, now=now)
    assert {p.name for p in kept} == {"knowledge.db.pre-1.bak", "knowledge.db.pre-2.bak"}
    assert {p.name for p in retired} == {
        "knowledge.db.pre-3.bak", "knowledge.db.pre-4.bak", "knowledge.db.pre-5.bak"
    }
    kept, retired = script.retention_plan(found, keep=2, days=30, now=now)
    assert {p.name for p in kept} == {
        "knowledge.db.pre-1.bak", "knowledge.db.pre-2.bak", "knowledge.db.pre-3.bak"
    }
    assert {p.name for p in retired} == {"knowledge.db.pre-4.bak", "knowledge.db.pre-5.bak"}


def test_version_is_consistent():
    data = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    from ctf_hunter_mcp import __version__

    assert data["project"]["version"] == __version__ == "0.6.0"
