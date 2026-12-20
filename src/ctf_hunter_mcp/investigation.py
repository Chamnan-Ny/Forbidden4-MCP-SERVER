"""Persistent multi-stage investigation engine.

This module turns a challenge workspace into a structured, resumable evidence
graph:

- ``artifacts`` are challenge files and every nested member extracted from them
  (content-addressed, linked by ``artifact_edges``);
- ``hypotheses`` are seeded from the classification and artifact kinds, carry
  supporting/contradicting evidence, and are ranked by the current evidence;
- ``investigation_events`` record discovery, scans, correlations, failures,
  checkpoints, and resumes.

The engine is additive: existing tools keep working, and the autonomous
orchestrator calls into this module inside guards so an investigation error can
never break a solve.
"""

from __future__ import annotations

import asyncio
import concurrent.futures
import hashlib
import json
import logging
import re
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable

from .config import Settings
from .db import Database, new_id, utc_now
from .flags import (
    extract_clues,
    extract_fragments,
    find_flags,
    reconstruct_fragments,
    scan_file,
    scan_text,
    strings_from_bytes,
)
from .workspace import (
    archive_listing,
    detect_kind,
    file_entropy,
    find_embedded_signatures,
    safe_extract,
    sha256_file,
)

LOG = logging.getLogger(__name__)

HYPOTHESIS_STATUSES = {"open", "supported", "refuted", "confirmed"}
TEXT_KINDS = {"text", "json", "xml", "html", "log", "csv", "script", "source"}
ARCHIVE_SUFFIXES = {".zip", ".tar", ".tgz", ".gz", ".bz2", ".xz", ".tbz2", ".txz"}
KIND_CATEGORY = {
    "archive": "forensics",
    "pcap": "forensics",
    "disk": "forensics",
    "memory": "forensics",
    "sqlite": "forensics",
    "document": "forensics",
    "image": "stego",
    "audio": "stego",
    "video": "stego",
    "elf": "reverse",
    "pe": "reverse",
    "wasm": "reverse",
    "apk": "reverse",
    "binary": "reverse",
    "python-bytecode": "reverse",
}


def _json_loads(value: Any, default: Any) -> Any:
    if isinstance(value, (dict, list)):
        return value
    try:
        return json.loads(value) if value else default
    except (TypeError, ValueError):
        return default


