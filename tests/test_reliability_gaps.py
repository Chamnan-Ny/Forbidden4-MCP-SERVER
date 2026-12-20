"""Regression tests for the reliability fixes.

Covers atomic run admission, campaign-scoped stage identity, campaign restart
recovery, sealed technique contexts, and phase-1 budget/stop enforcement.
"""

from __future__ import annotations

import socket
import threading
import time
from pathlib import Path

import pytest

from ctf_hunter_mcp.config import Settings
from ctf_hunter_mcp.db import Database
from ctf_hunter_mcp.models import SolveBudget
from ctf_hunter_mcp.orchestrator import SolveEngine, initial_parallel_limit
from ctf_hunter_mcp.techniques.base import TechniqueClosed, TechniqueContext


def _settings(tmp_path: Path, **overrides) -> Settings:
    values = dict(
        workspace=tmp_path / "workspace",
        challenges_dir=tmp_path / "challenges",
        reports_dir=tmp_path / "reports",
        knowledge_dir=tmp_path / "knowledge",
        skills_dir=tmp_path / "skills",
        data_dir=tmp_path / "data",
        cache_dir=tmp_path / "cache",
        time_budget_seconds=20,
    )
    values.update(overrides)
    return Settings(**values)


def _challenge(db: Database, settings: Settings, name: str = "reliability") -> dict:
    return db.create_challenge(
        name=name,
        description="test",
        category="misc",
        flag_regex="",
        target="",
        source_url="",
        platform_id="",
        hints=[],
        workspace=settings.workspace,
    )


# --------------------------------------------------------- atomic run admission
def test_claim_run_is_idempotent(tmp_path):
    settings = _settings(tmp_path)
    db = Database(settings.data_dir / "hunter.db")
    challenge = _challenge(db, settings)

    first, created_first = db.claim_run(challenge["id"], mode="autonomous", budget={})
    second, created_second = db.claim_run(challenge["id"], mode="autonomous", budget={})

    assert created_first is True
    assert created_second is False
    assert first["id"] == second["id"]


def test_claim_run_after_finish_creates_new_run(tmp_path):
    settings = _settings(tmp_path)
    db = Database(settings.data_dir / "hunter.db")
    challenge = _challenge(db, settings)

    first, _ = db.claim_run(challenge["id"], mode="autonomous", budget={})
    db.update_run(first["id"], status="exhausted")
    second, created = db.claim_run(challenge["id"], mode="autonomous", budget={})
    assert created is True
    assert second["id"] != first["id"]


def test_two_active_runs_per_challenge_are_rejected(tmp_path):
    import sqlite3

    settings = _settings(tmp_path)
    db = Database(settings.data_dir / "hunter.db")
    challenge = _challenge(db, settings)
    db.claim_run(challenge["id"], mode="autonomous", budget={})
    with pytest.raises(sqlite3.IntegrityError):
        db.create_run(challenge["id"], mode="autonomous", budget={})


# ------------------------------------------------- campaign-scoped stage identity
def test_two_campaigns_keep_separate_stages(tmp_path):
    settings = _settings(tmp_path)
    db = Database(settings.data_dir / "hunter.db")
    challenge = _challenge(db, settings)

    first = db.create_campaign(challenge["id"], stages_total=2)
    second = db.create_campaign(challenge["id"], stages_total=2)

    db.upsert_stage(challenge["id"], 1, campaign_id=first["id"], status="done", answer="one")
    db.upsert_stage(challenge["id"], 1, campaign_id=second["id"], status="done", answer="two")

    first_stages = db.list_stages(challenge["id"], campaign_id=first["id"])
    second_stages = db.list_stages(challenge["id"], campaign_id=second["id"])
    assert [stage["answer"] for stage in first_stages] == ["one"]
    assert [stage["answer"] for stage in second_stages] == ["two"]


def test_stage_without_campaign_gets_isolated_identity(tmp_path):
    settings = _settings(tmp_path)
    db = Database(settings.data_dir / "hunter.db")
    challenge = _challenge(db, settings)
    stage = db.upsert_stage(challenge["id"], 1, status="inspected", prompt="hello")
    assert stage["campaign_id"] == f"legacy:{challenge['id']}"


