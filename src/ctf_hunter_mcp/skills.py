"""Executable skill layer.

Skills are small Markdown procedures with YAML-like frontmatter. They are
indexed in the existing documents/FTS store as ``kind="skill"`` and can be
executed as dynamic techniques by the autonomous planner.

Only skills marked ``auto: true`` and ``trusted: true`` are selected. A skill
can require an attachment (``requires: [attachment]``) or a target
(``requires: [target]``), and can restrict itself to matching artifacts with
``artifacts: [.pcap, .pcapng]``.
"""

from __future__ import annotations

import fnmatch
import hashlib
import logging
import re
import subprocess
import sys
import threading
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from .config import Settings
from .envsafe import child_env
from .playbooks import PlaybookStore
from .solver import SolverError, SolverRunner
from .techniques.base import Technique, TechniqueContext

LOG = logging.getLogger(__name__)

_SKILL_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n(.*)$", re.S)
_FENCE_RE = re.compile(r"^```([A-Za-z0-9_+-]*)\s*\n(.*?)^```\s*$", re.S | re.M)
_EXEC_LANGS = {"bash", "sh", "shell", "zsh", "python", "python3"}

_SYNC_CACHE: dict[tuple[str, str], float] = {}
_SYNC_LOCK = threading.Lock()
SYNC_INTERVAL = 300.0


def _as_bool(value: Any) -> bool:
    if isinstance(value, bool):
        return value
    if isinstance(value, str):
        return value.strip().lower() in {"1", "true", "yes", "on"}
    return bool(value)


def _parse_value(raw: str) -> Any:
    value = raw.strip()
    if not value:
        return ""
    if value.startswith("[") and value.endswith("]"):
        return [_parse_value(item) for item in value[1:-1].split(",") if item.strip()]
    lowered = value.lower()
    if lowered in {"true", "yes", "on"}:
        return True
    if lowered in {"false", "no", "off"}:
        return False
    if lowered in {"null", "none", "~"}:
        return None
    if re.fullmatch(r"-?\d+", value):
        return int(value)
    if (value.startswith('"') and value.endswith('"')) or (
        value.startswith("'") and value.endswith("'")
    ):
        return value[1:-1]
    return value


def _parse_frontmatter(text: str) -> tuple[dict[str, Any], str]:
    match = _SKILL_RE.match(text)
    if not match:
        return {}, text
    meta: dict[str, Any] = {}
    current_key = ""
    block: list[str] = []
    for line in match.group(1).splitlines():
        if line.startswith(("  ", "\t")) and current_key:
            block.append(line.strip())
            continue
        if current_key and block:
            meta[current_key] = " ".join(block).strip()
            block = []
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        current_key = key.strip()
        meta[current_key] = _parse_value(value)
    if current_key and block:
        meta[current_key] = " ".join(block).strip()
    return meta, match.group(2).strip()