class InvestigationEngine:
    def __init__(self, settings: Settings, db: Database) -> None:
        self.settings = settings
        self.db = db

    # ------------------------------------------------------------ path helpers
    @staticmethod
    def _workspace(challenge: dict) -> Path:
        return Path(challenge["workspace"]).resolve()

    def _relative_path(self, challenge: dict, path: Path) -> str:
        workspace = self._workspace(challenge)
        try:
            return str(path.resolve().relative_to(workspace))
        except ValueError:
            return str(path.resolve())

    def _artifact_path(self, challenge: dict, artifact: dict) -> Path:
        path = Path(artifact["path"])
        return path if path.is_absolute() else self._workspace(challenge) / path

    def _extra_patterns(self) -> list[str]:
        return list(getattr(self.settings, "flag_patterns_list", []) or [])

    def _scan_cap_bytes(self) -> int:
        return min(
            int(self.settings.max_analysis_mb) * 1024 * 1024,
            256 * 1024 * 1024,
        )

    # ------------------------------------------------------------ bootstrap
    def bootstrap(
        self,
        challenge: dict,
        *,
        scan: bool = False,
        extract: bool = True,
        max_depth: int | None = None,
        max_artifacts: int | None = None,
        run_id: str = "",
        force_hypotheses: bool = False,
    ) -> dict:
        """Register attachments, discover nested artifacts, seed hypotheses.

        Idempotent: existing artifacts are reused by path and already-extracted
        directories are not re-extracted. Extraction is bounded by depth, count,
        and the existing archive-safety limits (no traversal, byte caps).
        """
        challenge_id = challenge["id"]
        depth_limit = (
            self.settings.investigation_max_depth if max_depth is None else int(max_depth)
        )
        artifact_limit = (
            self.settings.investigation_max_artifacts
            if max_artifacts is None
            else int(max_artifacts)
        )
        registered = 0
        extracted = 0
        processed: set[str] = set()
        errors: list[dict] = []
        known_by_path = {
            artifact["path"]: artifact
            for artifact in self.db.list_artifacts(challenge_id, limit=100_000)
        }

        def ensure_artifact(
            *,
            name: str,
            path: Path,
            parent_id: str = "",
            relation: str = "",
            origin: str = "attachment",
            depth: int = 0,
            metadata: dict | None = None,
        ) -> dict:
            nonlocal registered
            rel = self._relative_path(challenge, path)
            before = known_by_path.get(rel)
            existing = self.db.add_artifact(
                challenge_id,
                name=name,
                path=rel,
                size=path.stat().st_size if path.is_file() else 0,
                parent_id=parent_id,
                relation=relation,
                origin=origin,
                depth=depth,
                metadata=metadata,
            )
            if before is None:
                registered += 1
            known_by_path[rel] = existing
            return existing

        # Record embedded decoy/prompt-injection claims before any artifact is
        # scanned so verification rejects planted flags even when the caller
        # skipped analyze_challenge.
        self._index_attachment_decoys(challenge)

        queue: list[dict] = []
        for attachment in self.db.list_attachments(challenge_id):
            path = Path(attachment["stored_path"])
            if not path.is_absolute():
                path = self._workspace(challenge) / path
            if not path.is_file():
                continue
            record = ensure_artifact(
                name=attachment["name"],
                path=path,
                origin="attachment",
                relation="attachment",
                metadata={"attachment_id": attachment.get("id")},
            )
            if record["id"] not in processed:
                processed.add(record["id"])
                queue.append(record)
        # Existing artifacts that are not attachments (derived/carved files
        # registered by techniques or tools) must also be processed/scanned.
        for artifact in self.db.list_artifacts(challenge_id, limit=max(1, artifact_limit)):
            if artifact["id"] not in processed:
                processed.add(artifact["id"])
                queue.append(artifact)

        while queue and len(processed) < max(1, artifact_limit):
            current = queue.pop(0)
            if current.get("depth", 0) > depth_limit:
                continue
            path = self._artifact_path(challenge, current)
            if not path.is_file():
                self.db.update_artifact(current["id"], scan_status="missing")
                errors.append({"artifact": current["id"], "error": "file missing"})
                continue
            # Populate fingerprints/metadata once.
            metadata = dict(current.get("metadata") or {})
            if not metadata.get("fingerprinted"):
                try:
                    head = path.open("rb").read(8192)
                    mime, kind = detect_kind(path, head)
                    with path.open("rb") as handle:
                        sample = handle.read(min(4 * 1024 * 1024, 8 * 1024 * 1024))
                    archive = None
                    if kind == "archive" or path.suffix.lower() in ARCHIVE_SUFFIXES:
                        archive = archive_listing(path)
                    embedded = find_embedded_signatures(sample[:16 * 1024 * 1024])
                    metadata = {
                        **metadata,
                        "fingerprinted": True,
                        "entropy": file_entropy(sample),
                        "embedded_signatures": embedded[:30],
                        "archive": (
                            {"format": archive["format"], "entries": archive["entries"][:50]}
                            if archive else None
                        ),
                        "archive_entries": len((archive or {}).get("entries", [])),
                    }
                    current = self.db.update_artifact(
                        current["id"],
                        sha256=sha256_file(path),
                        size=path.stat().st_size,
                        kind=kind,
                        mime=mime,
                        metadata=metadata,
                    ) or current
                except OSError as exc:
                    errors.append({"artifact": current["id"], "error": str(exc)[:300]})
                    self.db.update_artifact(current["id"], scan_status="error")
                    continue

            # Nested archive extraction (bounded, safe_extract refuses traversal/bombs).
            kind = str(current.get("kind") or "")
            suffix = path.suffix.lower()
            archive_entries = int(metadata.get("archive_entries") or 0)
            is_archive = kind == "archive" or suffix in ARCHIVE_SUFFIXES or archive_entries > 0
            destination = (
                self._workspace(challenge) / "extracted" / "investigation" / current["id"]
            )
            already_extracted = metadata.get("extraction_dir") and Path(
                str(metadata.get("extraction_dir"))
            ).exists()
            if (
                extract
                and is_archive
                and not metadata.get("extraction_attempted")
                and int(current.get("depth", 0)) < depth_limit
            ):
                self.db.update_artifact(
                    current["id"],
                    metadata={**metadata, "extraction_attempted": True},
                )
                try:
                    written = safe_extract(path, destination)
                    children = []
                    for child in written[: max(0, artifact_limit - len(processed))]:
                        if not child.is_file():
                            continue
                        child_record = ensure_artifact(
                            name=child.name,
                            path=child,
                            parent_id=current["id"],
                            relation="extracted_from",
                            origin="extracted",
                            depth=int(current.get("depth", 0)) + 1,
                            metadata={"container": current["name"]},
                        )
                        self.db.add_artifact_edge(
                            challenge_id,
                            src_id=current["id"],
                            dst_id=child_record["id"],
                            relation="extracted_from",
                            detail={"member": self._relative_path(challenge, child), "archive": current["name"]},
                        )
                        children.append(child_record)
                        if child_record["id"] not in processed:
                            processed.add(child_record["id"])
                            queue.append(child_record)
                    extracted += len(children)
                    meta = dict(
                        (self.db.get_artifact(current["id"]) or {}).get("metadata") or {}
                    )
                    meta.update({
                        "extraction_dir": str(self._relative_path(challenge, destination)),
                        "extracted_count": len(children),
                        "extraction_error": "",
                    })
                    self.db.update_artifact(current["id"], metadata=meta)
                    if children:
                        self.db.add_investigation_event(
                            challenge_id,
                            kind="artifacts_extracted",
                            summary=f"Extracted {len(children)} file(s) from {current['name']}",
                            payload={"artifact_id": current["id"], "children": [c["id"] for c in children]},
                            run_id=run_id,
                        )
                except Exception as exc:  # noqa: BLE001 - malformed archives are common
                    meta = dict(
                        (self.db.get_artifact(current["id"]) or {}).get("metadata") or {}
                    )
                    meta.update({"extraction_error": str(exc)[:500]})
                    self.db.update_artifact(current["id"], metadata=meta)
                    errors.append({"artifact": current["id"], "error": str(exc)[:300]})
                    self.db.add_investigation_event(
                        challenge_id,
                        kind="extraction_error",
                        summary=f"Could not extract {current['name']}: {str(exc)[:300]}",
                        payload={"artifact_id": current["id"]},
                        run_id=run_id,
                    )
            elif already_extracted:
                # Child artifacts were registered when the extraction completed.
                pass

        scanned = 0
        if scan:
            scan_result = self.scan_pending(challenge, limit=50, run_id=run_id)
            scanned = scan_result.get("scanned", 0)

        hypotheses = self.ensure_seed_hypotheses(challenge, force=force_hypotheses)
        summary = self.summary(challenge_id)
        summary.update({
            "registered": registered,
            "extracted": extracted,
            "scanned": scanned,
            "hypotheses_seeded": hypotheses.get("created", 0),
            "errors": errors[:20],
        })
        self.db.add_investigation_event(
            challenge_id,
            kind="bootstrap",
            summary=(
                f"Investigation bootstrap: {summary.get('artifact_count', 0)} artifact(s), "
                f"{extracted} extracted, {scanned} scanned."
            ),
            payload={
                "registered": registered,
                "extracted": extracted,
                "scanned": scanned,
                "errors": errors[:10],
            },
            run_id=run_id,
        )
        return summary

    def _index_attachment_decoys(self, challenge: dict) -> int:
        """Store embedded decoy claims from text attachments as findings."""
        try:
            from .leads import extract_decoys
        except Exception:  # noqa: BLE001
            return 0
        count = 0
        for attachment in self.db.list_attachments(challenge["id"])[:50]:
            path = Path(attachment["stored_path"])
            if not path.is_absolute():
                path = self._workspace(challenge) / path
            if not path.is_file() or path.stat().st_size > 4 * 1024 * 1024:
                continue
            if path.suffix.lower() not in {
                ".json", ".jsonl", ".html", ".htm", ".txt", ".md", ".log",
                ".xml", ".csv", ".yaml", ".yml",
            } and str(attachment.get("kind", "")).lower() != "text":
                continue
            try:
                text = path.read_bytes().decode("utf-8", errors="replace")
            except OSError:
                continue
            for record in extract_decoys(text, source=f"attachment:{attachment['name']}"):
                value = str(record.get("value") or "").strip()
                if not value:
                    continue
                self.db.add_finding(
                    challenge["id"],
                    kind="decoy",
                    value=value,
                    source=str(record.get("source") or f"attachment:{attachment['name']}"),
                    confidence=0.85,
                    metadata={
                        "reason": record.get("reason", ""),
                        "flags": record.get("flags", []),
                        "line": record.get("line", "")[:1000],
                        "trusted": False,
                    },
                )
                for flag in record.get("flags", []) or []:
                    self.db.add_finding(
                        challenge["id"],
                        kind="decoy_flag",
                        value=str(flag),
                        source=str(record.get("source") or "decoy"),
                        confidence=0.9,
                        metadata={"trusted": False, "reason": record.get("reason", "")},
                    )
                count += 1
        return count

    # ------------------------------------------------------------ artifact text
    def _artifact_text(self, challenge: dict, artifact: dict, *, max_chars: int = 2_000_000) -> str:
        path = self._artifact_path(challenge, artifact)
        if not path.is_file():
            return ""
        kind = str(artifact.get("kind") or "")
        suffix = path.suffix.lower()
        try:
            with path.open("rb") as handle:
                data = handle.read(min(max_chars * 2, 16 * 1024 * 1024))
        except OSError:
            return ""
        if kind in TEXT_KINDS or suffix in {
            ".txt", ".md", ".json", ".jsonl", ".xml", ".html", ".htm", ".csv",
            ".log", ".yaml", ".yml", ".ini", ".conf", ".py", ".js", ".php",
            ".sh", ".c", ".cpp", ".h", ".java", ".sql",
        }:
            return data.decode("utf-8", errors="ignore")[:max_chars]
        strings = strings_from_bytes(data, min_length=4, limit=4000)
        return "\n".join(strings)[:max_chars]

    # ------------------------------------------------------------ scanning
    def scan_artifact(self, challenge: dict, artifact: dict, *, run_id: str = "") -> dict:
        challenge_id = challenge["id"]
        path = self._artifact_path(challenge, artifact)
        if not path.is_file():
            updated = self.db.update_artifact(artifact["id"], scan_status="missing")
            return {"artifact_id": artifact["id"], "status": "missing", "candidates": []}
        size = path.stat().st_size
        if size > self._scan_cap_bytes():
            self.db.update_artifact(
                artifact["id"],
                scan_status="skipped_large",
                scan={"note": f"file is {size} bytes; above {self._scan_cap_bytes()} scan cap", "bytes": size},
            )
            return {"artifact_id": artifact["id"], "status": "skipped_large", "candidates": []}
        raw = scan_file(
            path,
            flag_regex=challenge.get("flag_regex", ""),
            source=f"artifact:{artifact['name']}",
            max_bytes=self._scan_cap_bytes(),
            extra_patterns=self._extra_patterns(),
        )
        persisted: list[dict] = []
        for item in raw:
            value = str(item.get("value", "")).strip()
            if not value:
                continue
            history = list(item.get("transform_history") or ["regex"])
            self.db.add_candidate(
                challenge_id,
                value=value,
                source=str(item.get("source", f"artifact:{artifact['name']}")),
                method=str(item.get("method") or "regex"),
                confidence=float(item.get("confidence", 0.5)),
                evidence=[{
                    "type": "artifact",
                    "artifact_id": artifact["id"],
                    "source": artifact["name"],
                    "path": artifact["path"],
                    "sha256": artifact.get("sha256", ""),
                    "offset": item.get("offset", 0),
                    "method": item.get("method", "regex"),
                    "transform_history": history,
                }],
                run_id=run_id,
            )
            persisted.append(item)
        from .verification import verify

        verifications = []
        for item in persisted:
            try:
                verification = verify(
                    self.db,
                    self.settings,
                    challenge,
                    str(item["value"]),
                    source=str(item.get("source", f"artifact:{artifact['name']}")),
                    method=str(item.get("method") or "regex"),
                )
                verifications.append(verification)
                if verification.get("status") in {"verified", "strong_candidate"}:
                    self.note_verification(
                        challenge_id, str(item["value"]), str(verification["status"]),
                        run_id=run_id,
                    )
            except Exception:  # noqa: BLE001 - verification must not stop scanning
                LOG.exception("verification failed for artifact candidate")
        self.db.update_artifact(
            artifact["id"],
            scan_status="scanned",
            scan={
                "candidate_count": len(persisted),
                "candidates": [item["value"] for item in persisted[:20]],
                "bytes": size,
                "scanned_at": utc_now(),
                "extra_patterns": len(self._extra_patterns()),
            },
        )
        self.db.add_investigation_event(
            challenge_id,
            kind="artifact_scanned",
            summary=f"Scanned {artifact['name']}: {len(persisted)} candidate(s).",
            payload={"artifact_id": artifact["id"], "candidates": len(persisted)},
            run_id=run_id,
        )
        return {
            "artifact_id": artifact["id"],
            "name": artifact["name"],
            "status": "scanned",
            "candidates": persisted[:50],
            "verifications": verifications[:20],
        }

    def scan_pending(
        self,
        challenge: dict,
        *,
        limit: int = 25,
        include_errors: bool = False,
        run_id: str = "",
    ) -> dict:
        if not self.db.list_artifacts(challenge["id"], limit=1):
            self.bootstrap(challenge, scan=False, run_id=run_id)
        statuses = ["discovered"]
        if include_errors:
            statuses.append("error")
        results = []
        scanned = 0
        for artifact in self.db.list_artifacts(challenge["id"]):
            if len(results) >= limit:
                break
            if artifact.get("scan_status") not in statuses:
                continue
            try:
                outcome = self.scan_artifact(challenge, artifact, run_id=run_id)
            except Exception as exc:  # noqa: BLE001 - one bad artifact must not stop the rest
                self.db.update_artifact(
                    artifact["id"], scan_status="error", scan={"error": str(exc)[:500]}
                )
                outcome = {"artifact_id": artifact["id"], "status": "error", "error": str(exc)[:500]}
            results.append(outcome)
            if outcome.get("status") == "scanned":
                scanned += 1
        fragments = None
        if scanned:
            try:
                fragments = self.reconstruct_fragment_flags(challenge, run_id=run_id)
            except Exception:  # noqa: BLE001
                LOG.exception("fragment reconstruction failed")
        return {
            "scanned": scanned,
            "results": results[:50],
            "fragments": fragments,
        }

    # ------------------------------------------------------------ derived artifacts / secrets
    def register_derived_files(
        self, challenge: dict, paths: Iterable[str | Path], *, run_id: str = ""
    ) -> dict:
        """Register technique-produced files under the workspace as artifacts."""
        challenge_id = challenge["id"]
        workspace = self._workspace(challenge)
        registered: list[dict] = []
        skipped = 0
        for raw in paths or []:
            try:
                path = Path(raw).expanduser().resolve()
            except OSError:
                skipped += 1
                continue
            if not path.is_file():
                skipped += 1
                continue
            try:
                path.relative_to(workspace)
            except ValueError:
                # Never register files outside the challenge workspace.
                skipped += 1
                continue
            rel = self._relative_path(challenge, path)
            existing = next(
                (item for item in self.db.list_artifacts(challenge_id, limit=5000)
                 if item.get("path") == rel), None
            )
            if existing is not None:
                if existing.get("scan_status") in {"missing", "error"}:
                    self.db.update_artifact(existing["id"], scan_status="discovered")
                    registered.append(existing)
                continue
            artifact = self.db.add_artifact(
                challenge_id,
                name=path.name,
                path=rel,
                size=path.stat().st_size,
                origin="derived",
                relation="derived_from_technique",
                depth=0,
                metadata={"source": "technique_derived", "run_id": run_id},
            )
            registered.append(artifact)
        if registered:
            self.db.add_investigation_event(
                challenge_id,
                kind="derived_registered",
                summary=f"Registered {len(registered)} derived artifact(s) for scanning.",
                payload={"artifacts": [item["id"] for item in registered[:50]], "skipped": skipped},
                run_id=run_id,
            )
        return {
            "registered": len(registered),
            "skipped": skipped,
            "artifacts": [
                {"id": item["id"], "name": item["name"], "path": item["path"]}
                for item in registered[:50]
            ],
        }

    INTERMEDIATE_KINDS = {
        "password", "key", "token", "url", "path", "username",
        "partial_flag", "artifact", "other",
    }

    def record_intermediate_secret(
        self,
        challenge_id: str,
        *,
        kind: str,
        value: str,
        source: str = "",
        note: str = "",
        run_id: str = "",
    ) -> dict:
        normalized_kind = str(kind or "other").strip().lower()
        if normalized_kind not in self.INTERMEDIATE_KINDS:
            raise ValueError(
                f"kind must be one of {sorted(self.INTERMEDIATE_KINDS)}"
            )
        clean = str(value or "").strip()
        if not clean or len(clean) > 4000:
            raise ValueError("value must be 1-4000 characters")
        finding_id = self.db.add_finding(
            challenge_id,
            kind=f"intermediate_secret:{normalized_kind}",
            value=clean,
            source=source or "intermediate_secret",
            confidence=0.7,
            metadata={"kind": normalized_kind, "note": note[:1000]},
            run_id=run_id,
        )
        self.db.add_investigation_event(
            challenge_id,
            kind="intermediate_secret",
            summary=f"Recorded intermediate secret ({normalized_kind}).",
            payload={
                "kind": normalized_kind,
                "source": source,
                "duplicate": finding_id is None,
                "value_length": len(clean),
            },
            run_id=run_id,
        )
        return {
            "ok": True,
            "challenge_id": challenge_id,
            "kind": normalized_kind,
            "duplicate": finding_id is None,
            "finding_id": finding_id,
        }

    def list_intermediate_secrets(
        self, challenge_id: str, *, kind: str = "", limit: int = 100
    ) -> dict:
        wanted = str(kind or "").strip().lower()
        items: list[dict] = []
        for finding in self.db.list_findings(challenge_id, limit=2000):
            finding_kind = str(finding.get("kind") or "")
            if not finding_kind.startswith("intermediate_secret:"):
                continue
            secret_kind = finding_kind.split(":", 1)[1]
            if wanted and secret_kind != wanted:
                continue
            items.append({
                "kind": secret_kind,
                "value": finding.get("value", ""),
                "source": finding.get("source", ""),
                "confidence": finding.get("confidence", 0.7),
                "metadata": finding.get("metadata_json") or {},
                "created_at": finding.get("created_at", ""),
            })
            if len(items) >= max(1, min(int(limit), 500)):
                break
        return {"count": len(items), "secrets": items}

    def record_stage_state(
        self,
        challenge_id: str,
        *,
        kind: str,
        key: str,
        value: str = "",
        source: str = "",
        stage: str = "",
        status: str = "unverified",
        confidence: float = 0.7,
        proof: str = "",
        metadata: dict | None = None,
        run_id: str = "",
    ) -> dict:
        item = self.db.upsert_stage_state(
            challenge_id,
            kind=kind,
            key=key,
            value=value,
            source=source,
            stage=stage,
            status=status,
            confidence=confidence,
            proof=proof,
            metadata=metadata,
            run_id=run_id,
        )
        self.db.add_investigation_event(
            challenge_id,
            kind="stage_state",
            summary=(
                f"Stage state {item['kind']}:{item['key']} -> {item['status']} "
                f"({item.get('stage') or 'unscoped'})."
            ),
            payload={
                "kind": item["kind"],
                "key": item["key"],
                "stage": item.get("stage", ""),
                "status": item["status"],
                "has_proof": bool(item.get("proof")),
            },
            run_id=run_id,
        )
        return item

    def list_stage_state(
        self,
        challenge_id: str,
        *,
        kind: str = "",
        stage: str = "",
        status: str = "",
        limit: int = 200,
    ) -> dict:
        return {
            "items": self.db.list_stage_state(
                challenge_id, kind=kind, stage=stage, status=status, limit=limit
            ),
            "summary": self.db.stage_state_summary(challenge_id),
        }

    def harvest_clue_secrets(self, challenge: dict, *, run_id: str = "") -> dict:
        """Promote high-value clue findings to intermediate secrets."""
        mapping = {
            "clue:passwords": "password",
            "clue:usernames": "username",
            "clue:urls": "url",
            "clue:jwts": "token",
        }
        harvested = 0
        for finding in self.db.list_findings(challenge["id"], limit=1000):
            kind = str(finding.get("kind") or "")
            secret_kind = mapping.get(kind)
            if not secret_kind:
                continue
            value = str(finding.get("value") or "").strip()
            if not value:
                continue
            result = self.record_intermediate_secret(
                challenge["id"],
                kind=secret_kind,
                value=value,
                source=str(finding.get("source") or "clue_harvest"),
                note=f"Harvested from {kind}",
                run_id=run_id,
            )
            if not result.get("duplicate"):
                harvested += 1
        return {"harvested": harvested}

    # ------------------------------------------------------------ fragments
    def reconstruct_fragment_flags(
        self, challenge: dict, *, max_artifacts: int = 24, run_id: str = ""
    ) -> dict:
        challenge_id = challenge["id"]
        artifacts = self.db.list_artifacts(challenge_id)[:max_artifacts]
        parts = []
        by_name: dict[str, dict] = {}
        for artifact in artifacts:
            if str(artifact.get("kind") or "") not in TEXT_KINDS:
                continue
            text = self._artifact_text(challenge, artifact, max_chars=200_000)
            if text:
                parts.append({"source": artifact["name"], "text": text})
                by_name[artifact["name"]] = artifact
        raw = reconstruct_fragments(
            parts,
            flag_regex=challenge.get("flag_regex", ""),
            extra_patterns=self._extra_patterns(),
        )
        from .verification import verify

        persisted = []
        for item in raw:
            value = str(item.get("value", "")).strip()
            if not value:
                continue
            evidence_refs = []
            for source in item.get("parts", []) or []:
                artifact = by_name.get(source)
                if artifact:
                    evidence_refs.append({
                        "type": "artifact",
                        "artifact_id": artifact["id"],
                        "source": artifact["name"],
                        "path": artifact["path"],
                        "sha256": artifact.get("sha256", ""),
                    })
            evidence_refs.append({
                "type": "fragment_reconstruction",
                "parts": item.get("parts", []),
                "transform_history": item.get("transform_history", []),
            })
            self.db.add_candidate(
                challenge_id,
                value=value,
                source=str(item.get("source", "fragments")),
                method="fragment_reconstruction",
                confidence=float(item.get("confidence", 0.72)),
                evidence=evidence_refs,
                run_id=run_id,
            )
            persisted.append(item)
        verifications = []
        for item in persisted:
            try:
                verification = verify(
                    self.db, self.settings, challenge, str(item["value"]),
                    source=str(item.get("source", "fragments")),
                    method="fragment_reconstruction",
                )
                verifications.append(verification)
                if verification.get("status") in {"verified", "strong_candidate"}:
                    self.note_verification(
                        challenge_id, str(item["value"]), str(verification["status"]),
                        run_id=run_id,
                    )
            except Exception:  # noqa: BLE001
                LOG.exception("fragment verification failed")
        self.db.add_investigation_event(
            challenge_id,
            kind="fragments_reconstructed",
            summary=f"Reconstructed {len(persisted)} flag candidate(s) from split fragments.",
            payload={"candidates": [item["value"] for item in persisted[:10]], "parts": len(parts)},
            run_id=run_id,
        )
        return {
            "parts": len(parts),
            "candidates": persisted[:50],
            "verifications": verifications[:20],
        }

    # ------------------------------------------------------------ correlation
    def correlate(self, challenge: dict, *, max_artifacts: int = 30, run_id: str = "") -> dict:
        challenge_id = challenge["id"]
        artifacts = self.db.list_artifacts(challenge_id)[:max_artifacts]
        allowed_kinds = ("urls", "ips", "domains", "emails", "hashes", "jwts", "usernames")
        occurrences: dict[tuple[str, str], list[dict]] = {}
        for artifact in artifacts:
            text = self._artifact_text(challenge, artifact, max_chars=1_000_000)
            if not text:
                continue
            clues = extract_clues(text, max_items=50)
            for kind in allowed_kinds:
                for value in clues.get(kind, []):
                    if len(value) < 4:
                        continue
                    key = (kind, value)
                    bucket = occurrences.setdefault(key, [])
                    if all(ref["artifact_id"] != artifact["id"] for ref in bucket):
                        bucket.append({
                            "artifact_id": artifact["id"],
                            "name": artifact["name"],
                            "path": artifact["path"],
                        })
        shared: list[dict] = []
        edges_added = 0
        stored = 0
        for (kind, value), refs in sorted(occurrences.items()):
            if len(refs) < 2:
                continue
            shared.append({
                "kind": kind,
                "value": value[:300],
                "count": len(refs),
                "artifacts": [ref["name"] for ref in refs[:20]],
                "artifact_ids": [ref["artifact_id"] for ref in refs[:20]],
            })
            if stored < 100:
                self.db.add_finding(
                    challenge_id,
                    kind=f"correlation:{kind}",
                    value=value[:2000],
                    source="correlation:" + ",".join(ref["name"] for ref in refs[:5]),
                    confidence=0.55,
                    metadata={
                        "kind": kind,
                        "artifacts": [
                            {"id": ref["artifact_id"], "name": ref["name"]} for ref in refs[:20]
                        ],
                        "count": len(refs),
                    },
                    run_id=run_id,
                )
                stored += 1
            for left_index, left in enumerate(refs[:8]):
                for right in refs[left_index + 1 : 8]:
                    self.db.add_artifact_edge(
                        challenge_id,
                        src_id=left["artifact_id"],
                        dst_id=right["artifact_id"],
                        relation=f"shares_{kind}",
                        detail={"kind": kind, "value_sha256": hashlib.sha256(value.encode()).hexdigest()[:16]},
                    )
                    edges_added += 1
            if len(shared) >= 200:
                break
        self.db.add_investigation_event(
            challenge_id,
            kind="correlation",
            summary=f"Found {len(shared)} shared clue(s) across artifacts.",
            payload={"shared": len(shared), "edges": edges_added, "artifacts": len(artifacts)},
            run_id=run_id,
        )
        return {
            "artifacts_scanned": len(artifacts),
            "shared_count": len(shared),
            "shared": shared[:100],
            "edges_added": edges_added,
        }

    # ------------------------------------------------------------ hypotheses
    def _techniques_for(self, categories: Iterable[str], limit: int = 4) -> list[str]:
        try:
            from .techniques import REGISTRY
        except Exception:  # noqa: BLE001
            return []
        wanted = set(categories)
        scored = []
        for technique in REGISTRY.values():
            if wanted & set(technique.categories) or "all" in technique.categories:
                score = technique.priority + (30 if wanted & set(technique.categories) else 0)
                scored.append((score, technique.id))
        scored.sort(key=lambda item: (-item[0], item[1]))
        return [technique_id for _, technique_id in scored[:limit]]

    def ensure_seed_hypotheses(self, challenge: dict, *, force: bool = False) -> dict:
        challenge_id = challenge["id"]
        existing = self.db.list_hypotheses(challenge_id, limit=500)
        if existing and not force:
            return {"created": 0, "total": len(existing)}
        try:
            from .planner import HYPOTHESES
        except Exception:  # noqa: BLE001
            HYPOTHESES = {}
        classification = self.db.latest_classification(challenge_id) or {}
        primary = str(classification.get("primary") or challenge.get("category") or "misc")
        secondary = [
            str(item) for item in (classification.get("secondary") or [])
            if isinstance(item, str)
        ]
        categories = [primary, *[item for item in secondary if item != primary]]
        created = 0
        for category in categories[:3]:
            seeded = HYPOTHESES.get(category, [])[:8]
            techniques = self._techniques_for([category], limit=4)
            for title in seeded:
                before = len(self.db.list_hypotheses(challenge_id, limit=1000))
                self.db.add_hypothesis(
                    challenge_id,
                    title=title,
                    description=f"Seeded from the {category} category hypothesis set.",
                    category=category,
                    confidence=0.55,
                    evidence=[{"type": "seed", "source": f"category:{category}"}],
                    techniques=techniques,
                )
                after = len(self.db.list_hypotheses(challenge_id, limit=1000))
                if after > before:
                    created += 1

        artifacts = self.db.list_artifacts(challenge_id)
        kinds = {str(item.get("kind") or "") for item in artifacts}
        suffixes = {
            Path(str(item.get("name") or "")).suffix.lower() for item in artifacts
        }
        kind_titles = [
            ("archive", "Archive members contain nested payloads or the flag."),
            ("pcap", "The packet capture contains HTTP/DNS objects or exfiltrated data."),
            ("memory", "The memory image exposes processes, command lines, or credentials."),
            ("disk", "The disk image contains deleted files or filesystem artifacts."),
            ("image", "The image hides data in LSB planes, chunks, or metadata."),
            ("audio", "The audio hides data in LSB, spectrograms, or tone encoding."),
            ("sqlite", "The SQLite database contains hidden rows or WAL artifacts."),
            ("document", "The document contains metadata, embedded objects, or hidden text."),
            ("elf", "The ELF binary validates input against a recoverable constant or routine."),
            ("pe", "The PE binary contains the validation logic or embedded resources."),
            ("python-bytecode", "The Python bytecode can be decompiled or disassembled directly."),
        ]
        for kind, title in kind_titles:
            if kind not in kinds or created >= 16:
                continue
            category = KIND_CATEGORY.get(kind, primary)
            technique_ids = [
                technique_id for technique_id in self._techniques_for([category], limit=12)
                if kind.split("-")[0] in technique_id or category == primary
            ][:4] or self._techniques_for([category], limit=3)
            before = len(self.db.list_hypotheses(challenge_id, limit=1000))
            self.db.add_hypothesis(
                challenge_id,
                title=title,
                description=f"Triggered by an attached {kind} artifact.",
                category=category,
                confidence=0.58,
                evidence=[{"type": "seed", "source": f"artifact_kind:{kind}"}],
                techniques=technique_ids,
            )
            after = len(self.db.list_hypotheses(challenge_id, limit=1000))
            if after > before:
                created += 1
        if ("txt" in {suffix.lstrip(".") for suffix in suffixes} or "text" in kinds) and created < 18:
            self.db.add_hypothesis(
                challenge_id,
                title="A text artifact contains encoded, fragmented, or misleading content.",
                description="Triggered by a text attachment.",
                category=primary,
                confidence=0.5,
                evidence=[{"type": "seed", "source": "artifact_kind:text"}],
                techniques=self._techniques_for([primary], limit=3),
            )
        return {"created": created, "total": len(self.db.list_hypotheses(challenge_id, limit=1000))}

    def update_hypothesis(
        self,
        challenge_id: str,
        hypothesis_id: str,
        *,
        status: str = "",
        confidence: float | None = None,
        evidence: list[dict] | None = None,
        note: str = "",
        techniques: list[str] | None = None,
    ) -> dict | None:
        current = self.db.get_hypothesis(hypothesis_id)
        if not current or current["challenge_id"] != challenge_id:
            raise ValueError(f"hypothesis not found: {hypothesis_id}")
        fields: dict[str, Any] = {}
        if status:
            if status not in HYPOTHESIS_STATUSES:
                raise ValueError(f"invalid hypothesis status: {status}")
            fields["status"] = status
        if confidence is not None:
            if not 0.0 <= float(confidence) <= 1.0:
                raise ValueError("confidence must be 0..1")
            fields["confidence"] = float(confidence)
        if evidence is not None:
            existing = list(current.get("evidence") or [])
            fields["evidence"] = [*existing, *evidence][-100:]
        if note:
            existing = list(fields.get("evidence", current.get("evidence") or []))
            fields["evidence"] = [
                *existing,
                {"type": "note", "note": note[:2000], "at": utc_now()},
            ][-100:]
        if techniques is not None:
            fields["techniques"] = techniques
        updated = self.db.update_hypothesis(hypothesis_id, **fields)
        self.db.add_investigation_event(
            challenge_id,
            kind="hypothesis_updated",
            summary=f"Hypothesis {hypothesis_id}: {fields.get('status') or 'updated'}",
            payload={"hypothesis_id": hypothesis_id, "status": fields.get("status", ""), "note": note[:500]},
        )
        return updated

    def rank_hypotheses(
        self, challenge_id: str, *, include_closed: bool = False
    ) -> list[dict]:
        hypotheses = self.db.list_hypotheses(challenge_id, limit=500)
        steps = self.db.list_steps_for_challenge(challenge_id, limit=500)
        step_status: dict[str, list[str]] = {}
        for step in steps:
            step_status.setdefault(str(step.get("technique_id") or ""), []).append(
                str(step.get("status") or "")
            )
        ranked = []
        for item in hypotheses:
            status = str(item.get("status") or "open")
            if not include_closed and status == "refuted":
                continue
            confidence = float(item.get("confidence") or 0.0)
            evidence = item.get("evidence") or []
            non_seed = [ref for ref in evidence if ref.get("type") != "seed"]
            score = confidence
            score += min(0.2, 0.04 * len(non_seed))
            score += {"supported": 0.1, "confirmed": 0.2, "refuted": -0.3}.get(status, 0.0)
            techniques = list(item.get("techniques") or [])
            attempted = [tech for tech in techniques if tech in step_status]
            if techniques and not attempted:
                score += 0.08
            if techniques and len(attempted) == len(techniques) and all(
                all(st in {"failed", "timeout", "skipped"} for st in step_status.get(tech, []))
                for tech in techniques
            ):
                score -= 0.12
            ranked.append({
                **item,
                "rank_score": round(max(0.0, min(1.5, score)), 3),
                "evidence_count": len(non_seed),
                "attempted_techniques": attempted,
            })
        ranked.sort(key=lambda item: (-item["rank_score"], -float(item.get("confidence") or 0), item["id"]))
        for index, item in enumerate(ranked, start=1):
            item["rank"] = index
        return ranked

    def attack_tree(
        self, challenge_id: str, *, record_event: bool = False
    ) -> dict[str, Any]:
        """Build a bounded attack tree from hypotheses, evidence, and stage proofs."""
        from .attack_tree import build_attack_tree

        challenge = self.db.get_challenge(challenge_id) or {}
        classification = self.db.latest_classification(challenge_id) or {}
        category = str(
            classification.get("primary")
            or challenge.get("category")
            or "misc"
        ).lower()
        hypotheses = self.rank_hypotheses(challenge_id, include_closed=True)
        stage_state = self.db.list_stage_state(challenge_id, limit=500)
        tree = build_attack_tree(hypotheses, stage_state, category=category)
        if record_event:
            branch = tree.get("next_branch") or {}
            self.db.add_investigation_event(
                challenge_id,
                kind="attack_tree",
                summary=(
                    "Attack tree frontier: "
                    f"{len(tree.get('frontier') or [])} branch(es); next="
                    f"{branch.get('title', 'none')[:160]}"
                ),
                payload={
                    "summary": tree.get("summary") or {},
                    "next_branch_id": branch.get("id", ""),
                    "next_branch_source": branch.get("source", ""),
                    "proof_gate": branch.get("proof_gate") or {},
                },
            )
        return tree

    def note_technique_result(
        self,
        challenge_id: str,
        technique_id: str,
        result: Any,
        *,
        run_id: str = "",
        category: str = "",
    ) -> dict:
        status = str(getattr(result, "status", None) or (result or {}).get("status") or "")
        summary = str(getattr(result, "summary", None) or (result or {}).get("summary") or "")[:500]
        maybe_candidates = getattr(result, "candidates", None)
        if maybe_candidates is None and isinstance(result, dict):
            maybe_candidates = result.get("candidates", [])
        candidate_values = []
        for item in maybe_candidates or []:
            value = item.get("value") if isinstance(item, dict) else str(item)
            if value:
                candidate_values.append(str(value))
        findings = getattr(result, "findings", None)
        if findings is None and isinstance(result, dict):
            findings = result.get("findings", [])
        clues = getattr(result, "clues", None)
        if clues is None and isinstance(result, dict):
            clues = result.get("clues", [])
        evidence = {
            "type": "technique_result",
            "technique_id": technique_id,
            "status": status,
            "summary": summary,
            "candidates": candidate_values[:5],
            "findings": len(findings or []),
            "clues": len(clues or []),
            "run_id": run_id,
            "at": utc_now(),
        }
        updated = []
        negative = status in {"failed", "timeout"}
        for hypothesis in self.db.list_hypotheses(challenge_id, limit=500):
            if hypothesis.get("status") in {"confirmed", "refuted"}:
                continue
            techniques = list(hypothesis.get("techniques") or [])
            matches_technique = technique_id in techniques
            matches_category = bool(category) and hypothesis.get("category") == category
            if not matches_technique and not matches_category:
                continue
            confidence = float(hypothesis.get("confidence") or 0.5)
            new_status = str(hypothesis.get("status") or "open")
            if candidate_values:
                confidence = min(0.98, confidence + (0.12 if matches_technique else 0.06))
                new_status = "supported"
            elif negative:
                confidence = max(0.05, confidence - (0.06 if matches_technique else 0.02))
            elif findings or clues:
                confidence = min(0.95, confidence + 0.03)
            evidence_list = [*(hypothesis.get("evidence") or []), evidence][-100:]
            record = self.db.update_hypothesis(
                hypothesis["id"], status=new_status, confidence=round(confidence, 3),
                evidence=evidence_list,
            )
            if record:
                updated.append(record["id"])
        self.db.add_investigation_event(
            challenge_id,
            kind="technique_result",
            summary=f"{technique_id}: {status} ({len(candidate_values)} candidate(s))",
            payload=evidence,
            run_id=run_id,
        )
        return {"updated": updated}

    def note_verification(
        self, challenge_id: str, value: str, status: str, *, run_id: str = ""
    ) -> dict:
        updated = []
        if status not in {"verified", "strong_candidate"}:
            return {"updated": updated}
        # Only promote the currently strongest hypotheses; one recovered
        # candidate must not mark every open hypothesis as supported.
        candidates = [
            item for item in self.db.list_hypotheses(challenge_id, limit=500)
            if item.get("status") != "confirmed"
        ]
        candidates.sort(key=lambda item: -float(item.get("confidence") or 0))
        for hypothesis in candidates[:2]:
            if hypothesis.get("status") == "confirmed":
                continue
            evidence = [*(hypothesis.get("evidence") or []), {
                "type": "verification",
                "value": value[:200],
                "status": status,
                "at": utc_now(),
            }][-100:]
            confidence = float(hypothesis.get("confidence") or 0.5)
            new_status = "confirmed" if status == "verified" else "supported"
            confidence = 0.99 if status == "verified" else min(0.98, max(confidence, 0.8))
            record = self.db.update_hypothesis(
                hypothesis["id"], status=new_status, confidence=confidence, evidence=evidence
            )
            if record:
                updated.append(record["id"])
        self.db.add_investigation_event(
            challenge_id,
            kind="verification",
            summary=f"Candidate {status}: {value[:80]}",
            payload={"value": value[:200], "status": status},
            run_id=run_id,
        )
        return {"updated": updated}

    # ------------------------------------------------------------ failures
    @staticmethod
    def _classify_failure(error: str, status: str) -> str:
        lowered = (error or "").lower()
        if status == "timeout" or "timed out" in lowered or "timeout" in lowered:
            return "timeout"
        if any(token in lowered for token in (
            "not installed", "no such file", "command not found", "not found",
            "missing dependency", "modulenotfounderror", "importerror",
        )):
            return "missing_dependency"
        if any(token in lowered for token in (
            "permission denied", "connection refused", "network", "blocked",
            "not allowed", "outside", "scope", "unauthorized",
        )):
            return "authorization_or_network_boundary"
        if any(token in lowered for token in (
            "invalid", "decode", "corrupt", "parse", "badzip", "unpack", "unsupported",
        )):
            return "bad_input_or_format"
        return "execution_error"

    def failure_analysis(self, challenge_id: str) -> dict:
        failures = self.db.list_failed_steps(challenge_id, limit=300)
        try:
            from .techniques import REGISTRY
        except Exception:  # noqa: BLE001
            REGISTRY = {}
        failed_ids = {str(item.get("technique_id") or "") for item in failures}
        groups: dict[str, dict] = {}
        enriched: list[dict] = []
        for step in failures:
            technique_id = str(step.get("technique_id") or "")
            error = str(step.get("error") or (step.get("output_json") or {}).get("error") or step.get("summary") or "")
            status = str(step.get("status") or "")
            reason = self._classify_failure(error, status)
            technique = REGISTRY.get(technique_id)
            categories = list(getattr(technique, "categories", []) or [])
            key = f"{technique_id}:{reason}"
            group = groups.setdefault(key, {
                "technique_id": technique_id,
                "reason": reason,
                "count": 0,
                "steps": [],
            })
            group["count"] += 1
            if len(group["steps"]) < 5:
                group["steps"].append({
                    "step_id": step.get("id"),
                    "status": status,
                    "dedup_key": step.get("dedup_key", ""),
                    "error": error[:300],
                })
            alternatives = []
            if technique is not None:
                candidates = []
                for other in REGISTRY.values():
                    if other.id in failed_ids or other.id == technique_id:
                        continue
                    if set(categories) & set(other.categories) or "all" in other.categories:
                        score = other.priority + (25 if set(categories) & set(other.categories) else 0)
                        candidates.append((score, other))
                candidates.sort(key=lambda pair: (-pair[0], pair[1].id))
                for _, other in candidates[:3]:
                    alternatives.append({
                        "technique_id": other.id,
                        "title": other.title,
                        "requires_network": other.requires_network,
                        "requires_execution": other.requires_execution,
                    })
            enriched.append({
                "step_id": step.get("id"),
                "technique_id": technique_id,
                "status": status,
                "reason": reason,
                "error": error[:500],
                "categories": categories,
                "alternatives": alternatives,
            })
        if failures:
            self.db.add_investigation_event(
                challenge_id,
                kind="failure_analysis",
                summary=f"Analyzed {len(failures)} failed step(s) across {len(groups)} group(s).",
                payload={"groups": list(groups.keys())[:20]},
            )
        return {
            "failure_count": len(failures),
            "groups": sorted(groups.values(), key=lambda item: -item["count"]),
            "failures": enriched[:100],
        }

    # ------------------------------------------------------------ overlooked / next
    def overlooked_evidence(self, challenge_id: str) -> dict:
        artifacts = self.db.list_artifacts(challenge_id)
        edges = self.db.list_artifact_edges(challenge_id)
        parents_with_children = {edge["src_id"] for edge in edges}
        findings = self.db.list_findings(challenge_id, limit=1000)
        finding_sources = {str(item.get("source") or "") for item in findings}
        items: list[dict] = []

        for artifact in artifacts:
            status = str(artifact.get("scan_status") or "discovered")
            if status in {"discovered", "error"}:
                items.append({
                    "kind": "artifact_not_scanned",
                    "priority": 85 if status == "discovered" else 70,
                    "artifact_id": artifact["id"],
                    "name": artifact["name"],
                    "reason": f"Artifact status is '{status}'; flag scan has not completed.",
                    "suggested_action": "investigation_scan_artifacts",
                })
            metadata = artifact.get("metadata") or {}
            if (
                str(artifact.get("kind") or "") == "archive"
                or int(metadata.get("archive_entries") or 0) > 0
            ) and artifact["id"] not in parents_with_children and metadata.get("archive_entries"):
                items.append({
                    "kind": "archive_not_extracted",
                    "priority": 80,
                    "artifact_id": artifact["id"],
                    "name": artifact["name"],
                    "reason": "Archive advertises members but no extracted child artifacts exist.",
                    "suggested_action": "investigation_bootstrap",
                })
            embedded = metadata.get("embedded_signatures") or []
            if embedded and not parents_with_children:
                items.append({
                    "kind": "embedded_signatures_unreviewed",
                    "priority": 60,
                    "artifact_id": artifact["id"],
                    "name": artifact["name"],
                    "reason": (
                        f"{len(embedded)} embedded file signature(s) found at offsets "
                        f"{[entry.get('offset') for entry in embedded[:5]]}; no carved artifacts are recorded."
                    ),
                    "suggested_action": "carve_or_run_forensics",
                })
            if (
                str(artifact.get("origin") or "") == "extracted"
                and artifact["name"] not in finding_sources
                and not any(artifact["name"] in source for source in finding_sources)
                and artifact.get("scan_status") == "scanned"
                and not (artifact.get("scan_json") or {}).get("candidate_count")
            ):
                items.append({
                    "kind": "extracted_member_no_findings",
                    "priority": 45,
                    "artifact_id": artifact["id"],
                    "name": artifact["name"],
                    "reason": "Extracted member was scanned with no candidates and no findings reference it.",
                    "suggested_action": "review_or_run_category_tools",
                })
            if artifact.get("scan_status") == "skipped_large":
                items.append({
                    "kind": "artifact_scan_skipped_large",
                    "priority": 55,
                    "artifact_id": artifact["id"],
                    "name": artifact["name"],
                    "reason": "Artifact exceeded the automatic scan cap; use targeted analysis on slices.",
                    "suggested_action": "targeted_large_file_analysis",
                })

        steps = self.db.list_steps_for_challenge(challenge_id, limit=500)
        step_techniques = {str(step.get("technique_id") or "") for step in steps if step.get("status") in {"ok", "success"}}
        manual_steps = self.db.list_manual_steps(challenge_id) if hasattr(self.db, "list_manual_steps") else []
        if manual_steps:
            step_techniques.update(str(item.get("title") or "") for item in manual_steps)
        for hypothesis in self.rank_hypotheses(challenge_id):
            if hypothesis.get("status") not in {"open", "supported"}:
                continue
            evidence = [ref for ref in (hypothesis.get("evidence") or []) if ref.get("type") != "seed"]
            techniques = list(hypothesis.get("techniques") or [])
            untried = [tech for tech in techniques if tech not in step_techniques]
            if not evidence and untried:
                items.append({
                    "kind": "hypothesis_untested",
                    "priority": 65,
                    "hypothesis_id": hypothesis["id"],
                    "title": hypothesis["title"],
                    "reason": "Hypothesis has only seed evidence and no linked technique has produced a result.",
                    "suggested_action": "run_technique",
                    "suggested_techniques": untried[:3],
                })

        latest_verification: dict[str, str] = {}
        for record in self.db.list_verifications(challenge_id, limit=500):
            latest_verification[str(record.get("candidate") or "")] = str(record.get("status") or "")
        for candidate in self.db.list_candidates(challenge_id):
            status = str(candidate.get("status") or "candidate")
            verification_status = latest_verification.get(str(candidate.get("value") or ""), "")
            has_strong = verification_status in {"strong_candidate", "verified"}
            if status == "candidate" and not has_strong:
                items.append({
                    "kind": "candidate_needs_verification",
                    "priority": 75,
                    "candidate": candidate["value"][:200],
                    "reason": "Candidate exists but has only weak evidence; call verify_flag or add artifact provenance.",
                    "suggested_action": "verify_flag",
                })
        items.sort(key=lambda item: -int(item.get("priority") or 0))
        return {
            "count": len(items),
            "items": items[:100],
            "coverage": self.coverage(challenge_id),
        }

    def next_actions(self, challenge_id: str, *, limit: int = 12) -> list[dict]:
        actions: list[dict] = []
        overlooked = self.overlooked_evidence(challenge_id)
        failures = self.failure_analysis(challenge_id)
        for item in overlooked["items"]:
            kind = item["kind"]
            if kind == "artifact_not_scanned":
                actions.append({
                    "priority": item["priority"],
                    "action": "scan_artifact",
                    "tool": "investigation_scan_artifacts",
                    "arguments": {"challenge_id": challenge_id, "limit": 10},
                    "reason": item["reason"],
                    "artifact_id": item.get("artifact_id", ""),
                })
            elif kind == "archive_not_extracted":
                actions.append({
                    "priority": item["priority"],
                    "action": "bootstrap_extract",
                    "tool": "investigation_bootstrap",
                    "arguments": {"challenge_id": challenge_id, "extract": True},
                    "reason": item["reason"],
                    "artifact_id": item.get("artifact_id", ""),
                })
            elif kind == "candidate_needs_verification":
                actions.append({
                    "priority": item["priority"],
                    "action": "verify_candidate",
                    "tool": "verify_flag",
                    "arguments": {"challenge_id": challenge_id, "candidate": item.get("candidate", "")},
                    "reason": item["reason"],
                })
            elif kind == "hypothesis_untested":
                techniques = item.get("suggested_techniques") or []
                if techniques:
                    actions.append({
                        "priority": item["priority"],
                        "action": "run_hypothesis_technique",
                        "tool": "run_technique",
                        "arguments": {
                            "challenge_id": challenge_id,
                            "technique_id": techniques[0],
                            "allow_network": False,
                            "allow_execution": False,
                        },
                        "reason": item["reason"],
                        "hypothesis_id": item.get("hypothesis_id", ""),
                        "alternatives": techniques[1:],
                    })
            else:
                actions.append({
                    "priority": item["priority"],
                    "action": item.get("suggested_action", "review"),
                    "tool": "investigation_status",
                    "arguments": {"challenge_id": challenge_id},
                    "reason": item["reason"],
                    "artifact_id": item.get("artifact_id", ""),
                })
        for failure in failures["failures"][:5]:
            alternative = (failure.get("alternatives") or [None])[0]
            if alternative:
                actions.append({
                    "priority": 50,
                    "action": "retry_with_alternative",
                    "tool": "run_technique",
                    "arguments": {
                        "challenge_id": challenge_id,
                        "technique_id": alternative["technique_id"],
                        # Suggested actions never pre-authorize network or
                        # execution; the operator/agent must pass opt-in flags.
                        "allow_network": False,
                        "allow_execution": False,
                    },
                    "requires_network": bool(alternative.get("requires_network")),
                    "requires_execution": bool(alternative.get("requires_execution")),
                    "reason": (
                        f"{failure['technique_id']} failed ({failure['reason']}); "
                        f"try {alternative['technique_id']} instead."
                    ),
                    "failed_technique": failure["technique_id"],
                })
        for hypothesis in self.rank_hypotheses(challenge_id)[:5]:
            if hypothesis.get("status") not in {"open", "supported"}:
                continue
            techniques = [
                tech for tech in (hypothesis.get("techniques") or [])
                if tech not in (hypothesis.get("attempted_techniques") or [])
            ]
            if not techniques:
                continue
            actions.append({
                "priority": int(min(70, 40 + hypothesis["rank_score"] * 25)),
                "action": "advance_hypothesis",
                "tool": "run_technique",
                "arguments": {
                    "challenge_id": challenge_id,
                    "technique_id": techniques[0],
                    "allow_network": False,
                    "allow_execution": False,
                },
                "reason": f"Hypothesis '{hypothesis['title']}' is open and {techniques[0]} has not run.",
                "hypothesis_id": hypothesis["id"],
                "alternatives": techniques[1:3],
            })
        # Deduplicate by (action, tool, technique/artifact/candidate) and sort.
        seen: set[str] = set()
        unique: list[dict] = []
        for action in sorted(actions, key=lambda item: -int(item.get("priority") or 0)):
            args = action.get("arguments") or {}
            key = "|".join([
                str(action.get("action")),
                str(action.get("tool")),
                str(args.get("technique_id") or args.get("artifact_id") or args.get("candidate") or ""),
            ])
            if key in seen:
                continue
            seen.add(key)
            unique.append(action)
            if len(unique) >= limit:
                break
        return unique

    # ------------------------------------------------------------ coverage/summary/graph
    def coverage(self, challenge_id: str) -> dict:
        artifacts = self.db.list_artifacts(challenge_id)
        edges = self.db.list_artifact_edges(challenge_id)
        status_counts: dict[str, int] = {}
        kind_counts: dict[str, int] = {}
        for artifact in artifacts:
            status = str(artifact.get("scan_status") or "discovered")
            status_counts[status] = status_counts.get(status, 0) + 1
            kind = str(artifact.get("kind") or "unknown")
            kind_counts[kind] = kind_counts.get(kind, 0) + 1
        hypotheses = self.db.list_hypotheses(challenge_id, limit=1000)
        hypothesis_counts: dict[str, int] = {}
        for item in hypotheses:
            status = str(item.get("status") or "open")
            hypothesis_counts[status] = hypothesis_counts.get(status, 0) + 1
        total = len(artifacts)
        scanned = sum(
            count for status, count in status_counts.items()
            if status in {"scanned", "skipped_large"}
        )
        return {
            "artifact_count": total,
            "scanned_count": scanned,
            "artifact_coverage": round(scanned / total, 3) if total else 0.0,
            "scan_status": status_counts,
            "artifact_kinds": kind_counts,
            "edge_count": len(edges),
            "hypothesis_count": len(hypotheses),
            "hypothesis_status": hypothesis_counts,
        }

    def summary(self, challenge_id: str) -> dict:
        coverage = self.coverage(challenge_id)
        ranked = self.rank_hypotheses(challenge_id)
        events = self.db.list_investigation_events(challenge_id, limit=8)
        return {
            **coverage,
            "top_hypotheses": [
                {
                    "id": item["id"],
                    "title": item["title"],
                    "status": item["status"],
                    "confidence": item["confidence"],
                    "rank_score": item["rank_score"],
                    "techniques": item.get("techniques", [])[:4],
                }
                for item in ranked[:5]
            ],
            "recent_events": [
                {
                    "kind": item["kind"],
                    "summary": item["summary"][:300],
                    "created_at": item["created_at"],
                }
                for item in events
            ],
        }

    def artifact_graph(self, challenge_id: str) -> dict:
        artifacts = self.db.list_artifacts(challenge_id)
        edges = self.db.list_artifact_edges(challenge_id)
        nodes = []
        for artifact in artifacts:
            metadata = artifact.get("metadata") or {}
            nodes.append({
                "id": artifact["id"],
                "name": artifact["name"],
                "path": artifact["path"],
                "kind": artifact.get("kind", ""),
                "mime": artifact.get("mime", ""),
                "size": artifact.get("size", 0),
                "sha256": artifact.get("sha256", ""),
                "parent_id": artifact.get("parent_id", ""),
                "relation": artifact.get("relation", ""),
                "origin": artifact.get("origin", ""),
                "depth": artifact.get("depth", 0),
                "scan_status": artifact.get("scan_status", ""),
                "scan": artifact.get("scan_json") or {},
                "archive_entries": metadata.get("archive_entries", 0),
                "embedded_signature_count": len(metadata.get("embedded_signatures") or []),
            })
        children: dict[str, list[str]] = {}
        for edge in edges:
            children.setdefault(edge["src_id"], []).append(edge["dst_id"])
        roots = [node["id"] for node in nodes if not node.get("parent_id")]
        return {
            "nodes": nodes,
            "edges": [
                {
                    "id": edge["id"],
                    "src": edge["src_id"],
                    "dst": edge["dst_id"],
                    "relation": edge["relation"],
                    "detail": edge.get("detail_json") or {},
                }
                for edge in edges
            ],
            "roots": roots,
            "children": children,
            "stats": self.coverage(challenge_id),
        }

    # ------------------------------------------------------------ resume/export
    def resume_state(self, challenge_id: str) -> dict:
        runs = self.db.list_runs(challenge_id, limit=10)
        active = self.db.active_run(challenge_id)
        steps = self.db.list_steps_for_challenge(challenge_id, limit=500)
        status_counts: dict[str, int] = {}
        completed_techniques = set()
        failed_techniques = set()
        for step in steps:
            status = str(step.get("status") or "")
            status_counts[status] = status_counts.get(status, 0) + 1
            if status in {"ok", "success"}:
                completed_techniques.add(str(step.get("technique_id") or ""))
            if status in {"failed", "timeout"}:
                failed_techniques.add(str(step.get("technique_id") or ""))
        pending_artifacts = [
            artifact["id"] for artifact in self.db.list_artifacts(challenge_id)
            if artifact.get("scan_status") in {"discovered", "error"}
        ]
        hypotheses = self.rank_hypotheses(challenge_id)
        open_hypotheses = [
            item["id"] for item in hypotheses if item.get("status") in {"open", "supported"}
        ]
        stage_items = self.db.list_stage_state(challenge_id, limit=100)
        stage_summary = self.db.stage_state_summary(challenge_id)
        interrupted = [
            run for run in runs
            if str(run.get("status") or "") in {"interrupted", "running"}
        ]
        return {
            "challenge_id": challenge_id,
            "active_run": active["id"] if active else "",
            "latest_run": (
                {
                    "id": runs[0]["id"],
                    "status": runs[0]["status"],
                    "started_at": runs[0]["started_at"],
                    "finished_at": runs[0].get("finished_at", ""),
                    "stop_reason": (runs[0].get("progress_json") or {}).get("stop_reason", ""),
                }
                if runs else None
            ),
            "runs_total": len(runs),
            "resumable_runs": [run["id"] for run in interrupted],
            "step_status": status_counts,
            "completed_techniques": sorted(completed_techniques),
            "failed_techniques": sorted(failed_techniques),
            "pending_artifacts": pending_artifacts[:50],
            "open_hypotheses": open_hypotheses[:50],
            "stage_state_summary": stage_summary,
            "stage_state": [
                {
                    "kind": item.get("kind", ""),
                    "key": item.get("key", ""),
                    "stage": item.get("stage", ""),
                    "status": item.get("status", ""),
                    "source": item.get("source", ""),
                    "proof": item.get("proof", ""),
                    "updated_at": item.get("updated_at", ""),
                }
                for item in stage_items[:100]
            ],
            "candidates": self.db.list_candidates(challenge_id)[:20],
            "can_resume": bool(
                active or interrupted or pending_artifacts or open_hypotheses
            ),
            "how_to_resume": (
                "Call start_autonomous_solve(challenge_id=..., resume=true) to skip "
                "techniques already completed successfully on the same evidence; then "
                "use investigation_next_actions for new evidence."
            ),
            "next_actions": self.next_actions(challenge_id, limit=5),
        }

    def export(self, challenge: dict, *, write_files: bool = True) -> dict:
        challenge_id = challenge["id"]
        graph = self.artifact_graph(challenge_id)
        hypotheses = self.rank_hypotheses(challenge_id, include_closed=True)
        failures = self.failure_analysis(challenge_id)
        overlooked = self.overlooked_evidence(challenge_id)
        actions = self.next_actions(challenge_id, limit=20)
        events = self.db.list_investigation_events(challenge_id, limit=500)
        manual_steps = self.db.list_manual_steps(challenge_id)
        runs = self.db.list_runs(challenge_id, limit=20)
        stage_state_items = self.db.list_stage_state(challenge_id, limit=200)
        stage_state_summary = self.db.stage_state_summary(challenge_id)
        payload = {
            "challenge_id": challenge_id,
            "name": challenge.get("name", ""),
            "generated_at": utc_now(),
            "coverage": self.coverage(challenge_id),
            "graph": graph,
            "hypotheses": hypotheses,
            "failure_analysis": failures,
            "overlooked_evidence": overlooked,
            "next_actions": actions,
            "stage_state": {
                "summary": stage_state_summary,
                "items": [
                    {
                        "kind": item.get("kind", ""),
                        "key": item.get("key", ""),
                        "stage": item.get("stage", ""),
                        "status": item.get("status", ""),
                        "confidence": item.get("confidence", 0.0),
                        "source": item.get("source", ""),
                        "proof": item.get("proof", ""),
                        "metadata": item.get("metadata_json") or {},
                        "value_length": len(str(item.get("value") or "")),
                        "created_at": item.get("created_at", ""),
                        "updated_at": item.get("updated_at", ""),
                    }
                    for item in stage_state_items
                ],
            },
            "runs": [
                {"id": run["id"], "status": run["status"], "started_at": run["started_at"],
                 "finished_at": run.get("finished_at", "")}
                for run in runs
            ],
            "manual_steps": [
                {"title": step.get("title"), "phase": step.get("phase"),
                 "action": step.get("action"), "command": step.get("command"),
                 "status": step.get("status"), "created_at": step.get("created_at")}
                for step in manual_steps
            ],
            "events": events,
        }
        paths = {}
        if write_files:
            workspace = self._workspace(challenge)
            evidence_dir = workspace / "evidence"
            evidence_dir.mkdir(parents=True, exist_ok=True)
            json_path = evidence_dir / "investigation.json"
            json_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
            paths["json"] = str(json_path)
            reports_dir = Path(self.settings.reports_dir)
            reports_dir.mkdir(parents=True, exist_ok=True)
            markdown_path = reports_dir / f"investigation-{challenge_id}.md"
            markdown_path.write_text(self._render_markdown(payload), encoding="utf-8")
            paths["markdown"] = str(markdown_path)
        return {"ok": True, "challenge_id": challenge_id, "paths": paths, "payload": payload}

    @staticmethod
    def _render_markdown(payload: dict) -> str:
        lines = [
            f"# Investigation: {payload.get('name') or payload.get('challenge_id')}",
            "",
            f"_Generated {payload.get('generated_at')}_",
            "",
            "## Coverage",
            "",
            f"- Artifacts: {payload['coverage'].get('artifact_count', 0)} "
            f"({payload['coverage'].get('scanned_count', 0)} scanned, "
            f"{payload['coverage'].get('artifact_coverage', 0):.0%})",
            f"- Artifact edges: {payload['coverage'].get('edge_count', 0)}",
            f"- Hypotheses: {payload['coverage'].get('hypothesis_count', 0)}",
            "",
            "## Artifact graph",
            "",
            "| Artifact | Kind | Parent | Relation | Scan | Size |",
            "| --- | --- | --- | --- | --- | ---: |",
        ]
        names = {node["id"]: node["name"] for node in payload["graph"]["nodes"]}
        for node in payload["graph"]["nodes"]:
            parent = names.get(node.get("parent_id", ""), node.get("parent_id", "") or "-")
            lines.append(
                f"| {node['name']} | {node.get('kind', '')} | {parent} | "
                f"{node.get('relation', '') or '-'} | {node.get('scan_status', '')} | {node.get('size', 0)} |"
            )
        lines.extend([
            "",
            "## Hypotheses",
            "",
            "| Rank | Status | Score | Confidence | Hypothesis | Techniques |",
            "| ---: | --- | ---: | ---: | --- | --- |",
        ])
        for item in payload.get("hypotheses", []):
            lines.append(
                f"| {item.get('rank', '')} | {item.get('status', '')} | "
                f"{item.get('rank_score', '')} | {item.get('confidence', '')} | "
                f"{str(item.get('title', '')).replace('|', '/')} | "
                f"{', '.join(item.get('techniques', [])[:4])} |"
            )
        lines.extend(["", "## Failure analysis", ""])
        failures = payload.get("failure_analysis") or {}
        if not failures.get("failures"):
            lines.append("No failed steps recorded.")
        else:
            for failure in failures["failures"][:30]:
                lines.append(
                    f"- `{failure.get('technique_id')}` ({failure.get('reason')}): "
                    f"{failure.get('error', '')}"
                )
        lines.extend(["", "## Next actions", ""])
        actions = payload.get("next_actions") or []
        if not actions:
            lines.append("No immediate recommended actions.")
        for action in actions:
            lines.append(
                f"- (P{action.get('priority')}) **{action.get('action')}** via "
                f"`{action.get('tool')}`: {action.get('reason')}"
            )
        lines.extend(["", "## Recorded manual steps", ""])
        steps = payload.get("manual_steps") or []
        if not steps:
            lines.append("No manual steps recorded.")
        for step in steps:
            lines.append(
                f"- [{step.get('status')}] {step.get('title')} "
                f"({step.get('phase', 'analysis')}) — {step.get('action', '')[:200]}"
            )
        return "\n".join(lines) + "\n"

    # ------------------------------------------------------------ ad-hoc technique execution
    def run_registered_technique(
        self,
        challenge: dict,
        technique_id: str,
        *,
        allow_network: bool = False,
        allow_execution: bool = False,
        timeout: int | None = None,
    ) -> dict:
        """Run one registered local technique in the calling context.

        Used by hypothesis-driven investigation (`run_technique` tool). Network
        and execution stay opt-in. A context seal guarantees a timed-out worker
        cannot write into the database afterwards.
        """
        try:
            from .techniques import REGISTRY
        except Exception as exc:  # noqa: BLE001
            raise RuntimeError(f"technique registry unavailable: {exc}") from exc
        technique = REGISTRY.get(technique_id)
        if technique is None:
            raise ValueError(f"unknown technique: {technique_id}")
        if technique.requires_network and not allow_network:
            raise PermissionError("technique requires allow_network=true")
        if technique.requires_execution and not allow_execution:
            raise PermissionError("technique requires allow_execution=true")
        classification = self.db.latest_classification(challenge["id"]) or {}
        attachments = self.db.list_attachments(challenge["id"])
        derived = [str(self._artifact_path(challenge, artifact))
                   for artifact in self.db.list_artifacts(challenge["id"])
                   if artifact.get("origin") == "extracted"]
        run_id = new_id("inv")
        budget = {
            "allow_network": bool(allow_network),
            "allow_execution": bool(allow_execution),
        }
        from .techniques.base import TechniqueContext

        context = TechniqueContext(
            settings=self.settings,
            db=self.db,
            challenge=challenge,
            attachments=attachments,
            classification=classification,
            run_id=run_id,
            budget=budget,
            derived_files=derived,
        )
        started = time.monotonic()
        context.deadline = started + float(timeout or self.settings.technique_timeout_seconds)
        from .models import TechniqueResult

        limit_seconds = float(timeout or self.settings.technique_timeout_seconds)
        pool = concurrent.futures.ThreadPoolExecutor(max_workers=1)
        future = pool.submit(technique.runner, context)
        try:
            result = future.result(timeout=limit_seconds)
            context.close()
            if not isinstance(result, TechniqueResult):
                result = TechniqueResult(
                    technique_id=technique.id, status="failed",
                    error="technique returned an invalid result",
                )
        except concurrent.futures.TimeoutError:
            context.close()
            result = TechniqueResult(
                technique_id=technique.id, status="timeout",
                error=f"technique exceeded {limit_seconds:.0f}s",
            )
        except Exception as exc:  # noqa: BLE001 - surface failure without crashing the server
            context.close()
            result = TechniqueResult(
                technique_id=technique.id, status="failed",
                error=f"{type(exc).__name__}: {exc}"[:4000],
            )
        finally:
            pool.shutdown(wait=False)
        result.duration_ms = int((time.monotonic() - started) * 1000)
        for item in result.candidates:
            value = item.get("value") if isinstance(item, dict) else str(item)
            if not value:
                continue
            self.db.add_candidate(
                challenge["id"],
                value=value,
                source=str(item.get("source", technique.id)) if isinstance(item, dict) else technique.id,
                method=str(item.get("method", technique.id)) if isinstance(item, dict) else technique.id,
                confidence=float(item.get("confidence", 0.5)) if isinstance(item, dict) else 0.5,
                evidence=[item] if isinstance(item, dict) else [],
                run_id=run_id,
            )
            try:
                from .verification import verify
                verify(
                    self.db, self.settings, challenge, str(value),
                    source=str(item.get("source", technique.id)) if isinstance(item, dict) else technique.id,
                    method=str(item.get("method", technique.id)) if isinstance(item, dict) else technique.id,
                )
            except Exception:  # noqa: BLE001
                LOG.exception("verification failed for run_technique candidate")
        for finding in result.findings:
            if isinstance(finding, dict) and finding.get("value"):
                self.db.add_finding(
                    challenge["id"],
                    kind=str(finding.get("kind", "finding")),
                    value=str(finding["value"]),
                    source=str(finding.get("source", technique.id)),
                    confidence=float(finding.get("confidence", 0.5)),
                    metadata=finding.get("metadata") if isinstance(finding.get("metadata"), dict) else None,
                    run_id=run_id,
                )
        for clue in result.clues:
            if isinstance(clue, dict) and clue.get("value"):
                self.db.add_finding(
                    challenge["id"],
                    kind=f"clue:{clue.get('kind', 'misc')}",
                    value=str(clue["value"]),
                    source=str(clue.get("source", technique.id)),
                    confidence=0.4,
                    run_id=run_id,
                )
        try:
            self.db.add_manual_step(
                challenge["id"],
                phase="investigation",
                title=f"run_technique: {technique.id}",
                action=technique.title,
                output=(result.summary or result.error)[:4000],
                status="success" if result.status in {"ok", "no_signal"} else result.status,
                evidence=[{"technique_id": technique.id, "run_id": run_id, "status": result.status}],
                duration_ms=result.duration_ms,
            )
        except Exception:  # noqa: BLE001 - manual step log is best-effort
            LOG.debug("manual step write failed", exc_info=True)
        self.db.add_investigation_event(
            challenge["id"],
            kind="technique_executed",
            summary=f"Ran {technique.id}: {result.status}",
            payload={
                "technique_id": technique.id,
                "status": result.status,
                "candidates": len(result.candidates),
                "findings": len(result.findings),
                "duration_ms": result.duration_ms,
            },
            run_id=run_id,
        )
        try:
            self.note_technique_result(
                challenge["id"], technique.id, result, run_id=run_id,
                category=(technique.categories or ["misc"])[0],
            )
        except Exception:  # noqa: BLE001
            LOG.exception("could not update hypotheses after run_technique")
        return {
            "run_id": run_id,
            "technique": technique.spec().model_dump(),
            "result": result.model_dump(),
            "evidence": self.db.list_candidates(challenge["id"])[:10],
            "next_actions": self.next_actions(challenge["id"], limit=5),
        }


def run_with_timeout(func, *, timeout: float):
    """Small helper used by tests/scripts for bounded synchronous calls."""
    with concurrent.futures.ThreadPoolExecutor(max_workers=1) as pool:
        future = pool.submit(func)
        return future.result(timeout=timeout)