def test_schema_migration_preserves_legacy_stages(tmp_path):
    """An old DB with UNIQUE(challenge_id, stage_index) migrates in place."""
    import sqlite3

    settings = _settings(tmp_path)
    settings.data_dir.mkdir(parents=True, exist_ok=True)
    path = settings.data_dir / "hunter.db"
    conn = sqlite3.connect(path)
    conn.executescript(
        """
        CREATE TABLE challenges (id TEXT PRIMARY KEY);
        CREATE TABLE stages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            challenge_id TEXT NOT NULL,
            campaign_id TEXT NOT NULL DEFAULT '',
            stage_index INTEGER NOT NULL,
            status TEXT NOT NULL DEFAULT 'pending',
            prompt TEXT NOT NULL DEFAULT '',
            fields_json TEXT NOT NULL DEFAULT '{}',
            answer TEXT NOT NULL DEFAULT '',
            duration_ms INTEGER NOT NULL DEFAULT 0,
            error TEXT NOT NULL DEFAULT '',
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL,
            UNIQUE (challenge_id, stage_index)
        );
        INSERT INTO challenges (id) VALUES ('ch_old');
        INSERT INTO stages
            (challenge_id, campaign_id, stage_index, status, created_at, updated_at)
        VALUES ('ch_old', '', 1, 'done', '2020-01-01', '2020-01-01');
        """
    )
    conn.commit()
    conn.close()

    db = Database(path)
    rows = db.list_stages("ch_old")
    assert len(rows) == 1
    assert rows[0]["campaign_id"] == "legacy:ch_old"
    # And a second campaign can now store its own stage 1.
    db.upsert_stage("ch_old", 1, campaign_id="camp_new", status="done", answer="new")
    assert len(db.list_stages("ch_old")) == 2


# --------------------------------------------------------- campaign recovery
def test_interrupted_campaigns_are_marked(tmp_path):
    settings = _settings(tmp_path)
    db = Database(settings.data_dir / "hunter.db")
    challenge = _challenge(db, settings)
    campaign = db.create_campaign(challenge["id"], stages_total=1)

    assert db.recover_interrupted_campaigns(set()) == 1
    assert db.get_campaign(campaign["id"])["status"] == "interrupted"


def test_live_campaigns_survive_recovery(tmp_path):
    settings = _settings(tmp_path)
    db = Database(settings.data_dir / "hunter.db")
    challenge = _challenge(db, settings)
    campaign = db.create_campaign(challenge["id"], stages_total=1)

    assert db.recover_interrupted_campaigns({campaign["id"]}) == 0
    assert db.get_campaign(campaign["id"])["status"] == "running"


# ------------------------------------------------------- sealed technique context
def test_sealed_context_refuses_writes(tmp_path):
    settings = _settings(tmp_path)
    db = Database(settings.data_dir / "hunter.db")
    challenge = _challenge(db, settings)
    context = TechniqueContext(
        settings=settings,
        db=db,
        challenge=challenge,
        attachments=[],
        classification={},
        run_id="run_sealed",
        budget={},
    )
    context.add_finding("note", "before", "test")
    context.close()
    assert context.closed is True
    with pytest.raises(TechniqueClosed):
        context.add_candidate("flag{late}", source="test", method="test")
    with pytest.raises(TechniqueClosed):
        context.add_finding("note", "late", "test")
    with pytest.raises(TechniqueClosed):
        context.save_artifact("late.bin", b"x")


def test_context_deadline_refuses_writes(tmp_path):
    settings = _settings(tmp_path)
    db = Database(settings.data_dir / "hunter.db")
    challenge = _challenge(db, settings)
    context = TechniqueContext(
        settings=settings,
        db=db,
        challenge=challenge,
        attachments=[],
        classification={},
        run_id="run_deadline",
        budget={},
        deadline=time.monotonic() - 1,
    )
    with pytest.raises(TechniqueClosed):
        context.add_candidate("flag{late}", source="test", method="test")


# --------------------------------------------------- phase 1 admission control
def test_initial_parallel_limit_respects_technique_budget():
    assert initial_parallel_limit(3, 1, 0) == 1
    assert initial_parallel_limit(3, 10, 0) == 3
    assert initial_parallel_limit(3, 2, 2) == 0
    assert initial_parallel_limit(8, 100, 0) == 3


def test_stop_request_prevents_phase_one(tmp_path):
    settings = _settings(tmp_path)
    db = Database(settings.data_dir / "hunter.db")
    challenge = _challenge(db, settings)
    run = db.create_run(challenge["id"], mode="autonomous", budget={})
    assert db.request_stop(run["id"])

    engine = SolveEngine(settings, db)
    budget = SolveBudget(max_techniques=5, time_budget_seconds=20, max_parallel=3)
    result = engine.run_sync(run["id"], challenge["id"], budget)

    assert result["progress_json"]["stop_reason"] == "stop_requested"
    assert result["progress_json"]["completed"] == 0
    assert all(step["status"] != "ok" for step in db.list_steps(run["id"]))


