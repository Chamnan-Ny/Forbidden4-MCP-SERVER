"""SQLite persistence for challenges, solve runs, findings, and knowledge."""

from __future__ import annotations

import json
import sqlite3
import uuid
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterator

SCHEMA = """
CREATE TABLE IF NOT EXISTS meta (
    key TEXT PRIMARY KEY,
    value TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS challenges (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    description TEXT NOT NULL DEFAULT '',
    category TEXT NOT NULL DEFAULT 'auto',
    flag_regex TEXT NOT NULL DEFAULT '',
    target TEXT NOT NULL DEFAULT '',
    source_url TEXT NOT NULL DEFAULT '',
    platform_id TEXT NOT NULL DEFAULT '',
    hints_json TEXT NOT NULL DEFAULT '[]',
    workspace TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'open',
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS attachments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    challenge_id TEXT NOT NULL REFERENCES challenges(id) ON DELETE CASCADE,
    name TEXT NOT NULL,
    stored_path TEXT NOT NULL,
    sha256 TEXT NOT NULL,
    size INTEGER NOT NULL,
    kind TEXT NOT NULL DEFAULT '',
    created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS classifications (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    challenge_id TEXT NOT NULL REFERENCES challenges(id) ON DELETE CASCADE,
    primary_category TEXT NOT NULL,
    secondary_json TEXT NOT NULL DEFAULT '[]',
    confidence REAL NOT NULL DEFAULT 0,
    complexity TEXT NOT NULL DEFAULT 'medium',
    complexity_score INTEGER NOT NULL DEFAULT 0,
    signals_json TEXT NOT NULL DEFAULT '[]',
    rationale TEXT NOT NULL DEFAULT '',
    created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS runs (
    id TEXT PRIMARY KEY,
    challenge_id TEXT NOT NULL REFERENCES challenges(id) ON DELETE CASCADE,
    mode TEXT NOT NULL DEFAULT 'autonomous',
    status TEXT NOT NULL DEFAULT 'running',
    budget_json TEXT NOT NULL DEFAULT '{}',
    progress_json TEXT NOT NULL DEFAULT '{}',
    result_json TEXT NOT NULL DEFAULT '{}',
    stop_requested INTEGER NOT NULL DEFAULT 0,
    started_at TEXT NOT NULL,
    heartbeat_at TEXT NOT NULL,
    finished_at TEXT NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS steps (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    run_id TEXT NOT NULL REFERENCES runs(id) ON DELETE CASCADE,
    challenge_id TEXT NOT NULL REFERENCES challenges(id) ON DELETE CASCADE,
    technique_id TEXT NOT NULL,
    title TEXT NOT NULL DEFAULT '',
    status TEXT NOT NULL DEFAULT 'pending',
    priority INTEGER NOT NULL DEFAULT 50,
    attempt INTEGER NOT NULL DEFAULT 1,
    dedup_key TEXT NOT NULL DEFAULT '',
    output_json TEXT NOT NULL DEFAULT '{}',
    summary TEXT NOT NULL DEFAULT '',
    error TEXT NOT NULL DEFAULT '',
    duration_ms INTEGER NOT NULL DEFAULT 0,
    started_at TEXT NOT NULL,
    finished_at TEXT NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS manual_steps (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    challenge_id TEXT NOT NULL REFERENCES challenges(id) ON DELETE CASCADE,
    phase TEXT NOT NULL DEFAULT '',
    title TEXT NOT NULL,
    action TEXT NOT NULL DEFAULT '',
    command TEXT NOT NULL DEFAULT '',
    output TEXT NOT NULL DEFAULT '',
    status TEXT NOT NULL DEFAULT 'success',
    evidence_json TEXT NOT NULL DEFAULT '[]',
    duration_ms INTEGER NOT NULL DEFAULT 0,
    created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS findings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    challenge_id TEXT NOT NULL REFERENCES challenges(id) ON DELETE CASCADE,
    run_id TEXT NOT NULL DEFAULT '',
    kind TEXT NOT NULL,
    value TEXT NOT NULL,
    source TEXT NOT NULL DEFAULT '',
    confidence REAL NOT NULL DEFAULT 0.5,
    metadata_json TEXT NOT NULL DEFAULT '{}',
    created_at TEXT NOT NULL,
    UNIQUE (challenge_id, kind, value, source)
);

CREATE TABLE IF NOT EXISTS candidates (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    challenge_id TEXT NOT NULL REFERENCES challenges(id) ON DELETE CASCADE,
    run_id TEXT NOT NULL DEFAULT '',
    value TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'candidate',
    confidence REAL NOT NULL DEFAULT 0.5,
    source TEXT NOT NULL DEFAULT '',
    method TEXT NOT NULL DEFAULT '',
    evidence_json TEXT NOT NULL DEFAULT '[]',
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL,
    UNIQUE (challenge_id, value)
);

CREATE TABLE IF NOT EXISTS verifications (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    challenge_id TEXT NOT NULL REFERENCES challenges(id) ON DELETE CASCADE,
    candidate TEXT NOT NULL,
    status TEXT NOT NULL,
    reason TEXT NOT NULL DEFAULT '',
    confidence REAL NOT NULL DEFAULT 0,
    source TEXT NOT NULL DEFAULT '',
    method TEXT NOT NULL DEFAULT '',
    platform TEXT NOT NULL DEFAULT '',
    platform_status TEXT NOT NULL DEFAULT '',
    evidence_json TEXT NOT NULL DEFAULT '[]',
    created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS stages (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    challenge_id TEXT NOT NULL REFERENCES challenges(id) ON DELETE CASCADE,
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
    UNIQUE (campaign_id, stage_index)
);

CREATE TABLE IF NOT EXISTS campaigns (
    id TEXT PRIMARY KEY,
    challenge_id TEXT NOT NULL REFERENCES challenges(id) ON DELETE CASCADE,
    status TEXT NOT NULL DEFAULT 'running',
    stages_total INTEGER NOT NULL DEFAULT 0,
    stages_done INTEGER NOT NULL DEFAULT 0,
    flag TEXT NOT NULL DEFAULT '',
    error TEXT NOT NULL DEFAULT '',
    transcript_json TEXT NOT NULL DEFAULT '[]',
    started_at TEXT NOT NULL,
    finished_at TEXT NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS knowledge (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    kind TEXT NOT NULL,
    key TEXT NOT NULL,
    value_json TEXT NOT NULL DEFAULT '{}',
    category TEXT NOT NULL DEFAULT '',
    successes INTEGER NOT NULL DEFAULT 0,
    failures INTEGER NOT NULL DEFAULT 0,
    updated_at TEXT NOT NULL,
    UNIQUE (kind, key)
);

CREATE TABLE IF NOT EXISTS cache (
    key TEXT PRIMARY KEY,
    value_json TEXT NOT NULL,
    created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS artifacts (
    id TEXT PRIMARY KEY,
    challenge_id TEXT NOT NULL REFERENCES challenges(id) ON DELETE CASCADE,
    name TEXT NOT NULL,
    path TEXT NOT NULL,
    sha256 TEXT NOT NULL DEFAULT '',
    size INTEGER NOT NULL DEFAULT 0,
    kind TEXT NOT NULL DEFAULT '',
    mime TEXT NOT NULL DEFAULT '',
    parent_id TEXT NOT NULL DEFAULT '',
    relation TEXT NOT NULL DEFAULT '',
    origin TEXT NOT NULL DEFAULT 'attachment',
    depth INTEGER NOT NULL DEFAULT 0,
    scan_status TEXT NOT NULL DEFAULT 'discovered',
    scan_json TEXT NOT NULL DEFAULT '{}',
    metadata_json TEXT NOT NULL DEFAULT '{}',
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL,
    UNIQUE (challenge_id, path)
);

CREATE TABLE IF NOT EXISTS artifact_edges (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    challenge_id TEXT NOT NULL REFERENCES challenges(id) ON DELETE CASCADE,
    src_id TEXT NOT NULL,
    dst_id TEXT NOT NULL,
    relation TEXT NOT NULL,
    detail_json TEXT NOT NULL DEFAULT '{}',
    created_at TEXT NOT NULL,
    UNIQUE (src_id, dst_id, relation)
);

CREATE TABLE IF NOT EXISTS hypotheses (
    id TEXT PRIMARY KEY,
    challenge_id TEXT NOT NULL REFERENCES challenges(id) ON DELETE CASCADE,
    run_id TEXT NOT NULL DEFAULT '',
    title TEXT NOT NULL,
    description TEXT NOT NULL DEFAULT '',
    category TEXT NOT NULL DEFAULT '',
    status TEXT NOT NULL DEFAULT 'open',
    confidence REAL NOT NULL DEFAULT 0.5,
    evidence_json TEXT NOT NULL DEFAULT '[]',
    techniques_json TEXT NOT NULL DEFAULT '[]',
    parent_id TEXT NOT NULL DEFAULT '',
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS investigation_events (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    challenge_id TEXT NOT NULL REFERENCES challenges(id) ON DELETE CASCADE,
    run_id TEXT NOT NULL DEFAULT '',
    kind TEXT NOT NULL,
    summary TEXT NOT NULL DEFAULT '',
    payload_json TEXT NOT NULL DEFAULT '{}',
    created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS stage_state (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    challenge_id TEXT NOT NULL REFERENCES challenges(id) ON DELETE CASCADE,
    run_id TEXT NOT NULL DEFAULT '',
    kind TEXT NOT NULL,
    key TEXT NOT NULL,
    value TEXT NOT NULL DEFAULT '',
    source TEXT NOT NULL DEFAULT '',
    stage TEXT NOT NULL DEFAULT '',
    status TEXT NOT NULL DEFAULT 'unverified',
    confidence REAL NOT NULL DEFAULT 0.7,
    proof TEXT NOT NULL DEFAULT '',
    metadata_json TEXT NOT NULL DEFAULT '{}',
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL,
    UNIQUE (challenge_id, kind, key)
);

CREATE TABLE IF NOT EXISTS model_outcomes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    profile TEXT NOT NULL,
    challenge_id TEXT NOT NULL DEFAULT '',
    task_type TEXT NOT NULL DEFAULT '',
    category TEXT NOT NULL DEFAULT '',
    complexity TEXT NOT NULL DEFAULT '',
    success INTEGER NOT NULL DEFAULT 0,
    tokens_in INTEGER NOT NULL DEFAULT 0,
    tokens_out INTEGER NOT NULL DEFAULT 0,
    duration_ms INTEGER NOT NULL DEFAULT 0,
    error TEXT NOT NULL DEFAULT '',
    created_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_attachments_challenge ON attachments(challenge_id);
CREATE INDEX IF NOT EXISTS idx_classifications_challenge ON classifications(challenge_id);
CREATE INDEX IF NOT EXISTS idx_runs_challenge ON runs(challenge_id);
CREATE INDEX IF NOT EXISTS idx_runs_status ON runs(status);
CREATE INDEX IF NOT EXISTS idx_steps_run ON steps(run_id);
CREATE INDEX IF NOT EXISTS idx_steps_dedup ON steps(challenge_id, dedup_key, status);
CREATE INDEX IF NOT EXISTS idx_findings_challenge ON findings(challenge_id);
CREATE INDEX IF NOT EXISTS idx_candidates_challenge ON candidates(challenge_id);
CREATE INDEX IF NOT EXISTS idx_verifications_challenge ON verifications(challenge_id);
CREATE INDEX IF NOT EXISTS idx_knowledge_category ON knowledge(category);
CREATE INDEX IF NOT EXISTS idx_stages_challenge ON stages(challenge_id);
CREATE INDEX IF NOT EXISTS idx_stages_campaign ON stages(campaign_id);
CREATE INDEX IF NOT EXISTS idx_campaigns_challenge ON campaigns(challenge_id);
CREATE INDEX IF NOT EXISTS idx_artifacts_challenge ON artifacts(challenge_id);
CREATE INDEX IF NOT EXISTS idx_artifacts_parent ON artifacts(parent_id);
CREATE INDEX IF NOT EXISTS idx_artifacts_sha ON artifacts(challenge_id, sha256);
CREATE INDEX IF NOT EXISTS idx_artifact_edges_challenge ON artifact_edges(challenge_id);
CREATE INDEX IF NOT EXISTS idx_hypotheses_challenge ON hypotheses(challenge_id);
CREATE INDEX IF NOT EXISTS idx_investigation_events_challenge ON investigation_events(challenge_id);
CREATE INDEX IF NOT EXISTS idx_stage_state_challenge ON stage_state(challenge_id);
CREATE INDEX IF NOT EXISTS idx_stage_state_status ON stage_state(challenge_id, status);
CREATE INDEX IF NOT EXISTS idx_model_outcomes_profile ON model_outcomes(profile);
"""