def _slug(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", (value or "").lower()).strip("-") or "skill"


def _as_list(value: Any) -> list[str]:
    if isinstance(value, list):
        return [str(item).strip() for item in value if str(item).strip()]
    if isinstance(value, str) and value.strip():
        return [item.strip() for item in value.split(",") if item.strip()]
    return []


def _meta_list(meta: dict[str, Any], *keys: str) -> list[str]:
    for key in keys:
        if key in meta and meta[key] not in (None, ""):
            return _as_list(meta[key])
    return []


def _safe_priority(value: Any, default: int = 65) -> int:
    try:
        return max(1, min(99, int(value)))
    except (TypeError, ValueError):
        return default


@dataclass
class Skill:
    id: str
    name: str
    description: str
    category: str
    triggers: list[str] = field(default_factory=list)
    tools: list[str] = field(default_factory=list)
    optional_tools: list[str] = field(default_factory=list)
    artifacts: list[str] = field(default_factory=list)
    requires: list[str] = field(default_factory=list)
    auto: bool = False
    trusted: bool = False
    priority: int = 65
    network: bool = False
    sandbox: bool | None = None
    validation: str = "unverified"
    body: str = ""
    path: str = ""
    source_playbook: str = ""
    source_type: str = "technique"
    source_url: str = ""
    source_license: str = ""
    match_score: float = 0.0
    # Structured skill metadata (v0.7 skill manager)
    version: str = "1.0.0"
    level: str = "technique"
    depends_on: list[str] = field(default_factory=list)
    references: list[str] = field(default_factory=list)
    created_at: str = ""
    updated_at: str = ""
    evaluation_status: str = "unverified"
    metadata: dict[str, Any] = field(default_factory=dict)

    @classmethod
    def from_document(cls, doc: dict[str, Any]) -> "Skill":
        meta = doc.get("metadata") or {}
        return cls(
            id=str(meta.get("id") or doc.get("doc_id", "").removeprefix("skill:")),
            name=str(meta.get("name") or doc.get("title") or ""),
            description=str(meta.get("description") or ""),
            category=str(meta.get("category") or doc.get("category") or "misc"),
            triggers=_as_list(meta.get("triggers")),
            tools=_as_list(meta.get("tools")),
            optional_tools=_meta_list(meta, "optional_tools", "external_tools"),
            artifacts=_meta_list(meta, "artifacts", "artifact"),
            requires=_as_list(meta.get("requires")),
            auto=_as_bool(meta.get("auto")),
            trusted=_as_bool(meta.get("trusted")),
            priority=_safe_priority(meta.get("priority")),
            network=_as_bool(meta.get("network")),
            sandbox=(
                _as_bool(meta.get("sandbox")) if "sandbox" in meta else None
            ),
            validation=str(meta.get("validation") or "unverified"),
            body=str(doc.get("body") or ""),
            path=str(meta.get("source_path") or doc.get("source") or ""),
            source_playbook=str(meta.get("source_playbook") or ""),
            source_type=str(meta.get("source_type") or "technique"),
            source_url=str(meta.get("source_url") or ""),
            source_license=str(meta.get("source_license") or ""),
            version=str(meta.get("version") or "1.0.0"),
            level=str(meta.get("level") or "technique"),
            depends_on=_meta_list(meta, "depends_on", "requires_skills", "skills"),
            references=_meta_list(meta, "references", "see_also"),
            created_at=str(meta.get("created_at") or ""),
            updated_at=str(meta.get("source_updated_at") or meta.get("updated_at") or ""),
            evaluation_status=str(
                meta.get("evaluation_status") or meta.get("validation") or "unverified"
            ),
            metadata=dict(meta),
        )


def parse_skill(path: Path) -> Skill | None:
    try:
        raw = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None
    meta, body = _parse_frontmatter(raw)
    if not meta or not body:
        return None
    name = str(meta.get("name") or path.stem)
    category = str(meta.get("category") or path.parent.name or "misc")
    skill_id = _slug(str(meta.get("id") or f"{category}/{name}"))
    return Skill(
        id=skill_id,
        name=name,
        description=str(meta.get("description") or ""),
        category=category,
        triggers=_as_list(meta.get("triggers")),
        tools=_as_list(meta.get("tools")),
        optional_tools=_meta_list(meta, "optional_tools", "external_tools"),
        artifacts=_meta_list(meta, "artifacts", "artifact"),
        requires=_as_list(meta.get("requires")),
        auto=_as_bool(meta.get("auto")),
        trusted=_as_bool(meta.get("trusted")),
        priority=_safe_priority(meta.get("priority")),
        network=_as_bool(meta.get("network")),
        sandbox=(_as_bool(meta.get("sandbox")) if "sandbox" in meta else None),
        validation=str(meta.get("validation") or "unverified"),
        body=body,
        path=str(path),
        source_playbook=str(meta.get("source_playbook") or ""),
        source_type=str(meta.get("source_type") or "technique"),
        source_url=str(meta.get("source_url") or ""),
        source_license=str(meta.get("source_license") or ""),
        version=str(meta.get("version") or "1.0.0"),
        level=str(meta.get("level") or "technique"),
        depends_on=_meta_list(meta, "depends_on", "requires_skills", "skills"),
        references=_meta_list(meta, "references", "see_also"),
        created_at=str(meta.get("created_at") or ""),
        updated_at=str(meta.get("updated_at") or ""),
        evaluation_status=str(
            meta.get("evaluation_status") or meta.get("validation") or "unverified"
        ),
        metadata=dict(meta),
    )


def _matches_artifact(name: str, patterns: list[str]) -> bool:
    if not patterns:
        return True
    lowered = name.lower()
    for pattern in patterns:
        candidate = pattern.lower().strip()
        if not candidate:
            continue
        if candidate.startswith("*."):
            candidate = candidate[1:]
        if lowered.endswith(candidate) or fnmatch.fnmatch(lowered, candidate):
            return True
    return False


def _trigger_hit(trigger: str, query: str, tokens: set[str]) -> bool:
    value = trigger.lower().strip()
    if not value:
        return False
    if " " in value:
        return value in query
    return value in tokens


def _attachment_paths(context: TechniqueContext, skill: Skill) -> list[Path]:
    paths: list[Path] = []
    for attachment in context.attachments:
        try:
            path = context.attachment_path(attachment)
        except Exception:
            continue
        if skill.artifacts and not _matches_artifact(path.name, skill.artifacts):
            continue
        paths.append(path)
    return paths


def _missing_requirement(
    skill: Skill,
    challenge: dict[str, Any],
    attachments: list[dict[str, Any]],
) -> str:
    requirements = {item.lower() for item in skill.requires}
    if "attachment" in requirements and not attachments:
        return "no attachment"
    if "target" in requirements and not str(challenge.get("target") or "").strip():
        return "no target"
    return ""


def _render(
    template: str, context: TechniqueContext, skill: Skill, *, sandbox: bool = False
) -> str:
    attachments = _attachment_paths(context, skill)
    flag_regex = str(context.challenge.get("flag_regex") or "")
    prefix = "flag"
    if "\\{" in flag_regex:
        prefix = flag_regex.split("\\{", 1)[0].replace("\\", "") or "flag"
    elif "{" in flag_regex:
        prefix = flag_regex.split("{", 1)[0].replace("\\", "") or "flag"
    if sandbox:
        workspace = context.workspace.resolve()
        container_attachments: list[str] = []
        for path in attachments:
            try:
                relative = path.resolve().relative_to(workspace)
                container_attachments.append(f"/challenge/{relative.as_posix()}")
            except ValueError:
                # Keep unsupported external attachments out of the sandbox.
                container_attachments.append(f"/challenge/{path.name}")
        values = {
            "{workspace}": "/work",
            "{attachments}": " ".join(container_attachments),
            "{attachment}": container_attachments[0] if container_attachments else "",
            "{target}": str(context.challenge.get("target") or ""),
            "{challenge_name}": str(context.challenge.get("name") or ""),
            "{description}": str(context.challenge.get("description") or ""),
            "{category}": str(context.challenge.get("category") or ""),
            "{skill_id}": skill.id,
            "{flag_prefix}": prefix,
        }
    else:
        values = {
            "{workspace}": str(context.workspace),
            "{attachments}": " ".join(str(path) for path in attachments),
            "{attachment}": str(attachments[0]) if attachments else "",
            "{target}": str(context.challenge.get("target") or ""),
            "{challenge_name}": str(context.challenge.get("name") or ""),
            "{description}": str(context.challenge.get("description") or ""),
            "{category}": str(context.challenge.get("category") or ""),
            "{skill_id}": skill.id,
            "{flag_prefix}": prefix,
        }
    rendered = template
    # Replace longer placeholders first: {attachments} contains {attachment}.
    for key in sorted(values, key=len, reverse=True):
        rendered = rendered.replace(key, values[key])
    return rendered


def _extract_steps(body: str) -> list[tuple[str, str, str]]:
    """Return (title, language, code) for fenced executable blocks."""
    steps: list[tuple[str, str, str]] = []
    for match in _FENCE_RE.finditer(body):
        language = (match.group(1) or "").strip().lower()
        if language not in _EXEC_LANGS:
            continue
        before = body[: match.start()]
        heading = None
        for heading_match in re.finditer(r"^(#{2,4})\s+(.+?)\s*$", before, re.M):
            heading = heading_match.group(2).strip()
        steps.append((heading or "Skill step", language, match.group(2).strip()))
    return steps


def _dedup_candidates(items: list[dict[str, Any]]) -> list[dict[str, Any]]:
    seen: set[tuple[str, str]] = set()
    result: list[dict[str, Any]] = []
    for item in items:
        key = (str(item.get("value") or ""), str(item.get("source") or ""))
        if key in seen:
            continue
        seen.add(key)
        result.append(item)
    return result


class SkillStore:
    def __init__(self, settings: Settings):
        self.settings = settings
        self.store = PlaybookStore(settings)
        self.skills_dir = Path(settings.skills_dir)

    def _doc_id(self, skill: Skill) -> str:
        return f"skill:{skill.id}"

    def _signature(self) -> tuple[int, int, str]:
        """Cheap directory fingerprint that notices edits to any skill file.

        Tracking only the newest mtime fails when an older file is edited while
        a newer (or future-dated) file exists, so include every file's relative
        path, size, and mtime in a digest.
        """
        files = sorted(self.skills_dir.rglob("*.md"))
        latest = 0
        digest = hashlib.sha256()
        for path in files:
            try:
                stat = path.stat()
                relative = path.relative_to(self.skills_dir).as_posix()
            except (OSError, ValueError):
                continue
            latest = max(latest, stat.st_mtime_ns)
            digest.update(
                f"{relative}\0{stat.st_size}\0{stat.st_mtime_ns}\n".encode("utf-8")
            )
        return len(files), latest, digest.hexdigest()

    def _load_sync_state(self) -> dict[str, list[Any]]:
        with self.store._connect() as conn:
            conn.execute(
                """CREATE TABLE IF NOT EXISTS skill_sync_state (
                    skills_dir TEXT PRIMARY KEY,
                    file_count INTEGER NOT NULL,
                    max_mtime_ns INTEGER NOT NULL,
                    fingerprint TEXT NOT NULL DEFAULT ''
                )"""
            )
            columns = {
                str(row["name"])
                for row in conn.execute("PRAGMA table_info(skill_sync_state)").fetchall()
            }
            if "fingerprint" not in columns:
                conn.execute(
                    "ALTER TABLE skill_sync_state ADD COLUMN fingerprint TEXT NOT NULL DEFAULT ''"
                )
            rows = conn.execute(
                "SELECT skills_dir, file_count, max_mtime_ns, fingerprint FROM skill_sync_state"
            ).fetchall()
        return {
            str(row["skills_dir"]): [
                int(row["file_count"]),
                int(row["max_mtime_ns"]),
                str(row["fingerprint"] or ""),
            ]
            for row in rows
        }

    def _save_sync_state(self, state: dict[str, list[Any]]) -> None:
        with self.store._connect() as conn:
            conn.execute(
                """CREATE TABLE IF NOT EXISTS skill_sync_state (
                    skills_dir TEXT PRIMARY KEY,
                    file_count INTEGER NOT NULL,
                    max_mtime_ns INTEGER NOT NULL,
                    fingerprint TEXT NOT NULL DEFAULT ''
                )"""
            )
            columns = {
                str(row["name"])
                for row in conn.execute("PRAGMA table_info(skill_sync_state)").fetchall()
            }
            if "fingerprint" not in columns:
                conn.execute(
                    "ALTER TABLE skill_sync_state ADD COLUMN fingerprint TEXT NOT NULL DEFAULT ''"
                )
            for skills_dir, values in state.items():
                fingerprint = str(values[2]) if len(values) > 2 else ""
                conn.execute(
                    """INSERT INTO skill_sync_state
                       (skills_dir, file_count, max_mtime_ns, fingerprint)
                       VALUES (?, ?, ?, ?)
                       ON CONFLICT(skills_dir) DO UPDATE SET
                         file_count = excluded.file_count,
                         max_mtime_ns = excluded.max_mtime_ns,
                         fingerprint = excluded.fingerprint""",
                    (
                        skills_dir,
                        int(values[0]),
                        int(values[1]),
                        fingerprint,
                    ),
                )

    def sync(self, *, force: bool = False) -> int:
        if not self.skills_dir.is_dir():
            return 0
        key = (str(self.skills_dir), str(self.store.db_path))
        now = time.monotonic()
        with _SYNC_LOCK:
            last_sync = _SYNC_CACHE.get(key)
            if (
                not force
                and last_sync is not None
                and now - last_sync < SYNC_INTERVAL
            ):
                return 0
            signature = self._signature()
            state_key = str(self.skills_dir.resolve())
            state = self._load_sync_state()
            if not force and state.get(state_key) == list(signature):
                _SYNC_CACHE[key] = now
                return 0
            changed = 0
            for path in sorted(self.skills_dir.rglob("*.md")):
                skill = parse_skill(path)
                if not skill:
                    continue
                digest = hashlib.sha256(path.read_bytes()).hexdigest()
                existing = self.load(skill.id)
                existing_meta = (existing or {}).get("metadata") or {}
                if (
                    existing
                    and existing_meta.get("sha256") == digest
                    and existing_meta.get("source_type") == skill.source_type
                    and existing_meta.get("source_url") == skill.source_url
                    and existing_meta.get("source_license") == skill.source_license
                ):
                    continue
                metadata = {
                    "id": skill.id,
                    "name": skill.name,
                    "description": skill.description,
                    "category": skill.category,
                    "triggers": skill.triggers,
                    "tools": skill.tools,
                    "optional_tools": skill.optional_tools,
                    "artifacts": skill.artifacts,
                    "requires": skill.requires,
                    "auto": skill.auto,
                    "trusted": skill.trusted,
                    "priority": skill.priority,
                    "network": skill.network,
                    "sandbox": skill.sandbox,
                    "validation": skill.validation,
                    "source_path": skill.path,
                    "source_playbook": skill.source_playbook,
                    "source_type": skill.source_type,
                    "source_url": skill.source_url,
                    "source_license": skill.source_license,
                    "version": skill.version,
                    "level": skill.level,
                    "depends_on": skill.depends_on,
                    "references": skill.references,
                    "created_at": skill.created_at,
                    "evaluation_status": skill.evaluation_status,
                    "source_updated_at": skill.updated_at,
                    "explicit_fields": sorted(
                        field for field in (
                            "version", "level", "depends_on", "references",
                            "created_at", "updated_at", "evaluation_status",
                        )
                        if field in (skill.metadata or {})
                    ),
                    "sha256": digest,
                    "updated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                }
                # FTS indexes title/body/category, not metadata. Include the
                # trigger and tool terms so retrieval can find a skill by its
                # signals.
                search_body = "\n\n".join(
                    part
                    for part in (
                        skill.body,
                        "Triggers: " + ", ".join(skill.triggers) if skill.triggers else "",
                        "Tools: " + ", ".join(skill.tools) if skill.tools else "",
                        "Optional tools: " + ", ".join(skill.optional_tools) if skill.optional_tools else "",
                        "Artifacts: " + ", ".join(skill.artifacts) if skill.artifacts else "",
                        "Description: " + skill.description if skill.description else "",
                        "Level: " + skill.level if skill.level else "",
                        "Depends: " + ", ".join(skill.depends_on) if skill.depends_on else "",
                    )
                    if part
                )
                self.store._upsert(
                    doc_id=self._doc_id(skill),
                    kind="skill",
                    title=skill.name,
                    category=skill.category,
                    source=skill.path,
                    body=search_body,
                    metadata=metadata,
                )
                changed += 1
            state[state_key] = list(signature)
            self._save_sync_state(state)
            _SYNC_CACHE[key] = now
            return changed

    def load(self, skill_id: str) -> dict[str, Any] | None:
        key = skill_id.removeprefix("skill:")
        with self.store._connect() as conn:
            row = conn.execute(
                "SELECT * FROM documents WHERE doc_id = ?", (f"skill:{key}",)
            ).fetchone()
        return self.store._row_to_doc(row) if row else None

    def search(
        self, query: str, *, category: str = "", limit: int = 10
    ) -> list[dict[str, Any]]:
        if not self.skills_dir.is_dir():
            return []
        self.sync()
        return self.store.search(
            query, category=category, kind="skill", limit=limit, hybrid=True
        )

    def active_documents(self) -> list[dict[str, Any]]:
        """Return only auto+trusted skills, independent of FTS draft ranking."""
        with self.store._connect() as conn:
            rows = conn.execute(
                """SELECT * FROM documents
                   WHERE kind = 'skill'
                     AND json_extract(metadata_json, '$.auto') = 1
                     AND json_extract(metadata_json, '$.trusted') = 1"""
            ).fetchall()
        return [self.store._row_to_doc(row) for row in rows]

    def list_documents(
        self,
        *,
        active_only: bool = True,
        category: str = "",
        limit: int = 200,
    ) -> list[dict[str, Any]]:
        """List indexed skills with an optional active/category filter.

        This is the browse path for the MCP surface; it avoids FTS ranking so a
        caller can enumerate the corpus and pick a skill by id.
        """
        clauses = ["kind = 'skill'"]
        params: list[Any] = []
        if active_only:
            clauses.append("json_extract(metadata_json, '$.auto') = 1")
            clauses.append("json_extract(metadata_json, '$.trusted') = 1")
        if category:
            clauses.append("category = ?")
            params.append(category)
        params.append(max(1, min(1000, int(limit))))
        with self.store._connect() as conn:
            rows = conn.execute(
                "SELECT * FROM documents WHERE " + " AND ".join(clauses)
                + " ORDER BY category, title LIMIT ?",
                params,
            ).fetchall()
        return [self.store._row_to_doc(row) for row in rows]

    def stats_map(self) -> dict[str, dict[str, Any]]:
        with self.store._connect() as conn:
            conn.execute(
                """CREATE TABLE IF NOT EXISTS skill_runs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    skill_id TEXT NOT NULL,
                    challenge_id TEXT NOT NULL,
                    run_id TEXT NOT NULL DEFAULT '',
                    status TEXT NOT NULL,
                    candidates INTEGER NOT NULL DEFAULT 0,
                    duration_ms INTEGER NOT NULL DEFAULT 0,
                    error TEXT NOT NULL DEFAULT '',
                    created_at TEXT NOT NULL
                )"""
            )
            rows = conn.execute(
                """SELECT skill_id,
                          COUNT(*) AS runs,
                          SUM(CASE WHEN status = 'ok' THEN 1 ELSE 0 END) AS ok_runs,
                          SUM(CASE WHEN candidates > 0 THEN 1 ELSE 0 END) AS candidate_runs,
                          SUM(CASE WHEN status = 'failed' THEN 1 ELSE 0 END) AS failures,
                          MAX(created_at) AS last_run
                   FROM skill_runs GROUP BY skill_id"""
            ).fetchall()
        return {
            str(row["skill_id"]): {
                "runs": int(row["runs"]),
                "ok_runs": int(row["ok_runs"] or 0),
                "candidate_runs": int(row["candidate_runs"] or 0),
                "failures": int(row["failures"] or 0),
                "last_run": str(row["last_run"] or ""),
            }
            for row in rows
        }

    def select(
        self,
        challenge: dict[str, Any],
        classification: dict[str, Any] | None = None,
        *,
        attachments: list[dict[str, Any]] | None = None,
        limit: int = 4,
    ) -> list[Skill]:
        classification = classification or {}
        attachments = list(
            attachments
            if attachments is not None
            else challenge.get("attachments") or []
        )
        parts = [
            challenge.get("name", ""),
            challenge.get("description", ""),
            challenge.get("category", ""),
            str(classification.get("primary") or classification.get("primary_category") or ""),
            " ".join(str(item) for item in classification.get("signals", []) or []),
            " ".join(
                str(item.get("name", ""))
                for item in attachments
            ),
        ]
        query = " ".join(str(part) for part in parts if part)[:2000]
        category = str(
            classification.get("primary") or classification.get("primary_category") or ""
        )
        self.sync()
        docs = self.active_documents()
        stats = self.stats_map()
        attachment_names = [
            str(item.get("name") or item.get("stored_path") or "")
            for item in attachments
        ]
        selected: list[tuple[float, Skill]] = []
        seen: set[str] = set()
        lowered = query.lower()
        tokens = set(re.findall(r"[a-z0-9_.+-]{2,}", lowered))
        for doc in docs:
            skill = Skill.from_document(doc)
            if skill.id in seen or not (skill.auto and skill.trusted):
                continue
            seen.add(skill.id)
            if _missing_requirement(skill, challenge, attachments):
                continue
            artifact_match = bool(skill.artifacts) and any(
                _matches_artifact(name, skill.artifacts) for name in attachment_names
            )
            if skill.artifacts and not artifact_match:
                continue
            hits = sum(
                1 for trigger in skill.triggers if _trigger_hit(trigger, lowered, tokens)
            )
            category_match = bool(
                category and skill.category.lower() == category.lower()
            )
            if not hits and not artifact_match:
                continue
            score = hits * 3.0
            if category_match:
                score += 2.0
            if artifact_match:
                score += 3.0
            score += min(1.0, skill.priority / 100.0)
            stat = stats.get(skill.id)
            if stat and stat["runs"]:
                runs = max(1, stat["runs"])
                success_rate = stat["ok_runs"] / runs
                failure_rate = stat["failures"] / runs
                score += success_rate * 3.0
                score -= failure_rate * 3.0
                if stat["failures"] >= 3 and stat["ok_runs"] == 0:
                    score -= 4.0
            skill.match_score = score
            selected.append((score, skill))
        selected.sort(key=lambda item: (-item[0], item[1].id))
        return [skill for _, skill in selected[:limit]]

    def record_usage(
        self,
        *,
        skill_id: str,
        challenge_id: str,
        run_id: str,
        status: str,
        candidates: int,
        duration_ms: int,
        error: str = "",
    ) -> None:
        with self.store._connect() as conn:
            conn.execute(
                """CREATE TABLE IF NOT EXISTS skill_runs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    skill_id TEXT NOT NULL,
                    challenge_id TEXT NOT NULL,
                    run_id TEXT NOT NULL DEFAULT '',
                    status TEXT NOT NULL,
                    candidates INTEGER NOT NULL DEFAULT 0,
                    duration_ms INTEGER NOT NULL DEFAULT 0,
                    error TEXT NOT NULL DEFAULT '',
                    created_at TEXT NOT NULL
                )"""
            )
            conn.execute(
                """INSERT INTO skill_runs
                (skill_id, challenge_id, run_id, status, candidates, duration_ms, error, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
                (
                    skill_id,
                    challenge_id,
                    run_id,
                    status,
                    candidates,
                    duration_ms,
                    error[:2000],
                    time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                ),
            )


def run_skill(skill: Skill, context: TechniqueContext) -> Any:
    from .models import TechniqueResult

    started = time.monotonic()
    steps = _extract_steps(skill.body)
    if not steps:
        return TechniqueResult(
            technique_id=f"skill.{skill.id}",
            status="no_signal",
            summary=f"{skill.name}: reference-only skill (no executable commands).",
        )
    attachments = _attachment_paths(context, skill)
    missing = _missing_requirement(skill, context.challenge, context.attachments)
    if missing:
        return TechniqueResult(
            technique_id=f"skill.{skill.id}",
            status="skipped",
            summary=f"{skill.name}: skipped ({missing}).",
            error=missing,
        )
    if skill.artifacts and not attachments:
        return TechniqueResult(
            technique_id=f"skill.{skill.id}",
            status="skipped",
            summary=f"{skill.name}: no matching artifact.",
            error="no matching artifact",
        )

    outputs: list[str] = []
    errors: list[str] = []
    candidates: list[dict[str, Any]] = []
    derived: list[str] = []
    context.workspace.mkdir(parents=True, exist_ok=True)
    before = set(context.workspace.rglob("*"))
    timeout = max(5, min(120, int(context.settings.technique_timeout_seconds)))
    ran = 0
    failed = 0
    target = str(context.challenge.get("target") or "")
    sandbox = bool(getattr(context.settings, "skill_sandbox", False))
    if skill.sandbox is not None:
        sandbox = bool(skill.sandbox)

    for index, (title, language, raw) in enumerate(steps, 1):
        if "{attachment}" in raw and not attachments:
            errors.append(f"{title}: skipped (no attachment)")
            continue
        if "{target}" in raw and not target:
            errors.append(f"{title}: skipped (no target)")
            continue
        code = _render(raw, context, skill, sandbox=sandbox)
        ran += 1
        stdout = ""
        stderr = ""
        returncode = 0

        if sandbox:
            network = "none"
            if skill.network and target:
                local = False
                try:
                    from .ecb_oracle import parse_target

                    parsed_target = parse_target(target)
                    local = bool(
                        parsed_target
                        and parsed_target.host.lower() in {"127.0.0.1", "localhost", "::1"}
                    )
                except Exception:  # noqa: BLE001 - target parsing must not break a skill
                    local = False
                network = "host" if local else "bridge"
            try:
                result = SolverRunner(context.settings).run(
                    context.challenge,
                    code=code,
                    language="python" if language in {"python", "python3"} else "bash",
                    timeout_seconds=timeout,
                    network=network,
                )
                stdout = result.get("stdout", "")
                stderr = result.get("stderr", "")
                returncode = int(result.get("exit_code", 0))
            except SolverError as exc:
                errors.append(f"{title}: sandbox unavailable: {exc}")
                if not bool(getattr(context.settings, "skill_host_fallback", False)):
                    failed += 1
                    errors.append(
                        f"{title}: host fallback refused (skill_host_fallback=false)"
                    )
                    continue
                sandbox = False
                code = _render(raw, context, skill, sandbox=False)

        if not sandbox:
            env = child_env(
                {
                    "SKILL_ID": skill.id,
                    "SKILL_WORKSPACE": str(context.workspace),
                    "PYTHONUNBUFFERED": "1",
                }
            )
            try:
                if language in {"python", "python3"}:
                    directory = context.workspace / ".skills" / _slug(skill.id)
                    directory.mkdir(parents=True, exist_ok=True)
                    script = directory / f"step-{index}.py"
                    script.write_text(code, encoding="utf-8")
                    proc = subprocess.run(
                        [sys.executable, str(script)],
                        cwd=context.workspace,
                        capture_output=True,
                        text=True,
                        timeout=timeout,
                        env=env,
                    )
                else:
                    proc = subprocess.run(
                        ["bash", "-c", code],
                        cwd=context.workspace,
                        capture_output=True,
                        text=True,
                        timeout=timeout,
                        env=env,
                    )
                stdout = proc.stdout or ""
                stderr = proc.stderr or ""
                returncode = proc.returncode
            except subprocess.TimeoutExpired:
                failed += 1
                errors.append(f"{title}: timeout after {timeout}s")
                continue
            except Exception as exc:  # noqa: BLE001 - a skill step must not kill the run
                failed += 1
                errors.append(f"{title}: {type(exc).__name__}: {exc}")
                continue

        output = stdout + (("\n" + stderr) if stderr else "")
        outputs.append(f"### {title}\n{output[:12000]}")
        if output.strip():
            candidates.extend(
                context.scan_text(output, source=f"skill:{skill.id}:{title}")
            )
        if returncode != 0:
            failed += 1
            errors.append(f"{title}: exit {returncode}")

    if context.workspace.exists():
        after = set(context.workspace.rglob("*"))
        new_files = [path for path in after - before if path.is_file()]
        for path in sorted(new_files)[:24]:
            try:
                if path.stat().st_size <= context.settings.max_analysis_mb * 1024 * 1024:
                    candidates.extend(context.scan_path(path, source=f"skill:{skill.id}"))
                    derived.append(str(path))
            except OSError:
                continue

    candidates = _dedup_candidates(candidates)
    duration_ms = int((time.monotonic() - started) * 1000)
    if ran == 0:
        status = "skipped" if errors and all("skipped" in item for item in errors) else "failed"
    elif candidates:
        status = "ok"
    elif failed:
        status = "failed"
    else:
        status = "no_signal"
    summary = (
        f"{skill.name}: {ran}/{len(steps)} step(s), "
        f"{len(candidates)} candidate(s)"
    )
    if errors:
        summary += f"; {len(errors)} issue(s)"
    output_text = "\n\n".join(outputs)[: context.settings.max_output_chars]
    try:
        SkillStore(context.settings).record_usage(
            skill_id=skill.id,
            challenge_id=str(context.challenge.get("id") or ""),
            run_id=context.run_id,
            status=status,
            candidates=len(candidates),
            duration_ms=duration_ms,
            error="; ".join(errors)[:2000],
        )
    except Exception:  # noqa: BLE001 - usage telemetry must not break solving
        LOG.debug("skill usage recording failed", exc_info=True)
    return TechniqueResult(
        technique_id=f"skill.{skill.id}",
        status=status,
        summary=summary,
        output=output_text,
        candidates=candidates,
        derived_files=derived,
        error="; ".join(errors)[:2000],
        duration_ms=duration_ms,
    )


def skill_techniques(
    settings: Settings,
    challenge: dict[str, Any],
    classification: dict[str, Any] | None = None,
    *,
    attachments: list[dict[str, Any]] | None = None,
    limit: int = 4,
    evidence_terms: list[str] | None = None,
) -> list[Technique]:
    store = SkillStore(settings)
    activated: list[dict[str, Any]] | None = None
    try:
        from .skill_manager import SkillManager

        activated = SkillManager(settings, store).activate(
            challenge,
            classification,
            attachments=attachments,
            evidence_terms=evidence_terms or [],
            limit=limit,
            include_dependencies=True,
        )
    except Exception:  # noqa: BLE001 - fall back to the v0.4 selector
        LOG.debug("skill manager activation failed", exc_info=True)
    techniques: list[Technique] = []
    if activated is not None:
        for item in activated:
            if not item.get("selected") and not item.get("executable"):
                continue
            skill_id = str(item.get("id") or "")
            doc = store.load(skill_id)
            if doc is None:
                continue
            skill = Skill.from_document(doc)
            match_score = float(item.get("match_score") or 0.0)
            selected = bool(item.get("selected"))
            boost = 20 if selected and match_score >= 5.0 else 0
            techniques.append(
                Technique(
                    id=f"skill.{skill.id}",
                    title=skill.name,
                    categories=[skill.category],
                    runner=lambda context, _skill=skill: run_skill(_skill, context),
                    priority=min(99, skill.priority + boost),
                    cost=1,
                    requires_network=skill.network,
                    requires_execution=bool(_extract_steps(skill.body)),
                    description=skill.description,
                )
            )
        return techniques
    for skill in store.select(
        challenge, classification, attachments=attachments, limit=limit
    ):
        # A specific artifact/trigger match should beat generic scanners such as
        # scan.strings. Weak category-only matches stay as fallbacks.
        boost = 20 if skill.match_score >= 5.0 else 0
        techniques.append(
            Technique(
                id=f"skill.{skill.id}",
                title=skill.name,
                categories=[skill.category],
                runner=lambda context, _skill=skill: run_skill(_skill, context),
                priority=min(99, skill.priority + boost),
                cost=1,
                requires_network=skill.network,
                requires_execution=bool(_extract_steps(skill.body)),
                description=skill.description,
            )
        )
    return techniques