# ------------------------------------------------- knowledge DB concurrency
def test_playbook_store_uses_wal_and_busy_timeout(tmp_path):
    from ctf_hunter_mcp.playbooks import PlaybookStore

    settings = _settings(tmp_path)
    store = PlaybookStore(settings)
    with store._connect() as conn:
        journal = conn.execute("PRAGMA journal_mode").fetchone()[0]
        busy = conn.execute("PRAGMA busy_timeout").fetchone()[0]
    assert str(journal).lower() == "wal"
    assert int(busy) >= 30000


# --------------------------------------------------------- campaign lifecycle
class _MockService:
    def __init__(self, handler):
        self.handler = handler
        self.sock = socket.socket()
        self.sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.sock.bind(("127.0.0.1", 0))
        self.sock.listen(1)
        self.port = self.sock.getsockname()[1]
        self.error: Exception | None = None
        self.thread = threading.Thread(target=self._serve, daemon=True)

    def _serve(self):
        try:
            conn, _ = self.sock.accept()
            conn.settimeout(10)
            try:
                self.handler(conn)
            finally:
                conn.close()
        except Exception as exc:  # pragma: no cover - surfaced by the test
            self.error = exc
        finally:
            self.sock.close()

    def __enter__(self):
        self.thread.start()
        return self

    def __exit__(self, exc_type, exc, tb):
        self.thread.join(timeout=5)
        if self.error and exc_type is None:
            raise self.error


def test_dry_run_campaign_stage_records_ownership(tools):
    from ctf_hunter_mcp import tools_runtime
    from ctf_hunter_mcp.runtime import get_runtime

    def handle(conn):
        conn.sendall(b"== box ==\nWRAP aa\nTARGET bb\nAPPLE? ")
        conn.recv(100)

    with _MockService(handle) as server:
        submitted = tools.submit_challenge(
            name="dry run",
            description="stage",
            category="auto",
            target=f"127.0.0.1:{server.port}",
        )
        assert submitted["ok"], submitted
        challenge_id = submitted["challenge_id"]
        result = tools_runtime.campaign_solve(
            challenge_id=challenge_id,
            host="127.0.0.1",
            port=server.port,
            tls=False,
            dry_run=True,
            per_stage_timeout=3,
            overall_timeout=10,
        )
        assert result["ok"], result
        campaign_id = result["campaign_id"]
        stages = get_runtime().db.list_stages(challenge_id, campaign_id=campaign_id)
        assert len(stages) == 1
        assert stages[0]["campaign_id"] == campaign_id
        assert stages[0]["status"] == "inspected"


def test_campaign_status_resolves_challenge_from_campaign_id(tools):
    from ctf_hunter_mcp import tools_runtime
    from ctf_hunter_mcp.runtime import get_runtime

    def handle(conn):
        conn.sendall(b"== box ==\nWRAP aa\nTARGET bb\nAPPLE? ")
        conn.recv(100)

    with _MockService(handle) as server:
        submitted = tools.submit_challenge(
            name="status lookup",
            description="stage",
            category="auto",
            target=f"127.0.0.1:{server.port}",
        )
        challenge_id = submitted["challenge_id"]
        started = tools_runtime.campaign_solve(
            challenge_id=challenge_id,
            host="127.0.0.1",
            port=server.port,
            tls=False,
            dry_run=True,
            per_stage_timeout=3,
            overall_timeout=10,
        )
        campaign_id = started["campaign_id"]
        status = tools_runtime.campaign_status(campaign_id=campaign_id)
        assert status["ok"]
        assert status["challenge_id"] == challenge_id
        assert status["campaign"]["id"] == campaign_id
        assert len(status["stages"]) == 1
        listed = tools_runtime.list_campaign_stages(campaign_id=campaign_id)
        assert listed["ok"], listed
        assert listed["challenge_id"] == challenge_id
        assert len(listed["stages"]) == 1


def test_concurrent_claims_create_exactly_one_run(tmp_path):
    settings = _settings(tmp_path)
    db = Database(settings.data_dir / "hunter.db")
    challenge = _challenge(db, settings)

    results: list[tuple[str, bool]] = []
    errors: list[Exception] = []
    lock = threading.Lock()

    def worker() -> None:
        try:
            run, created = db.claim_run(challenge["id"], mode="autonomous", budget={})
            with lock:
                results.append((run["id"], created))
        except Exception as exc:  # pragma: no cover - surfaced below
            with lock:
                errors.append(exc)

    threads = [threading.Thread(target=worker) for _ in range(8)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()

    assert not errors, errors
    assert sum(1 for _, created in results if created) == 1
    assert len({run_id for run_id, _ in results}) == 1