SCHEMA_VERSION = 3

STAGE_STATE_KINDS: tuple[str, ...] = (
    "scope", "credential", "key", "token", "cookie", "artifact", "path",
    "session", "capability", "finding", "hypothesis", "proof", "note", "other",
)
STAGE_STATE_STATUSES: tuple[str, ...] = (
    "unverified", "supported", "verified", "refuted", "superseded",
)


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def new_id(prefix: str) -> str:
    return f"{prefix}_{uuid.uuid4().hex[:10]}"


class Database:
    def __init__(self, path: Path) -> None:
        self.path = Path(path).expanduser().resolve()
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.initialize()

    @contextmanager
    def connect(self) -> Iterator[sqlite3.Connection]:
        conn = sqlite3.connect(self.path, timeout=10)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        conn.execute("PRAGMA busy_timeout = 10000")
        try:
            yield conn
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()

    def initialize(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.connect() as conn:
            conn.execute("PRAGMA journal_mode = WAL")
            conn.executescript(SCHEMA)
            self._migrate(conn)
            conn.execute(
                "INSERT OR REPLACE INTO meta(key, value) VALUES ('schema_version', ?)",
                (str(SCHEMA_VERSION),),
            )

    def _migrate(self, conn: sqlite3.Connection) -> None:
        """Apply idempotent schema upgrades.

        Two invariants are enforced here, both of which used to be only a
        convention in application code:

        1. at most one ``running`` row per challenge (partial unique index);
        2. stage identity is scoped to the campaign, so a second campaign on the
           same challenge cannot overwrite the first campaign's history.
        """
        # Collapse any duplicate active runs before adding the unique index.
        conn.execute(
            """UPDATE runs SET status = 'interrupted', finished_at = ?
               WHERE status = 'running'
                 AND EXISTS (
                     SELECT 1 FROM runs newer
                     WHERE newer.challenge_id = runs.challenge_id
                       AND newer.status = 'running'
                       AND (newer.started_at > runs.started_at
                            OR (newer.started_at = runs.started_at
                                AND newer.id > runs.id))
                 )""",
            (utc_now(),),
        )
        conn.execute(
            "CREATE UNIQUE INDEX IF NOT EXISTS idx_runs_one_active "
            "ON runs(challenge_id) WHERE status = 'running'"
        )

        if self._stages_keyed_by_challenge(conn):
            conn.execute(
                "UPDATE stages SET campaign_id = 'legacy:' || challenge_id "
                "WHERE campaign_id = ''"
            )
            conn.executescript(
                """
                DROP TABLE IF EXISTS stages_migrated;
                CREATE TABLE stages_migrated (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    challenge_id TEXT NOT NULL REFERENCES challenges(id) ON DELETE CASCADE,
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
                    UNIQUE (campaign_id, stage_index)
                );
                INSERT INTO stages_migrated (
                    id, challenge_id, campaign_id, stage_index, status, prompt,
                    fields_json, answer, duration_ms, error, created_at, updated_at
                )
                SELECT id, challenge_id, campaign_id, stage_index, status, prompt,
                       fields_json, answer, duration_ms, error, created_at, updated_at
                FROM stages;
                DROP TABLE stages;
                ALTER TABLE stages_migrated RENAME TO stages;
                CREATE INDEX IF NOT EXISTS idx_stages_challenge ON stages(challenge_id);
                CREATE INDEX IF NOT EXISTS idx_stages_campaign ON stages(campaign_id);
                """
            )

    @staticmethod
    def _stages_keyed_by_challenge(conn: sqlite3.Connection) -> bool:
        """True when ``stages`` still has UNIQUE(challenge_id, stage_index)."""
        for row in conn.execute("PRAGMA index_list('stages')").fetchall():
            if str(row["origin"]) != "u":
                continue
            name = str(row["name"]).replace('"', '""')
            columns = [
                str(info["name"])
                for info in conn.execute(f'PRAGMA index_info("{name}")').fetchall()
            ]
            if columns == ["challenge_id", "stage_index"]:
                return True
        return False

    # ---------------------------------------------------------------- challenges
    def create_challenge(
        self,
        *,
        name: str,
        description: str,
        category: str,
        flag_regex: str,
        target: str,
        source_url: str,
        platform_id: str,
        hints: list[str],
        workspace: Path,
        challenge_id: str = '',
    ) -> dict:
        challenge_id = challenge_id or new_id("ch")
        now = utc_now()
        with self.connect() as conn:
            conn.execute(
                """INSERT INTO challenges
                (id, name, description, category, flag_regex, target, source_url,
                 platform_id, hints_json, workspace, status, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'open', ?, ?)""",
                (
                    challenge_id,
                    name,
                    description,
                    category,
                    flag_regex,
                    target,
                    source_url,
                    platform_id,
                    json.dumps(hints),
                    str(workspace),
                    now,
                    now,
                ),
            )
        return self.get_challenge(challenge_id) or {}

    def get_challenge(self, challenge_id: str) -> dict | None:
        with self.connect() as conn:
            row = conn.execute(
                "SELECT * FROM challenges WHERE id = ?", (challenge_id,)
            ).fetchone()
        return self._row(row) if row else None

    def list_challenges(self, limit: int = 50) -> list[dict]:
        with self.connect() as conn:
            rows = conn.execute(
                "SELECT * FROM challenges ORDER BY created_at DESC LIMIT ?", (limit,)
            ).fetchall()
        return [self._row(row) for row in rows]

    def delete_challenge(self, challenge_id: str) -> bool:
        with self.connect() as conn:
            cur = conn.execute("DELETE FROM challenges WHERE id = ?", (challenge_id,))
        return cur.rowcount > 0

    def set_challenge_category(self, challenge_id: str, category: str) -> None:
        with self.connect() as conn:
            conn.execute(
                "UPDATE challenges SET category = ?, updated_at = ? WHERE id = ?",
                (category, utc_now(), challenge_id),
            )

    def set_challenge_platform_id(self, challenge_id: str, platform_id: str) -> None:
        with self.connect() as conn:
            conn.execute(
                "UPDATE challenges SET platform_id = ?, updated_at = ? WHERE id = ?",
                (platform_id, utc_now(), challenge_id),
            )

    # ---------------------------------------------------------------- attachments
    def add_attachment(
        self,
        challenge_id: str,
        *,
        name: str,
        stored_path: str,
        sha256: str,
        size: int,
        kind: str = "",
    ) -> dict:
        with self.connect() as conn:
            cur = conn.execute(
                """INSERT INTO attachments
                (challenge_id, name, stored_path, sha256, size, kind, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?)""",
                (challenge_id, name, stored_path, sha256, size, kind, utc_now()),
            )
            row = conn.execute(
                "SELECT * FROM attachments WHERE id = ?", (cur.lastrowid,)
            ).fetchone()
        return self._row(row)

    def list_attachments(self, challenge_id: str) -> list[dict]:
        with self.connect() as conn:
            rows = conn.execute(
                "SELECT * FROM attachments WHERE challenge_id = ? ORDER BY id",
                (challenge_id,),
            ).fetchall()
        return [self._row(row) for row in rows]

    # ---------------------------------------------------------------- classification
    def save_classification(self, challenge_id: str, result: dict) -> None:
        with self.connect() as conn:
            conn.execute(
                """INSERT INTO classifications
                (challenge_id, primary_category, secondary_json, confidence,
                 complexity, complexity_score, signals_json, rationale, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                (
                    challenge_id,
                    result["primary"],
                    json.dumps(result.get("secondary", [])),
                    result.get("confidence", 0.0),
                    result.get("complexity", "medium"),
                    result.get("complexity_score", 0),
                    json.dumps(result.get("signals", [])),
                    result.get("rationale", ""),
                    utc_now(),
                ),
            )
            conn.execute(
                "UPDATE challenges SET category = ?, updated_at = ? WHERE id = ?",
                (result["primary"], utc_now(), challenge_id),
            )

    def latest_classification(self, challenge_id: str) -> dict | None:
        with self.connect() as conn:
            row = conn.execute(
                "SELECT * FROM classifications WHERE challenge_id = ? "
                "ORDER BY id DESC LIMIT 1",
                (challenge_id,),
            ).fetchone()
        if not row:
            return None
        item = self._row(row)
        # The planner and retrieval layers use ``primary``; the persisted
        # column is ``primary_category``. Keep both so existing callers (for
        # example writeup export) continue to work.
        item["primary"] = str(item.get("primary_category") or "misc")
        item["secondary"] = json.loads(item.pop("secondary_json"))
        item["signals"] = json.loads(item.pop("signals_json"))
        return item

    # ---------------------------------------------------------------- runs
    def create_run(
        self, challenge_id: str, *, mode: str, budget: dict
    ) -> dict:
        run_id = new_id("run")
        now = utc_now()
        with self.connect() as conn:
            conn.execute(
                """INSERT INTO runs
                (id, challenge_id, mode, status, budget_json, progress_json,
                 result_json, started_at, heartbeat_at)
                VALUES (?, ?, ?, 'running', ?, '{}', '{}', ?, ?)""",
                (run_id, challenge_id, mode, json.dumps(budget), now, now),
            )
        return self.get_run(run_id) or {}

    def claim_run(
        self, challenge_id: str, *, mode: str, budget: dict
    ) -> tuple[dict, bool]:
        """Atomically claim the single active-run slot for a challenge.

        Returns ``(run, created)``. ``created`` is ``False`` when another caller
        already holds the slot; the existing run is returned instead. The
        partial unique index ``idx_runs_one_active`` makes the claim atomic even
        across processes, so a check-then-insert race cannot start two engines.
        """
        run_id = new_id("run")
        now = utc_now()
        with self.connect() as conn:
            conn.execute("BEGIN IMMEDIATE")
            row = conn.execute(
                "SELECT * FROM runs WHERE challenge_id = ? AND status = 'running' "
                "ORDER BY started_at DESC LIMIT 1",
                (challenge_id,),
            ).fetchone()
            if row is not None:
                return self._json_row(row, ("budget_json", "progress_json", "result_json")), False
            try:
                conn.execute(
                    """INSERT INTO runs
                    (id, challenge_id, mode, status, budget_json, progress_json,
                     result_json, started_at, heartbeat_at)
                    VALUES (?, ?, ?, 'running', ?, '{}', '{}', ?, ?)""",
                    (run_id, challenge_id, mode, json.dumps(budget), now, now),
                )
            except sqlite3.IntegrityError:
                row = conn.execute(
                    "SELECT * FROM runs WHERE challenge_id = ? AND status = 'running' "
                    "ORDER BY started_at DESC LIMIT 1",
                    (challenge_id,),
                ).fetchone()
                if row is None:
                    raise
                return self._json_row(row, ("budget_json", "progress_json", "result_json")), False
        return self.get_run(run_id) or {}, True

    def get_run(self, run_id: str) -> dict | None:
        with self.connect() as conn:
            row = conn.execute("SELECT * FROM runs WHERE id = ?", (run_id,)).fetchone()
        return self._json_row(row, ("budget_json", "progress_json", "result_json"))

    def active_run(self, challenge_id: str) -> dict | None:
        with self.connect() as conn:
            row = conn.execute(
                "SELECT * FROM runs WHERE challenge_id = ? AND status = 'running' "
                "ORDER BY started_at DESC LIMIT 1",
                (challenge_id,),
            ).fetchone()
        return self._json_row(row, ("budget_json", "progress_json", "result_json"))

    def list_runs(self, challenge_id: str, limit: int = 20) -> list[dict]:
        with self.connect() as conn:
            rows = conn.execute(
                "SELECT * FROM runs WHERE challenge_id = ? ORDER BY started_at DESC LIMIT ?",
                (challenge_id, limit),
            ).fetchall()
        return [
            self._json_row(row, ("budget_json", "progress_json", "result_json"))
            for row in rows
        ]

    def update_run(
        self,
        run_id: str,
        *,
        status: str | None = None,
        progress: dict | None = None,
        result: dict | None = None,
        heartbeat: bool = True,
    ) -> None:
        fields = []
        values: list[Any] = []
        if status is not None:
            fields.append("status = ?")
            values.append(status)
            if status != "running":
                fields.append("finished_at = ?")
                values.append(utc_now())
        if progress is not None:
            fields.append("progress_json = ?")
            values.append(json.dumps(progress))
        if result is not None:
            fields.append("result_json = ?")
            values.append(json.dumps(result))
        if heartbeat:
            fields.append("heartbeat_at = ?")
            values.append(utc_now())
        values.append(run_id)
        with self.connect() as conn:
            conn.execute(f"UPDATE runs SET {', '.join(fields)} WHERE id = ?", values)

    def request_stop(self, run_id: str) -> bool:
        with self.connect() as conn:
            cur = conn.execute(
                "UPDATE runs SET stop_requested = 1, heartbeat_at = ? "
                "WHERE id = ? AND status = 'running'",
                (utc_now(), run_id),
            )
        return cur.rowcount > 0

    def stop_requested(self, run_id: str) -> bool:
        with self.connect() as conn:
            row = conn.execute(
                "SELECT stop_requested FROM runs WHERE id = ?", (run_id,)
            ).fetchone()
        return bool(row and row["stop_requested"])

    def recover_interrupted_runs(self, max_age_seconds: int = 600) -> int:
        """Mark only stale running rows interrupted.

        A second short-lived process (doctor, MCP catalog listing) must not
        cancel a run whose owner is still heartbeating. Older rows are safe to
        recover since the owning process is gone.
        """
        cutoff = datetime.now(timezone.utc).timestamp() - max_age_seconds
        cutoff_iso = datetime.fromtimestamp(cutoff, tz=timezone.utc).isoformat()
        with self.connect() as conn:
            cur = conn.execute(
                "UPDATE runs SET status = 'interrupted', finished_at = ? "
                "WHERE status = 'running' AND heartbeat_at < ?",
                (utc_now(), cutoff_iso),
            )
        return cur.rowcount

    # ---------------------------------------------------------------- steps
    def add_step(
        self,
        run_id: str,
        challenge_id: str,
        technique_id: str,
        *,
        title: str = "",
        priority: int = 50,
        attempt: int = 1,
        dedup_key: str = "",
    ) -> int:
        with self.connect() as conn:
            cur = conn.execute(
                """INSERT INTO steps
                (run_id, challenge_id, technique_id, title, priority, attempt,
                 dedup_key, started_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
                (
                    run_id,
                    challenge_id,
                    technique_id,
                    title,
                    priority,
                    attempt,
                    dedup_key,
                    utc_now(),
                ),
            )
        return int(cur.lastrowid)

    def finish_step(
        self,
        step_id: int,
        *,
        status: str,
        result: dict,
        summary: str = "",
        error: str = "",
        duration_ms: int = 0,
    ) -> None:
        with self.connect() as conn:
            conn.execute(
                """UPDATE steps SET status = ?, output_json = ?, summary = ?,
                error = ?, duration_ms = ?, finished_at = ? WHERE id = ?""",
                (
                    status,
                    json.dumps(result),
                    summary[:4000],
                    error[:4000],
                    duration_ms,
                    utc_now(),
                    step_id,
                ),
            )

    def list_steps(self, run_id: str) -> list[dict]:
        with self.connect() as conn:
            rows = conn.execute(
                "SELECT * FROM steps WHERE run_id = ? ORDER BY id", (run_id,)
            ).fetchall()
        return [
            self._json_row(row, ("output_json",)) for row in rows
        ]

    def add_manual_step(
        self,
        challenge_id: str,
        *,
        phase: str = "",
        title: str = "",
        action: str = "",
        command: str = "",
        output: str = "",
        status: str = "success",
        evidence: list[dict] | None = None,
        duration_ms: int = 0,
    ) -> int:
        """Persist a human/agent analysis step that is not tied to a solve run."""
        with self.connect() as conn:
            cur = conn.execute(
                """INSERT INTO manual_steps
                (challenge_id, phase, title, action, command, output, status,
                 evidence_json, duration_ms, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                (
                    challenge_id,
                    phase[:40],
                    title[:500],
                    action[:4000],
                    command[:4000],
                    output[:8000],
                    status[:40],
                    json.dumps(evidence or []),
                    int(duration_ms),
                    utc_now(),
                ),
            )
        return int(cur.lastrowid)

    def list_manual_steps(self, challenge_id: str) -> list[dict]:
        with self.connect() as conn:
            rows = conn.execute(
                "SELECT * FROM manual_steps WHERE challenge_id = ? ORDER BY id",
                (challenge_id,),
            ).fetchall()
        return [self._json_row(row, ("evidence_json",)) for row in rows]

    def has_failed_dedup(self, challenge_id: str, dedup_key: str) -> bool:
        with self.connect() as conn:
            row = conn.execute(
                "SELECT 1 FROM steps WHERE challenge_id = ? AND dedup_key = ? "
                "AND status IN ('failed', 'timeout') LIMIT 1",
                (challenge_id, dedup_key),
            ).fetchone()
        return row is not None

    # ---------------------------------------------------------------- findings
    def add_finding(
        self,
        challenge_id: str,
        *,
        kind: str,
        value: str,
        source: str = "",
        confidence: float = 0.5,
        metadata: dict | None = None,
        run_id: str = "",
    ) -> int | None:
        with self.connect() as conn:
            cur = conn.execute(
                """INSERT OR IGNORE INTO findings
                (challenge_id, run_id, kind, value, source, confidence,
                 metadata_json, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
                (
                    challenge_id,
                    run_id,
                    kind,
                    value[:4000],
                    source[:1000],
                    confidence,
                    json.dumps(metadata or {}),
                    utc_now(),
                ),
            )
            return int(cur.lastrowid) if cur.rowcount else None

    def list_findings(
        self, challenge_id: str, limit: int = 200, kind: str = ""
    ) -> list[dict]:
        with self.connect() as conn:
            if kind:
                rows = conn.execute(
                    "SELECT * FROM findings WHERE challenge_id = ? AND kind = ? "
                    "ORDER BY id DESC LIMIT ?",
                    (challenge_id, kind, limit),
                ).fetchall()
            else:
                rows = conn.execute(
                    "SELECT * FROM findings WHERE challenge_id = ? "
                    "ORDER BY id DESC LIMIT ?",
                    (challenge_id, limit),
                ).fetchall()
        return [
            self._json_row(row, ("metadata_json",)) for row in rows
        ]

    # ---------------------------------------------------------------- candidates
    def add_candidate(
        self,
        challenge_id: str,
        *,
        value: str,
        source: str = "",
        method: str = "",
        confidence: float = 0.5,
        evidence: list[dict] | None = None,
        run_id: str = "",
    ) -> dict:
        now = utc_now()
        evidence = evidence or []
        with self.connect() as conn:
            cur = conn.execute(
                """INSERT OR IGNORE INTO candidates
                (challenge_id, run_id, value, status, confidence, source,
                 method, evidence_json, created_at, updated_at)
                VALUES (?, ?, ?, 'candidate', ?, ?, ?, ?, ?, ?)""",
                (
                    challenge_id,
                    run_id,
                    value,
                    confidence,
                    source,
                    method,
                    json.dumps(evidence),
                    now,
                    now,
                ),
            )
            row = conn.execute(
                "SELECT * FROM candidates WHERE challenge_id = ? AND value = ?",
                (challenge_id, value),
            ).fetchone()
            if cur.rowcount == 0 and row is not None:
                old = self._row(row)
                seen = set()
                merged = []
                for ref in json.loads(old["evidence_json"]) + evidence:
                    key = (ref.get("type"), ref.get("source"), ref.get("offset"), ref.get("method"))
                    if key not in seen:
                        seen.add(key)
                        merged.append(ref)
                confidence = max(confidence, float(old["confidence"]))
                conn.execute(
                    """UPDATE candidates SET confidence = ?, evidence_json = ?,
                    source = ?, method = ?, updated_at = ? WHERE id = ?""",
                    (
                        confidence,
                        json.dumps(merged[-50:]),
                        source or old["source"],
                        method or old["method"],
                        now,
                        old["id"],
                    ),
                )
                row = conn.execute(
                    "SELECT * FROM candidates WHERE id = ?", (old["id"],)
                ).fetchone()
        return self._json_row(row, ("evidence_json",))

    def set_candidate_status(
        self, challenge_id: str, value: str, status: str, confidence: float
    ) -> None:
        with self.connect() as conn:
            conn.execute(
                "UPDATE candidates SET status = ?, confidence = ?, updated_at = ? "
                "WHERE challenge_id = ? AND value = ?",
                (status, confidence, utc_now(), challenge_id, value),
            )

    def get_candidate(self, challenge_id: str, value: str) -> dict | None:
        with self.connect() as conn:
            row = conn.execute(
                "SELECT * FROM candidates WHERE challenge_id = ? AND value = ?",
                (challenge_id, value),
            ).fetchone()
        return self._json_row(row, ("evidence_json",))

    def list_candidates(self, challenge_id: str) -> list[dict]:
        with self.connect() as conn:
            rows = conn.execute(
                "SELECT * FROM candidates WHERE challenge_id = ? "
                "ORDER BY confidence DESC, id",
                (challenge_id,),
            ).fetchall()
        rank = {"verified": 0, "strong_candidate": 1, "candidate": 2, "rejected": 3}
        items = [self._json_row(row, ("evidence_json",)) for row in rows]
        return sorted(items, key=lambda item: (rank.get(item["status"], 2), -item["confidence"]))

    def latest_verified(self, challenge_id: str) -> dict | None:
        with self.connect() as conn:
            row = conn.execute(
                "SELECT * FROM candidates WHERE challenge_id = ? AND status = 'verified' "
                "ORDER BY updated_at DESC LIMIT 1",
                (challenge_id,),
            ).fetchone()
        return self._json_row(row, ("evidence_json",))

    # ---------------------------------------------------------------- verifications
    def add_verification(
        self,
        challenge_id: str,
        *,
        candidate: str,
        status: str,
        reason: str,
        confidence: float,
        source: str = "",
        method: str = "",
        platform: str = "",
        platform_status: str = "",
        evidence: list[dict] | None = None,
    ) -> int:
        with self.connect() as conn:
            cur = conn.execute(
                """INSERT INTO verifications
                (challenge_id, candidate, status, reason, confidence, source,
                 method, platform, platform_status, evidence_json, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                (
                    challenge_id,
                    candidate,
                    status,
                    reason,
                    confidence,
                    source,
                    method,
                    platform,
                    platform_status,
                    json.dumps(evidence or []),
                    utc_now(),
                ),
            )
            if status in ("verified", "strong_candidate", "candidate", "rejected"):
                conn.execute(
                    "UPDATE candidates SET status = ?, confidence = ?, updated_at = ? "
                    "WHERE challenge_id = ? AND value = ?",
                    (status, confidence, utc_now(), challenge_id, candidate),
                )
        return int(cur.lastrowid)

    def list_verifications(self, challenge_id: str, limit: int = 50) -> list[dict]:
        with self.connect() as conn:
            rows = conn.execute(
                "SELECT * FROM verifications WHERE challenge_id = ? "
                "ORDER BY id DESC LIMIT ?",
                (challenge_id, limit),
            ).fetchall()
        return [self._json_row(row, ("evidence_json",)) for row in rows]

    # ---------------------------------------------------------------- stages
    def upsert_stage(
        self,
        challenge_id: str,
        stage_index: int,
        *,
        campaign_id: str = "",
        status: str = "pending",
        prompt: str = "",
        fields: dict | None = None,
        answer: str = "",
        duration_ms: int = 0,
        error: str = "",
    ) -> dict:
        now = utc_now()
        # A stage without an explicit campaign belongs to a synthetic legacy
        # campaign so it still has an isolated identity.
        campaign_key = campaign_id or f"legacy:{challenge_id}"
        with self.connect() as conn:
            conn.execute(
                """INSERT INTO stages
                (challenge_id, campaign_id, stage_index, status, prompt,
                 fields_json, answer, duration_ms, error, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(campaign_id, stage_index) DO UPDATE SET
                    challenge_id = excluded.challenge_id,
                    status = excluded.status,
                    prompt = excluded.prompt,
                    fields_json = excluded.fields_json,
                    answer = excluded.answer,
                    duration_ms = excluded.duration_ms,
                    error = excluded.error,
                    updated_at = excluded.updated_at""",
                (
                    challenge_id,
                    campaign_key,
                    int(stage_index),
                    status,
                    prompt[:20000],
                    json.dumps(fields or {}),
                    answer[:10000],
                    max(0, int(duration_ms)),
                    error[:2000],
                    now,
                    now,
                ),
            )
            row = conn.execute(
                "SELECT * FROM stages WHERE campaign_id = ? AND stage_index = ?",
                (campaign_key, int(stage_index)),
            ).fetchone()
        return self._json_row(row, ("fields_json",))  # type: ignore[return-value]

    def get_stage(
        self, challenge_id: str, stage_index: int, *, campaign_id: str = ""
    ) -> dict | None:
        sql = "SELECT * FROM stages WHERE challenge_id = ? AND stage_index = ?"
        params: list[Any] = [challenge_id, int(stage_index)]
        if campaign_id:
            sql += " AND campaign_id = ?"
            params.append(campaign_id)
        sql += " ORDER BY id DESC LIMIT 1"
        with self.connect() as conn:
            row = conn.execute(sql, params).fetchone()
        return self._json_row(row, ("fields_json",))

    def list_stages(
        self, challenge_id: str, *, campaign_id: str = "", limit: int = 200
    ) -> list[dict]:
        sql = "SELECT * FROM stages WHERE challenge_id = ?"
        params: list[Any] = [challenge_id]
        if campaign_id:
            sql += " AND campaign_id = ?"
            params.append(campaign_id)
        sql += " ORDER BY stage_index LIMIT ?"
        params.append(max(1, min(int(limit), 1000)))
        with self.connect() as conn:
            rows = conn.execute(sql, params).fetchall()
        return [self._json_row(row, ("fields_json",)) for row in rows]

    # ---------------------------------------------------------------- campaigns
    def create_campaign(
        self,
        challenge_id: str,
        *,
        stages_total: int = 0,
        campaign_id: str = "",
    ) -> dict:
        campaign_id = campaign_id or new_id("camp")
        now = utc_now()
        with self.connect() as conn:
            conn.execute(
                """INSERT INTO campaigns
                (id, challenge_id, status, stages_total, stages_done, flag,
                 error, transcript_json, started_at, finished_at)
                VALUES (?, ?, 'running', ?, 0, '', '', '[]', ?, '')""",
                (campaign_id, challenge_id, max(0, int(stages_total)), now),
            )
        return self.get_campaign(campaign_id) or {}

    def get_campaign(self, campaign_id: str) -> dict | None:
        with self.connect() as conn:
            row = conn.execute(
                "SELECT * FROM campaigns WHERE id = ?", (campaign_id,)
            ).fetchone()
        return self._json_row(row, ("transcript_json",))

    def update_campaign(
        self,
        campaign_id: str,
        *,
        status: str | None = None,
        stages_total: int | None = None,
        stages_done: int | None = None,
        flag: str | None = None,
        error: str | None = None,
        transcript: list | None = None,
    ) -> dict | None:
        fields: list[str] = []
        params: list[Any] = []
        if status is not None:
            fields.append("status = ?")
            params.append(status)
        if stages_total is not None:
            fields.append("stages_total = ?")
            params.append(max(0, int(stages_total)))
        if stages_done is not None:
            fields.append("stages_done = ?")
            params.append(max(0, int(stages_done)))
        if flag is not None:
            fields.append("flag = ?")
            params.append(flag[:10000])
        if error is not None:
            fields.append("error = ?")
            params.append(error[:4000])
        if transcript is not None:
            fields.append("transcript_json = ?")
            params.append(json.dumps(transcript[-500:]))
        if status in ("done", "failed", "stopped"):
            fields.append("finished_at = ?")
            params.append(utc_now())
        if not fields:
            return self.get_campaign(campaign_id)
        params.append(campaign_id)
        with self.connect() as conn:
            conn.execute(
                f"UPDATE campaigns SET {', '.join(fields)} WHERE id = ?", params
            )
        return self.get_campaign(campaign_id)

    def list_campaigns(
        self, challenge_id: str = "", limit: int = 20
    ) -> list[dict]:
        sql = "SELECT * FROM campaigns"
        params: list[Any] = []
        if challenge_id:
            sql += " WHERE challenge_id = ?"
            params.append(challenge_id)
        sql += " ORDER BY started_at DESC LIMIT ?"
        params.append(max(1, min(int(limit), 200)))
        with self.connect() as conn:
            rows = conn.execute(sql, params).fetchall()
        return [self._json_row(row, ("transcript_json",)) for row in rows]

    def recover_interrupted_campaigns(self, active_ids: set[str] | None = None) -> int:
        """Mark campaigns left ``running`` by a previous process as interrupted.

        Worker threads, sockets, and stop events are process-local, so a
        persisted ``running`` campaign that this process does not own can never
        resume and cannot be stopped through the API. Marking it explicitly is
        better than leaving a permanently ``running`` row.
        """
        keep = {str(item) for item in (active_ids or set()) if item}
        now = utc_now()
        with self.connect() as conn:
            rows = conn.execute(
                "SELECT id FROM campaigns WHERE status = 'running'"
            ).fetchall()
            stale = [str(row["id"]) for row in rows if str(row["id"]) not in keep]
            for campaign_id in stale:
                conn.execute(
                    "UPDATE campaigns SET status = 'interrupted', error = ?, "
                    "finished_at = ? WHERE id = ?",
                    ("process restarted before the campaign finished", now, campaign_id),
                )
        return len(stale)

    # ---------------------------------------------------------------- knowledge
    def upsert_knowledge(
        self,
        *,
        kind: str,
        key: str,
        value: dict,
        category: str = "",
        success: bool | None = None,
    ) -> None:
        with self.connect() as conn:
            row = conn.execute(
                "SELECT id FROM knowledge WHERE kind = ? AND key = ?", (kind, key)
            ).fetchone()
            now = utc_now()
            if row:
                conn.execute(
                    """UPDATE knowledge SET value_json = ?, category = ?,
                    successes = successes + ?, failures = failures + ?,
                    updated_at = ? WHERE id = ?""",
                    (
                        json.dumps(value),
                        category,
                        1 if success is True else 0,
                        1 if success is False else 0,
                        now,
                        row["id"],
                    ),
                )
            else:
                conn.execute(
                    """INSERT INTO knowledge
                    (kind, key, value_json, category, successes, failures, updated_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?)""",
                    (
                        kind,
                        key,
                        json.dumps(value),
                        category,
                        1 if success is True else 0,
                        1 if success is False else 0,
                        now,
                    ),
                )

    def search_knowledge(self, query: str, category: str = "", limit: int = 20) -> list[dict]:
        like = f"%{query.strip()}%"
        fetch_limit = max(limit * 4, limit + 10)
        with self.connect() as conn:
            if category:
                rows = conn.execute(
                    "SELECT * FROM knowledge WHERE (key LIKE ? OR value_json LIKE ?) "
                    "AND category = ? ORDER BY successes DESC, updated_at DESC LIMIT ?",
                    (like, like, category, fetch_limit),
                ).fetchall()
            else:
                rows = conn.execute(
                    "SELECT * FROM knowledge WHERE key LIKE ? OR value_json LIKE ? "
                    "ORDER BY successes DESC, updated_at DESC LIMIT ?",
                    (like, like, fetch_limit),
                ).fetchall()
        items = [self._json_row(row, ("value_json",)) for row in rows]

        def rank(item: dict) -> tuple:
            data = item.get("value_json") or {}
            status = str(
                data.get("validation_status")
                or (data.get("verification") or {}).get("status")
                or ""
            ).lower()
            validated = 1 if status in ("verified", "tested", "partially_verified") else 0
            source = data.get("source") or {}
            local = 1 if str(source.get("repository") or "").lower() == "local" else 0
            return (validated, local, int(item.get("successes") or 0), str(item.get("updated_at") or ""))

        items.sort(key=rank, reverse=True)
        seen: set[str] = set()
        result: list[dict] = []
        for item in items:
            data = item.get("value_json") or {}
            title = str(data.get("name") or data.get("title") or item.get("key") or "").strip().lower()
            if title and title in seen:
                continue
            if title:
                seen.add(title)
            result.append(item)
            if len(result) >= limit:
                break
        return result

    def technique_stats(self, category: str = "", limit: int = 50) -> list[dict]:
        with self.connect() as conn:
            if category:
                rows = conn.execute(
                    "SELECT * FROM knowledge WHERE kind = 'technique' AND category = ? "
                    "ORDER BY successes DESC LIMIT ?",
                    (category, limit),
                ).fetchall()
            else:
                rows = conn.execute(
                    "SELECT * FROM knowledge WHERE kind = 'technique' "
                    "ORDER BY successes DESC LIMIT ?",
                    (limit,),
                ).fetchall()
        return [self._json_row(row, ("value_json",)) for row in rows]

    # ---------------------------------------------------------------- cache
    def cache_get(self, key: str) -> Any | None:
        with self.connect() as conn:
            row = conn.execute(
                "SELECT value_json FROM cache WHERE key = ?", (key,)
            ).fetchone()
        return json.loads(row["value_json"]) if row else None

    def cache_set(self, key: str, value: Any) -> None:
        with self.connect() as conn:
            conn.execute(
                "INSERT OR REPLACE INTO cache(key, value_json, created_at) VALUES (?, ?, ?)",
                (key, json.dumps(value), utc_now()),
            )

    # ---------------------------------------------------------------- resume / failures
    def has_succeeded_dedup(self, challenge_id: str, dedup_key: str) -> bool:
        """True when a technique already completed successfully on this evidence."""
        if not dedup_key:
            return False
        with self.connect() as conn:
            row = conn.execute(
                "SELECT 1 FROM steps WHERE challenge_id = ? AND dedup_key = ? "
                "AND status IN ('ok', 'success') LIMIT 1",
                (challenge_id, dedup_key),
            ).fetchone()
        return row is not None

    def list_failed_steps(self, challenge_id: str, limit: int = 200) -> list[dict]:
        with self.connect() as conn:
            rows = conn.execute(
                "SELECT * FROM steps WHERE challenge_id = ? "
                "AND status IN ('failed', 'timeout') ORDER BY id DESC LIMIT ?",
                (challenge_id, limit),
            ).fetchall()
        return [self._json_row(row, ("output_json",)) for row in rows]

    def list_steps_for_challenge(self, challenge_id: str, limit: int = 500) -> list[dict]:
        with self.connect() as conn:
            rows = conn.execute(
                "SELECT * FROM steps WHERE challenge_id = ? ORDER BY id DESC LIMIT ?",
                (challenge_id, limit),
            ).fetchall()
        return [self._json_row(row, ("output_json",)) for row in rows]

    # ---------------------------------------------------------------- investigation: artifacts
    def add_artifact(
        self,
        challenge_id: str,
        *,
        name: str,
        path: str,
        sha256: str = "",
        size: int = 0,
        kind: str = "",
        mime: str = "",
        parent_id: str = "",
        relation: str = "",
        origin: str = "attachment",
        depth: int = 0,
        metadata: dict | None = None,
        scan_status: str = "discovered",
        artifact_id: str = "",
    ) -> dict:
        now = utc_now()
        with self.connect() as conn:
            existing = conn.execute(
                "SELECT * FROM artifacts WHERE challenge_id = ? AND path = ?",
                (challenge_id, path),
            ).fetchone()
            if existing is not None:
                row = existing
                if metadata:
                    merged = dict(self._json_row(row, ("metadata_json",))["metadata_json"])
                    merged.update(metadata)
                    conn.execute(
                        "UPDATE artifacts SET metadata_json = ?, updated_at = ? WHERE id = ?",
                        (json.dumps(merged), now, row["id"]),
                    )
                    row = conn.execute(
                        "SELECT * FROM artifacts WHERE id = ?", (row["id"],)
                    ).fetchone()
                return self._json_row(row, ("metadata_json", "scan_json"))
            item_id = artifact_id or new_id("art")
            conn.execute(
                """INSERT INTO artifacts
                (id, challenge_id, name, path, sha256, size, kind, mime, parent_id,
                 relation, origin, depth, scan_status, scan_json, metadata_json,
                 created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, '{}', ?, ?, ?)""",
                (
                    item_id, challenge_id, name[:500], path[:4000], sha256, int(size),
                    kind[:80], mime[:120], parent_id, relation[:80], origin[:40],
                    int(depth), scan_status, json.dumps(metadata or {}), now, now,
                ),
            )
            row = conn.execute("SELECT * FROM artifacts WHERE id = ?", (item_id,)).fetchone()
        return self._json_row(row, ("metadata_json", "scan_json"))

    def get_artifact(self, artifact_id: str) -> dict | None:
        with self.connect() as conn:
            row = conn.execute(
                "SELECT * FROM artifacts WHERE id = ?", (artifact_id,)
            ).fetchone()
        return self._json_row(row, ("metadata_json", "scan_json"))

    def list_artifacts(
        self,
        challenge_id: str,
        *,
        scan_status: str = "",
        parent_id: str | None = None,
        limit: int = 2000,
    ) -> list[dict]:
        clauses = ["challenge_id = ?"]
        params: list[Any] = [challenge_id]
        if scan_status:
            clauses.append("scan_status = ?")
            params.append(scan_status)
        if parent_id is not None:
            clauses.append("parent_id = ?")
            params.append(parent_id)
        params.append(limit)
        with self.connect() as conn:
            rows = conn.execute(
                f"SELECT * FROM artifacts WHERE {' AND '.join(clauses)} "
                "ORDER BY depth, created_at, name LIMIT ?",
                params,
            ).fetchall()
        return [self._json_row(row, ("metadata_json", "scan_json")) for row in rows]

    def update_artifact(self, artifact_id: str, *, metadata: dict | None = None,
                        scan: dict | None = None, **fields: Any) -> dict | None:
        allowed = {
            "name", "path", "sha256", "size", "kind", "mime", "parent_id",
            "relation", "origin", "depth", "scan_status",
        }
        updates: list[str] = []
        params: list[Any] = []
        for key, value in fields.items():
            if key in allowed:
                updates.append(f"{key} = ?")
                params.append(value)
        if metadata is not None:
            updates.append("metadata_json = ?")
            params.append(json.dumps(metadata))
        if scan is not None:
            updates.append("scan_json = ?")
            params.append(json.dumps(scan))
        updates.append("updated_at = ?")
        params.append(utc_now())
        params.append(artifact_id)
        with self.connect() as conn:
            conn.execute(
                f"UPDATE artifacts SET {', '.join(updates)} WHERE id = ?", params
            )
            row = conn.execute(
                "SELECT * FROM artifacts WHERE id = ?", (artifact_id,)
            ).fetchone()
        return self._json_row(row, ("metadata_json", "scan_json"))

    def add_artifact_edge(
        self,
        challenge_id: str,
        *,
        src_id: str,
        dst_id: str,
        relation: str,
        detail: dict | None = None,
    ) -> int:
        with self.connect() as conn:
            conn.execute(
                """INSERT OR IGNORE INTO artifact_edges
                (challenge_id, src_id, dst_id, relation, detail_json, created_at)
                VALUES (?, ?, ?, ?, ?, ?)""",
                (challenge_id, src_id, dst_id, relation, json.dumps(detail or {}), utc_now()),
            )
            row = conn.execute(
                "SELECT id FROM artifact_edges WHERE src_id = ? AND dst_id = ? AND relation = ?",
                (src_id, dst_id, relation),
            ).fetchone()
        return int(row["id"]) if row else 0

    def list_artifact_edges(self, challenge_id: str, limit: int = 5000) -> list[dict]:
        with self.connect() as conn:
            rows = conn.execute(
                "SELECT * FROM artifact_edges WHERE challenge_id = ? ORDER BY id LIMIT ?",
                (challenge_id, limit),
            ).fetchall()
        return [self._json_row(row, ("detail_json",)) for row in rows]

    # ---------------------------------------------------------------- investigation: hypotheses
    def add_hypothesis(
        self,
        challenge_id: str,
        *,
        title: str,
        description: str = "",
        category: str = "",
        status: str = "open",
        confidence: float = 0.5,
        evidence: list[dict] | None = None,
        techniques: list[str] | None = None,
        parent_id: str = "",
        run_id: str = "",
        hypothesis_id: str = "",
    ) -> dict:
        now = utc_now()
        item_id = hypothesis_id or new_id("hyp")
        with self.connect() as conn:
            existing = conn.execute(
                "SELECT * FROM hypotheses WHERE challenge_id = ? AND lower(title) = lower(?)",
                (challenge_id, title),
            ).fetchone()
            if existing is not None:
                return self._json_row(existing, ("evidence_json", "techniques_json")) or {}
            conn.execute(
                """INSERT INTO hypotheses
                (id, challenge_id, run_id, title, description, category, status,
                 confidence, evidence_json, techniques_json, parent_id,
                 created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                (
                    item_id, challenge_id, run_id, title[:500], description[:4000],
                    category[:60], status, float(confidence), json.dumps(evidence or []),
                    json.dumps(techniques or []), parent_id, now, now,
                ),
            )
            row = conn.execute("SELECT * FROM hypotheses WHERE id = ?", (item_id,)).fetchone()
        return self._json_row(row, ("evidence_json", "techniques_json")) or {}

    def get_hypothesis(self, hypothesis_id: str) -> dict | None:
        with self.connect() as conn:
            row = conn.execute(
                "SELECT * FROM hypotheses WHERE id = ?", (hypothesis_id,)
            ).fetchone()
        return self._json_row(row, ("evidence_json", "techniques_json"))

    def update_hypothesis(self, hypothesis_id: str, **fields: Any) -> dict | None:
        allowed = {"status", "confidence", "title", "description", "category", "parent_id"}
        updates: list[str] = []
        params: list[Any] = []
        for key, value in fields.items():
            if key in allowed:
                updates.append(f"{key} = ?")
                params.append(value)
        current = self.get_hypothesis(hypothesis_id)
        if current is None:
            return None
        if "evidence" in fields and isinstance(fields["evidence"], list):
            updates.append("evidence_json = ?")
            params.append(json.dumps(fields["evidence"][-100:]))
        if "techniques" in fields and isinstance(fields["techniques"], list):
            updates.append("techniques_json = ?")
            params.append(json.dumps(fields["techniques"][:50]))
        updates.append("updated_at = ?")
        params.append(utc_now())
        params.append(hypothesis_id)
        with self.connect() as conn:
            conn.execute(
                f"UPDATE hypotheses SET {', '.join(updates)} WHERE id = ?", params
            )
            row = conn.execute(
                "SELECT * FROM hypotheses WHERE id = ?", (hypothesis_id,)
            ).fetchone()
        return self._json_row(row, ("evidence_json", "techniques_json"))

    def list_hypotheses(
        self, challenge_id: str, *, status: str = "", limit: int = 500
    ) -> list[dict]:
        with self.connect() as conn:
            if status:
                rows = conn.execute(
                    "SELECT * FROM hypotheses WHERE challenge_id = ? AND status = ? "
                    "ORDER BY confidence DESC, id LIMIT ?",
                    (challenge_id, status, limit),
                ).fetchall()
            else:
                rows = conn.execute(
                    "SELECT * FROM hypotheses WHERE challenge_id = ? "
                    "ORDER BY confidence DESC, id LIMIT ?",
                    (challenge_id, limit),
                ).fetchall()
        return [self._json_row(row, ("evidence_json", "techniques_json")) for row in rows]

    # ---------------------------------------------------------------- investigation: events
    def add_investigation_event(
        self,
        challenge_id: str,
        *,
        kind: str,
        summary: str = "",
        payload: dict | None = None,
        run_id: str = "",
    ) -> int:
        with self.connect() as conn:
            cur = conn.execute(
                """INSERT INTO investigation_events
                (challenge_id, run_id, kind, summary, payload_json, created_at)
                VALUES (?, ?, ?, ?, ?, ?)""",
                (challenge_id, run_id, kind[:80], summary[:4000], json.dumps(payload or {}), utc_now()),
            )
            return int(cur.lastrowid or 0)

    def list_investigation_events(
        self, challenge_id: str, *, kind: str = "", limit: int = 500
    ) -> list[dict]:
        with self.connect() as conn:
            if kind:
                rows = conn.execute(
                    "SELECT * FROM investigation_events WHERE challenge_id = ? AND kind = ? "
                    "ORDER BY id DESC LIMIT ?",
                    (challenge_id, kind, limit),
                ).fetchall()
            else:
                rows = conn.execute(
                    "SELECT * FROM investigation_events WHERE challenge_id = ? "
                    "ORDER BY id DESC LIMIT ?",
                    (challenge_id, limit),
                ).fetchall()
        return [self._json_row(row, ("payload_json",)) for row in rows]

    # ---------------------------------------------------------------- model router outcomes
    def add_model_outcome(
        self,
        *,
        profile: str,
        challenge_id: str = "",
        task_type: str = "",
        category: str = "",
        complexity: str = "",
        success: bool = False,
        tokens_in: int = 0,
        tokens_out: int = 0,
        duration_ms: int = 0,
        error: str = "",
    ) -> int:
        with self.connect() as conn:
            cur = conn.execute(
                """INSERT INTO model_outcomes
                (profile, challenge_id, task_type, category, complexity, success,
                 tokens_in, tokens_out, duration_ms, error, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                (
                    str(profile)[:120], str(challenge_id)[:120], str(task_type)[:80],
                    str(category)[:80], str(complexity)[:40], 1 if success else 0,
                    max(0, int(tokens_in)), max(0, int(tokens_out)),
                    max(0, int(duration_ms)), str(error)[:1000], utc_now(),
                ),
            )
            return int(cur.lastrowid or 0)

    def list_model_outcomes(self, profile: str = "", limit: int = 200) -> list[dict]:
        with self.connect() as conn:
            if profile:
                rows = conn.execute(
                    "SELECT * FROM model_outcomes WHERE profile = ? ORDER BY id DESC LIMIT ?",
                    (profile, limit),
                ).fetchall()
            else:
                rows = conn.execute(
                    "SELECT * FROM model_outcomes ORDER BY id DESC LIMIT ?", (limit,)
                ).fetchall()
        return [dict(row) for row in rows]

    def model_outcome_stats(self) -> dict[str, dict]:
        with self.connect() as conn:
            rows = conn.execute(
                """SELECT profile,
                          COUNT(*) AS runs,
                          COALESCE(SUM(success), 0) AS successes,
                          COALESCE(AVG(success), 0.0) AS success_rate,
                          COALESCE(AVG(tokens_in + tokens_out), 0.0) AS avg_tokens,
                          COALESCE(SUM(tokens_in), 0) AS tokens_in,
                          COALESCE(SUM(tokens_out), 0) AS tokens_out,
                          COALESCE(AVG(duration_ms), 0.0) AS avg_duration_ms,
                          MAX(created_at) AS last_run
                   FROM model_outcomes GROUP BY profile"""
            ).fetchall()
        return {
            str(row["profile"]): {
                "runs": int(row["runs"] or 0),
                "successes": int(row["successes"] or 0),
                "success_rate": round(float(row["success_rate"] or 0.0), 3),
                "avg_tokens": round(float(row["avg_tokens"] or 0.0), 1),
                "tokens_in": int(row["tokens_in"] or 0),
                "tokens_out": int(row["tokens_out"] or 0),
                "avg_duration_ms": round(float(row["avg_duration_ms"] or 0.0), 1),
                "last_run": str(row["last_run"] or ""),
            }
            for row in rows
        }

    # ---------------------------------------------------------------- stage state
    def upsert_stage_state(
        self,
        challenge_id: str,
        *,
        kind: str,
        key: str,
        value: str | None = None,
        source: str = "",
        stage: str = "",
        status: str = "unverified",
        confidence: float = 0.7,
        proof: str = "",
        metadata: dict | None = None,
        run_id: str = "",
    ) -> dict:
        """Insert or update a typed cross-stage state record.

        A missing/empty ``value`` preserves the existing stored value so a
        verifier can attach proof to an already-discovered credential/key.
        """
        normalized_kind = str(kind or "").strip().lower()
        if normalized_kind not in STAGE_STATE_KINDS:
            raise ValueError(
                f"kind must be one of {', '.join(STAGE_STATE_KINDS)}"
            )
        normalized_status = str(status or "unverified").strip().lower()
        if normalized_status not in STAGE_STATE_STATUSES:
            raise ValueError(
                f"status must be one of {', '.join(STAGE_STATE_STATUSES)}"
            )
        clean_key = str(key or "").strip()[:300]
        if not clean_key:
            raise ValueError("key is required (1-300 chars)")
        clean_value = str(value or "").strip()
        clean_proof = str(proof or "").strip()[:4000]
        if len(clean_value) > 8000:
            raise ValueError("value must be at most 8000 characters")
        try:
            clean_confidence = max(0.0, min(1.0, float(confidence)))
        except (TypeError, ValueError):
            clean_confidence = 0.7
        now = utc_now()
        with self.connect() as conn:
            existing_row = conn.execute(
                """SELECT * FROM stage_state
                   WHERE challenge_id = ? AND kind = ? AND key = ?""",
                (challenge_id, normalized_kind, clean_key),
            ).fetchone()
            existing = self._json_row(existing_row, ("metadata_json",))
            if existing is not None and not clean_value:
                clean_value = str(existing.get("value") or "")
            if not clean_value:
                raise ValueError("value is required for a new stage-state record")
            if normalized_status == "verified" and not clean_proof:
                if not existing or not str(existing.get("proof") or "").strip():
                    raise ValueError("proof is required when status is verified")
            merged_metadata = dict((existing or {}).get("metadata_json") or {})
            merged_metadata.update(metadata or {})
            if existing is None:
                conn.execute(
                    """INSERT INTO stage_state
                    (challenge_id, run_id, kind, key, value, source, stage,
                     status, confidence, proof, metadata_json, created_at,
                     updated_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                    (
                        challenge_id, run_id[:80], normalized_kind, clean_key,
                        clean_value[:8000], source[:1000], stage[:120],
                        normalized_status, clean_confidence, clean_proof,
                        json.dumps(merged_metadata), now, now,
                    ),
                )
            else:
                conn.execute(
                    """UPDATE stage_state
                       SET value = ?, source = ?, stage = ?, status = ?,
                           confidence = ?, proof = ?, metadata_json = ?,
                           run_id = CASE WHEN ? <> '' THEN ? ELSE run_id END,
                           updated_at = ?
                       WHERE challenge_id = ? AND kind = ? AND key = ?""",
                    (
                        clean_value[:8000], source[:1000] or existing.get("source", ""),
                        stage[:120] or existing.get("stage", ""),
                        normalized_status, clean_confidence,
                        clean_proof or existing.get("proof", ""),
                        json.dumps(merged_metadata), run_id[:80], run_id[:80],
                        now, challenge_id, normalized_kind, clean_key,
                    ),
                )
            row = conn.execute(
                """SELECT * FROM stage_state
                   WHERE challenge_id = ? AND kind = ? AND key = ?""",
                (challenge_id, normalized_kind, clean_key),
            ).fetchone()
        return self._json_row(row, ("metadata_json",))

    def list_stage_state(
        self,
        challenge_id: str,
        *,
        kind: str = "",
        stage: str = "",
        status: str = "",
        limit: int = 200,
    ) -> list[dict]:
        clauses = ["challenge_id = ?"]
        params: list[Any] = [challenge_id]
        if str(kind or "").strip():
            clauses.append("kind = ?")
            params.append(str(kind).strip().lower())
        if str(stage or "").strip():
            clauses.append("stage = ?")
            params.append(str(stage).strip())
        if str(status or "").strip():
            clauses.append("status = ?")
            params.append(str(status).strip().lower())
        params.append(max(1, min(int(limit), 1000)))
        with self.connect() as conn:
            rows = conn.execute(
                "SELECT * FROM stage_state WHERE " + " AND ".join(clauses) +
                " ORDER BY updated_at DESC, id DESC LIMIT ?",
                tuple(params),
            ).fetchall()
        return [self._json_row(row, ("metadata_json",)) for row in rows]

    def stage_state_summary(self, challenge_id: str) -> dict:
        with self.connect() as conn:
            kind_rows = conn.execute(
                "SELECT kind, COUNT(*) AS count FROM stage_state "
                "WHERE challenge_id = ? GROUP BY kind",
                (challenge_id,),
            ).fetchall()
            status_rows = conn.execute(
                "SELECT status, COUNT(*) AS count FROM stage_state "
                "WHERE challenge_id = ? GROUP BY status",
                (challenge_id,),
            ).fetchall()
        by_kind = {str(row["kind"]): int(row["count"]) for row in kind_rows}
        by_status = {str(row["status"]): int(row["count"]) for row in status_rows}
        return {
            "total": sum(by_kind.values()),
            "verified": int(by_status.get("verified", 0)),
            "by_kind": dict(sorted(by_kind.items())),
            "by_status": dict(sorted(by_status.items())),
        }

    # ---------------------------------------------------------------- helpers
    @staticmethod
    def _row(row: sqlite3.Row) -> dict:
        return dict(row)

    @classmethod
    def _json_row(cls, row: sqlite3.Row | None, fields: tuple[str, ...]) -> dict | None:
        if row is None:
            return None
        item = dict(row)
        for field in fields:
            try:
                item[field] = json.loads(item.get(field) or "{}")
            except (TypeError, json.JSONDecodeError):
                item[field] = {}
        return item
