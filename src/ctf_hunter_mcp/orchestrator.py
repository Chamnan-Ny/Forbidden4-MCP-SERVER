"""Autonomous solving engine and background run manager."""

from __future__ import annotations

import asyncio
import logging
import threading
import time
import traceback
from typing import Any

from .attack_tree import branch_evidence_terms, parallel_branch_techniques
from .classifier import classify
from .config import Settings
from .db import Database, utc_now
from .flags import scan_text
from .investigation import InvestigationEngine
from .knowledge import record_outcome, seed_techniques, sync_challenge
from .learning import learn_from_solve
from .models import SolveBudget, TechniqueResult
from .planner import build_plan, dedup_key, evidence_summary, strategy
from .playbooks import (
    PlaybookStore,
    challenge_conditions_hash,
    redact_flags,
)
from .techniques import REGISTRY, Technique
from .techniques.base import TechniqueContext
from .verification import submit_ctfd, verify
from .writeup import write_report

LOG = logging.getLogger(__name__)

INITIAL_PARALLEL = {"triage.files", "scan.raw", "scan.strings"}


def initial_parallel_limit(
    max_parallel: int, max_techniques: int, completed: int
) -> int:
    """How many phase-1 techniques may be launched.

    Phase 1 must respect both the parallel cap and the remaining technique
    budget. A stop request or an exhausted deadline is handled by the caller,
    which empties the candidate list entirely.
    """
    remaining = max(0, int(max_techniques) - int(completed))
    return min(max(1, min(int(max_parallel), 3)), remaining)


def default_budget(settings: Settings, overrides: dict | None = None) -> SolveBudget:
    values = {
        "max_techniques": settings.max_techniques,
        "time_budget_seconds": settings.time_budget_seconds,
        "max_parallel": settings.max_parallel,
        "max_external_calls": settings.max_external_calls,
        "allow_network": settings.allow_network,
        "allow_execution": settings.enable_execution,
        "stop_on_strong_candidate": True,
    }
    values.update({key: value for key, value in (overrides or {}).items() if value is not None})
    return SolveBudget(**values)


class SolveEngine:
    def __init__(self, settings: Settings, db: Database) -> None:
        self.settings = settings
        self.db = db
        self.playbooks = PlaybookStore(settings)
        self.investigation = InvestigationEngine(settings, db)

    def classify(self, challenge: dict, attachments: list[dict]) -> dict:
        existing = self.db.latest_classification(challenge["id"])
        if existing:
            return existing
        result = classify(
            description=challenge.get("description", ""),
            hints=[],
            attachments=attachments,
            requested=challenge.get("category", "auto"),
        )
        hints = []
        try:
            import json

            hints = json.loads(challenge.get("hints_json") or "[]")
            result = classify(
                description=challenge.get("description", ""),
                hints=hints,
                attachments=attachments,
                requested=challenge.get("category", "auto"),
            )
        except Exception:
            pass
        self.db.save_classification(challenge["id"], result)
        return result

    def _knowledge_hints(
        self,
        challenge: dict,
        query: str,
        *,
        category: str = "",
        limit: int = 3,
    ) -> list[dict[str, Any]]:
        """Look up techniques related to a new finding or technique result."""
        category = category or challenge.get("category", "")
        if category == "auto":
            category = ""
        try:
            docs = PlaybookStore(self.settings).search(
                f"{challenge.get('name', '')} {query}"[:2000],
                category=category,
                limit=max(1, min(int(limit), 5)),
            )
        except Exception as exc:  # noqa: BLE001 - retrieval must not stop a solve
            LOG.warning("live finding knowledge lookup failed: %s", exc)
            return []
        return [
            {
                "doc_id": doc["doc_id"],
                "title": doc["title"],
                "category": doc["category"],
                "kind": doc["kind"],
                "source": doc["source"],
                "body": redact_flags(doc.get("body", "")[:1200]),
            }
            for doc in docs
        ]

    def _context(
        self,
        challenge: dict,
        attachments: list[dict],
        classification: dict,
        run_id: str,
        budget: SolveBudget,
        derived: list[str] | None = None,
    ) -> TechniqueContext:
        return TechniqueContext(
            settings=self.settings,
            db=self.db,
            challenge=challenge,
            attachments=attachments,
            classification=classification,
            run_id=run_id,
            budget=budget.model_dump(),
            derived_files=derived or [],
        )

    async def _execute_technique(
        self,
        technique: Technique,
        context: TechniqueContext,
        step_id: int,
    ) -> TechniqueResult:
        started = time.monotonic()
        context.deadline = started + max(1, int(self.settings.technique_timeout_seconds))
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(technique.runner, context),
                timeout=self.settings.technique_timeout_seconds,
            )
            # Seal before publishing the result: a technique that spawned its
            # own thread must not write into the run afterwards.
            context.close()
            if not isinstance(result, TechniqueResult):
                result = TechniqueResult(
                    technique_id=technique.id,
                    status="failed",
                    error="technique returned an invalid result",
                )
        except asyncio.TimeoutError:
            # Cancelling ``to_thread`` does not stop the worker thread. Sealing
            # turns any late add_candidate/add_finding/save_artifact into an
            # explicit TechniqueClosed error instead of a silent late write.
            context.close()
            result = TechniqueResult(
                technique_id=technique.id,
                status="timeout",
                error=f"technique exceeded {self.settings.technique_timeout_seconds}s",
            )
        except Exception:
            context.close()
            result = TechniqueResult(
                technique_id=technique.id,
                status="failed",
                error=traceback.format_exc()[-4000:],
            )
        result.duration_ms = int((time.monotonic() - started) * 1000)

        # Techniques normally persist their own results, but external/derived
        # candidates must be persisted centrally too.
        for item in result.candidates:
            value = item.get("value") if isinstance(item, dict) else str(item)
            if value:
                self.db.add_candidate(
                    context.challenge["id"],
                    value=value,
                    source=str(item.get("source", technique.id)) if isinstance(item, dict) else technique.id,
                    method=str(item.get("method", technique.id)) if isinstance(item, dict) else technique.id,
                    confidence=float(item.get("confidence", 0.5)) if isinstance(item, dict) else 0.5,
                    evidence=[item] if isinstance(item, dict) else [],
                    run_id=context.run_id,
                )
        for finding in result.findings:
            if isinstance(finding, dict) and finding.get("value"):
                self.db.add_finding(
                    context.challenge["id"],
                    kind=str(finding.get("kind", "finding")),
                    value=str(finding["value"]),
                    source=str(finding.get("source", technique.id)),
                    confidence=float(finding.get("confidence", 0.5)),
                    metadata=finding.get("metadata") if isinstance(finding.get("metadata"), dict) else None,
                    run_id=context.run_id,
                )
        for clue in result.clues:
            if isinstance(clue, dict) and clue.get("value"):
                self.db.add_finding(
                    context.challenge["id"],
                    kind=f"clue:{clue.get('kind', 'misc')}",
                    value=str(clue["value"]),
                    source=str(clue.get("source", technique.id)),
                    confidence=0.4,
                    run_id=context.run_id,
                )
        status = result.status
        summary = result.summary or (result.error[:500] if result.error else "")
        self.db.finish_step(
            step_id,
            status=status,
            result=result.model_dump(),
            summary=summary,
            error=result.error,
            duration_ms=result.duration_ms,
        )
        record_outcome(
            self.db,
            technique_id=technique.id,
            category=(technique.categories or ["misc"])[0],
            success=bool(result.candidates),
            summary=summary,
            challenge_id=context.challenge["id"],
        )
        try:
            self.playbooks.record_attempt(
                challenge_id=context.challenge["id"],
                run_id=context.run_id,
                technique_id=technique.id,
                category=str(
                    (context.classification or {}).get("primary")
                    or (technique.categories or ["misc"])[0]
                ),
                subcategory=technique.id,
                status=result.status,
                success=bool(
                    result.status in {"ok", "success"}
                    and (result.candidates or result.findings or result.clues)
                ),
                duration_ms=result.duration_ms,
                tools=[technique.external_tool] if technique.external_tool else [],
                evidence=summary,
            )
        except Exception:
            LOG.exception("Could not record technique attempt feedback")
        return result

    def _checkpoint(self, challenge_id: str, run_id: str, **payload: Any) -> None:
        """Persist a lightweight investigation checkpoint; never fail the run."""
        try:
            self.db.add_investigation_event(
                challenge_id,
                kind="checkpoint",
                summary=(
                    f"Run checkpoint: completed={payload.get('completed', 0)}/"
                    f"{payload.get('total', 0)}"
                ),
                payload={"run_id": run_id, **payload},
                run_id=run_id,
            )
        except Exception:  # noqa: BLE001 - checkpoints are best-effort
            LOG.debug("checkpoint write failed", exc_info=True)

    def _evidence_terms(self, challenge_id: str, *, limit: int = 24) -> list[str]:
        """Collect non-flag evidence terms for evidence-driven skill activation."""
        terms: list[str] = []
        for finding in self.db.list_findings(challenge_id, limit=100):
            kind = str(finding.get("kind") or "").lower()
            value = str(finding.get("value") or "").strip()
            if not value or any(token in kind for token in ("flag", "candidate", "decoy")):
                continue
            terms.append(f"{kind} {value[:220]}")
            if len(terms) >= limit:
                break
        try:
            for hypothesis in self.db.list_hypotheses(challenge_id, limit=8):
                title = str(hypothesis.get("title") or "").strip()
                if title:
                    terms.append(f"hypothesis {title[:220]}")
        except Exception:  # noqa: BLE001
            pass
        try:
            for item in self.db.list_stage_state(challenge_id, limit=20):
                if str(item.get("status") or "") == "refuted":
                    continue
                kind = str(item.get("kind") or "")
                key = str(item.get("key") or "")
                value = str(item.get("value") or "").strip()
                stage = str(item.get("stage") or "")
                status = str(item.get("status") or "")
                proof = str(item.get("proof") or "")
                parts = ["stage_state", kind, key]
                if stage:
                    parts.append(f"stage={stage}")
                if status:
                    parts.append(status)
                if value and kind not in {"credential", "key", "token", "cookie"}:
                    parts.append(value[:160])
                if proof:
                    parts.append(proof[:160])
                terms.append(" ".join(part for part in parts if part)[:400])
                if len(terms) >= limit:
                    break
        except Exception:  # noqa: BLE001
            pass
        return terms[:limit]

    async def run(
        self,
        run_id: str,
        challenge_id: str,
        budget: SolveBudget,
        *,
        resume: bool = False,
        adaptive_waves: int | None = None,
    ) -> dict:
        challenge = self.db.get_challenge(challenge_id)
        if not challenge:
            raise RuntimeError(f"challenge not found: {challenge_id}")
        attachments = self.db.list_attachments(challenge_id)
        classification = self.classify(challenge, attachments)
        waves_limit = max(
            0, min(5, int(self.settings.adaptive_waves if adaptive_waves is None else adaptive_waves))
        )
        initial_plan_budget = budget
        if waves_limit and budget.max_techniques >= 4:
            reserve = min(
                budget.max_techniques - 1,
                waves_limit * max(2, budget.max_techniques // 10),
            )
            initial_plan_budget = budget.model_copy(
                update={"max_techniques": max(1, budget.max_techniques - reserve)}
            )
        plan = build_plan(
            self.settings, self.db, challenge=challenge, attachments=attachments,
            classification=classification, budget=initial_plan_budget,
        )
        investigation_bootstrap: dict[str, Any] = {}
        if getattr(self.settings, "investigation_enabled", True):
            try:
                investigation_bootstrap = self.investigation.bootstrap(
                    challenge, scan=True, run_id=run_id
                )
            except Exception:  # noqa: BLE001 - investigation must not block solving
                LOG.exception("investigation bootstrap failed")
        self._checkpoint(
            challenge_id, run_id, phase="start", total=len(plan), completed=0,
            resume=bool(resume), planned=[item.id for item in plan[:20]],
        )
        conditions_hash = challenge_conditions_hash(challenge, attachments)
        try:
            dead_end_decisions = self.playbooks.resolve_dead_ends(
                challenge_id,
                [(technique.id, technique.title) for technique in plan],
                conditions_hash=conditions_hash,
                description=str(challenge.get("description") or ""),
                resume=bool(self.settings.resume_failed_techniques),
            )
        except Exception as exc:  # noqa: BLE001 - execution must continue
            LOG.warning("dead-end resolution failed: %s", exc)
            dead_end_decisions = {
                technique.id: {
                    "action": "none",
                    "reason": f"dead-end lookup failed: {exc}",
                }
                for technique in plan
            }
        started = time.monotonic()
        progress: dict[str, Any] = {
            "total": len(plan),
            "completed": 0,
            "current": "",
            "planned": [item.id for item in plan],
            "external_handoffs": [],
            "derived_files": [],
            "knowledge_hints": [],
            "stop_reason": "",
            "classification": classification,
            "resume": bool(resume),
            "investigation_bootstrap": {
                key: investigation_bootstrap.get(key)
                for key in (
                    "artifact_count", "scanned_count", "artifact_coverage",
                    "extracted", "scanned", "hypotheses_seeded",
                )
                if key in investigation_bootstrap
            } if investigation_bootstrap else {},
            "dead_end_conditions_hash": conditions_hash,
            "dead_end_decisions": [
                {"technique_id": technique_id, **decision}
                for technique_id, decision in dead_end_decisions.items()
            ],
            "dead_end_skips": [],
            "dead_end_retries": [
                technique_id
                for technique_id, decision in dead_end_decisions.items()
                if decision.get("action") == "retry"
            ],
            "adaptive_waves": [],
            "adaptive_waves_limit": waves_limit,
            "strategy": strategy(
                self.settings, self.db, challenge=challenge, attachments=attachments,
                classification=classification, budget=budget,
            ),
        }
        self.db.update_run(run_id, progress=progress)
        derived: list[str] = []
        candidates_found: list[dict] = []
        seen_candidates: set[str] = set()
        verified: dict | None = None
        stop_reason = ""
        completed = 0
        attempted: set[str] = set()

        def should_stop() -> str:
            if self.db.stop_requested(run_id):
                return "stop_requested"
            if time.monotonic() - started >= budget.time_budget_seconds:
                return "time_budget_exhausted"
            if completed >= budget.max_techniques:
                return "technique_budget_exhausted"
            return ""

        def skip_dead_end(
            technique: Technique, decision: dict[str, Any]
        ) -> None:
            key = dedup_key(technique, challenge, attachments)
            step_id = self.db.add_step(
                run_id,
                challenge_id,
                technique.id,
                title=technique.title,
                priority=technique.priority,
                dedup_key=key,
            )
            reason = str(decision.get("reason") or "Recorded dead end.")
            self.db.finish_step(
                step_id,
                status="skipped",
                result={"dead_end": decision},
                summary=reason[:1000],
            )
            attempted.add(technique.id)
            progress["dead_end_skips"].append(
                {
                    "technique_id": technique.id,
                    "title": technique.title,
                    "reason": reason,
                    "failure_id": str(decision.get("failure_id") or ""),
                    "evidence": str(decision.get("evidence") or ""),
                }
            )

        def merge_result(technique: Technique, result: TechniqueResult) -> None:
            nonlocal completed
            nonlocal candidates_found, verified, stop_reason
            attempted.add(technique.id)
            completed += 1
            try:
                self.investigation.note_technique_result(
                    challenge["id"], technique.id, result, run_id=run_id,
                    category=classification.get("primary", ""),
                )
            except Exception:  # noqa: BLE001 - hypothesis bookkeeping is best-effort
                LOG.debug("hypothesis update failed", exc_info=True)
            for path in result.derived_files:
                if path not in derived:
                    derived.append(path)
            if result.derived_files:
                try:
                    self.investigation.register_derived_files(
                        challenge, result.derived_files, run_id=run_id
                    )
                except Exception:  # noqa: BLE001
                    LOG.debug("derived artifact registration failed", exc_info=True)
            if result.external_handoff:
                progress["external_handoffs"].append({
                    "technique": technique.id,
                    **result.external_handoff,
                })
            # New findings/clues should immediately retrieve relevant technique
            # material from knowledge/. Flag values are deliberately excluded.
            query_parts = [technique.title, result.summary or ""]
            for finding in result.findings[:5]:
                if not isinstance(finding, dict):
                    continue
                kind = str(finding.get("kind", "")).lower()
                if any(token in kind for token in ("flag", "candidate")):
                    continue
                query_parts.extend([kind, str(finding.get("value", ""))[:300]])
            for clue in result.clues[:5]:
                if not isinstance(clue, dict):
                    continue
                query_parts.extend(
                    [str(clue.get("kind", "clue")), str(clue.get("value", ""))[:300]]
                )
            if any(part.strip() for part in query_parts):
                hints = self._knowledge_hints(
                    challenge,
                    " ".join(query_parts),
                    category=classification.get("primary", ""),
                    limit=3,
                )
                known = {item["doc_id"] for item in progress.get("knowledge_hints", [])}
                for hint in hints:
                    if hint["doc_id"] in known:
                        continue
                    if len(progress["knowledge_hints"]) >= 12:
                        break
                    progress["knowledge_hints"].append(hint)
                    known.add(hint["doc_id"])
            if result.candidates:
                ranked_result_candidates = sorted(
                    result.candidates,
                    key=lambda item: float(item.get("confidence", 0) or 0)
                    if isinstance(item, dict) and isinstance(item.get("confidence", 0), (int, float))
                    else 0.5,
                    reverse=True,
                )
                for item in ranked_result_candidates:
                    value = item.get("value") if isinstance(item, dict) else str(item)
                    if not value or value in seen_candidates:
                        continue
                    seen_candidates.add(value)
                    source = str(item.get("source", technique.id)) if isinstance(item, dict) else technique.id
                    method = str(item.get("method", technique.id)) if isinstance(item, dict) else technique.id
                    result_verification = verify(
                        self.db, self.settings, challenge, value,
                        source=source, method=method,
                    )
                    review = result_verification.get("independent_review") or {}
                    model_review = result_verification.get("model_review") or {}
                    model_disagrees = bool(
                        model_review.get("enabled")
                        and model_review.get("configured")
                        and model_review.get("ok")
                        and model_review.get("agrees") is False
                    )
                    if review or (
                        model_review.get("enabled") and model_review.get("configured")
                    ):
                        progress.setdefault("verification_reviews", []).append({
                            "candidate": value[:120],
                            "verdict": review.get("verdict", ""),
                            "requires_followup": bool(review.get("requires_followup")),
                            "checks": review.get("checks", {}),
                            "model_review": {
                                "enabled": bool(model_review.get("enabled")),
                                "configured": bool(model_review.get("configured")),
                                "ok": bool(model_review.get("ok")),
                                "agrees": model_review.get("agrees"),
                                "verdict": model_review.get("verdict", ""),
                                "profile": model_review.get("profile", ""),
                                "reason": str(model_review.get("reason") or "")[:300],
                                "error": str(model_review.get("error") or "")[:200],
                            },
                        })
                        if review.get("requires_followup") or model_disagrees:
                            try:
                                self.db.add_investigation_event(
                                    challenge["id"],
                                    kind=(
                                        "verification_model_disagreement"
                                        if model_disagrees
                                        else "verification_review_followup"
                                    ),
                                    summary=(
                                        "Model reviewer disagreed; continuing experiments: "
                                        f"{value[:80]}"
                                        if model_disagrees
                                        else f"Independent review requests corroboration "
                                        f"({review.get('verdict')}): {value[:80]}"
                                    ),
                                    payload={
                                        "candidate": value[:200],
                                        "verdict": review.get("verdict", ""),
                                        "checks": review.get("checks", {}),
                                        "model_review": model_review,
                                    },
                                    run_id=run_id,
                                )
                            except Exception:  # noqa: BLE001
                                LOG.debug("verification review event failed", exc_info=True)
                    item_record = {**item, "verification": result_verification}
                    if result_verification["status"] != "rejected":
                        candidates_found.append(item_record)
                    if result_verification["status"] == "verified":
                        verified = result_verification
                        stop_reason = "verified_flag"
                        try:
                            self.investigation.note_verification(
                                challenge["id"], value, "verified", run_id=run_id
                            )
                        except Exception:  # noqa: BLE001
                            LOG.debug("verification hypothesis note failed", exc_info=True)
                        return
                    if (
                        result_verification["status"] == "strong_candidate"
                        and budget.stop_on_strong_candidate
                        and not model_disagrees
                    ):
                        # Attempt an official check only when explicitly configured.
                        if (
                            self.settings.ctfd_auto_submit
                            and self.settings.ctfd_url
                            and self.settings.ctfd_token
                            and challenge.get("platform_id")
                        ):
                            submission = submit_ctfd(
                                self.settings, challenge["platform_id"], value
                            )
                            official = verify(
                                self.db, self.settings, challenge, value,
                                source=source, method=method,
                                platform="ctfd",
                                platform_status=submission.get("platform_status", ""),
                            )
                            candidates_found.append({**item, "verification": official})
                            if official["status"] == "verified":
                                verified = official
                                stop_reason = "verified_flag"
                                try:
                                    self.investigation.note_verification(
                                        challenge["id"], value, "verified", run_id=run_id
                                    )
                                except Exception:  # noqa: BLE001
                                    LOG.debug("verification hypothesis note failed", exc_info=True)
                                return
                            if official["status"] == "rejected":
                                continue
                        try:
                            self.investigation.note_verification(
                                challenge["id"], value, "strong_candidate", run_id=run_id
                            )
                        except Exception:  # noqa: BLE001
                            LOG.debug("strong candidate hypothesis note failed", exc_info=True)
                        stop_reason = "strong_candidate"
                        return

        def take_existing_strong_candidate() -> bool:
            """Promote evidence-backed candidates already in the DB (e.g. from
            investigation bootstrap artifact scans) without waiting for a
            technique result to duplicate the same value."""
            nonlocal candidates_found, verified, stop_reason
            try:
                candidates = self.db.list_candidates(challenge["id"])
            except Exception:  # noqa: BLE001
                return False
            for candidate in candidates:
                status = str(candidate.get("status") or "")
                value = str(candidate.get("value") or "")
                if status not in {"strong_candidate", "verified"} or not value:
                    continue
                if value in seen_candidates:
                    continue
                seen_candidates.add(value)
                verification = {
                    "candidate": value,
                    "status": status,
                    "confidence": float(candidate.get("confidence") or 0.8),
                    "source": str(candidate.get("source") or "existing"),
                    "method": str(candidate.get("method") or ""),
                    "reason": (
                        "Existing evidence-backed candidate from investigation "
                        "artifact scanning."
                    ),
                }
                candidates_found.append({
                    "value": value,
                    "source": verification["source"],
                    "method": verification["method"],
                    "confidence": verification["confidence"],
                    "verification": verification,
                })
                if status == "verified":
                    verified = verification
                    stop_reason = "verified_flag"
                    return True
                if budget.stop_on_strong_candidate:
                    stop_reason = "strong_candidate"
                    return True
            return False

        # Phase 1: independent recon scans in parallel. A strongly matching
        # skill (artifact + trigger) joins this phase so it is not stuck behind
        # generic scanners that may already have found a weaker candidate.
        #
        # Admission is checked before dispatch: a stop request, an exhausted
        # time budget, or a zero technique budget must not launch workers.
        stop_reason = stop_reason or should_stop()
        parallel_limit = initial_parallel_limit(
            budget.max_parallel, budget.max_techniques, completed
        )
        initial = [
            item for item in plan
            if (
                item.id in INITIAL_PARALLEL
                or (item.id.startswith("skill.") and item.priority >= 95)
            )
            and item.id not in attempted
        ][: max(0, parallel_limit)]
        if stop_reason:
            initial = []
        if initial:
            semaphore = asyncio.Semaphore(max(1, budget.max_parallel))
            step_ids: dict[str, int] = {}
            contexts: dict[str, TechniqueContext] = {}
            for technique in initial:
                decision = dead_end_decisions.get(technique.id)
                if decision and decision.get("action") == "skip":
                    skip_dead_end(technique, decision)
                    continue
                key = dedup_key(technique, challenge, attachments)
                if resume and self.db.has_succeeded_dedup(challenge["id"], key):
                    step_id = self.db.add_step(
                        run_id, challenge["id"], technique.id, title=technique.title,
                        priority=technique.priority, dedup_key=key,
                    )
                    self.db.finish_step(
                        step_id, status="skipped", result={"resume": True},
                        summary="Previously completed successfully on identical evidence; skipped on resume.",
                    )
                    attempted.add(technique.id)
                    continue
                if not self.settings.resume_failed_techniques and self.db.has_failed_dedup(challenge["id"], key):
                    step_id = self.db.add_step(
                        run_id, challenge["id"], technique.id, title=technique.title,
                        priority=technique.priority, dedup_key=key,
                    )
                    self.db.finish_step(step_id, status="skipped", result={},
                                        summary="Previously failed on identical evidence; skipped.")
                    attempted.add(technique.id)
                    continue
                step_id = self.db.add_step(
                    run_id, challenge["id"], technique.id, title=technique.title,
                    priority=technique.priority, dedup_key=key,
                )
                step_ids[technique.id] = step_id
                contexts[technique.id] = self._context(
                    challenge, attachments, classification, run_id, budget, derived
                )
                progress["current"] = technique.id
            async def guarded(technique: Technique) -> tuple[Technique, TechniqueResult]:
                async with semaphore:
                    return technique, await self._execute_technique(
                        technique, contexts[technique.id], step_ids[technique.id]
                    )
            results = await asyncio.gather(*(guarded(item) for item in initial if item.id in step_ids))
            for technique, result in results:
                merge_result(technique, result)
            progress["completed"] = completed
            progress["current"] = ""
            progress["derived_files"] = derived
            self.db.update_run(run_id, progress=progress)
            self._checkpoint(
                challenge["id"], run_id, phase="initial_parallel",
                total=len(plan), completed=completed, stop_reason=stop_reason,
            )
        if not stop_reason and not verified:
            take_existing_strong_candidate()

        async def run_sequential(items: list[Technique], phase_name: str) -> None:
            nonlocal completed, stop_reason
            for technique in items:
                reason = should_stop()
                if reason or stop_reason:
                    stop_reason = stop_reason or reason
                    return
                decision = dead_end_decisions.get(technique.id)
                if decision and decision.get("action") == "skip":
                    skip_dead_end(technique, decision)
                    continue
                key = dedup_key(technique, challenge, attachments)
                if resume and self.db.has_succeeded_dedup(challenge["id"], key):
                    step_id = self.db.add_step(
                        run_id, challenge["id"], technique.id, title=technique.title,
                        priority=technique.priority, dedup_key=key,
                    )
                    self.db.finish_step(
                        step_id, status="skipped", result={"resume": True},
                        summary="Previously completed successfully on identical evidence; skipped on resume.",
                    )
                    continue
                if not self.settings.resume_failed_techniques and self.db.has_failed_dedup(challenge["id"], key):
                    step_id = self.db.add_step(
                        run_id, challenge["id"], technique.id, title=technique.title,
                        priority=technique.priority, dedup_key=key,
                    )
                    self.db.finish_step(step_id, status="skipped", result={},
                                        summary="Previously failed on identical evidence; skipped.")
                    continue
                step_id = self.db.add_step(
                    run_id, challenge["id"], technique.id, title=technique.title,
                    priority=technique.priority, dedup_key=key,
                )
                progress["current"] = technique.id
                self.db.update_run(run_id, progress=progress)
                context = self._context(challenge, attachments, classification, run_id, budget, derived)
                result = await self._execute_technique(technique, context, step_id)
                if result.status == "failed" and "not installed" not in result.error.lower():
                    retry_step = self.db.add_step(
                        run_id, challenge["id"], technique.id, title=technique.title,
                        priority=technique.priority, attempt=2, dedup_key=key,
                    )
                    retry_context = self._context(challenge, attachments, classification, run_id, budget, derived)
                    result = await self._execute_technique(technique, retry_context, retry_step)
                merge_result(technique, result)
                progress["completed"] = completed
                progress["current"] = ""
                progress["derived_files"] = derived[:200]
                self.db.update_run(run_id, progress=progress)
                self._checkpoint(
                    challenge["id"], run_id, phase=phase_name,
                    total=len(plan), completed=completed, current=technique.id,
                    status=result.status, stop_reason=stop_reason,
                )

        async def run_branch_parallel(
            items: list[Technique], phase_name: str
        ) -> list[dict[str, Any]]:
            """Run independent attack-tree branch techniques concurrently (bounded)."""
            if not items:
                return []
            semaphore = asyncio.Semaphore(max(1, int(budget.max_parallel)))
            outcomes: list[tuple[Technique, TechniqueResult | None]] = []

            async def run_one(technique: Technique) -> tuple[Technique, TechniqueResult | None]:
                if stop_reason or should_stop():
                    return technique, None
                decision = dead_end_decisions.get(technique.id)
                if decision and decision.get("action") == "skip":
                    skip_dead_end(technique, decision)
                    return technique, None
                key = dedup_key(technique, challenge, attachments)
                if resume and self.db.has_succeeded_dedup(challenge["id"], key):
                    step_id = self.db.add_step(
                        run_id, challenge["id"], technique.id, title=technique.title,
                        priority=technique.priority, dedup_key=key,
                    )
                    self.db.finish_step(
                        step_id, status="skipped", result={"resume": True},
                        summary="Previously completed successfully on identical evidence; skipped on resume.",
                    )
                    attempted.add(technique.id)
                    return technique, None
                if (
                    not self.settings.resume_failed_techniques
                    and self.db.has_failed_dedup(challenge["id"], key)
                ):
                    step_id = self.db.add_step(
                        run_id, challenge["id"], technique.id, title=technique.title,
                        priority=technique.priority, dedup_key=key,
                    )
                    self.db.finish_step(
                        step_id, status="skipped", result={},
                        summary="Previously failed on identical evidence; skipped.",
                    )
                    attempted.add(technique.id)
                    return technique, None
                step_id = self.db.add_step(
                    run_id, challenge["id"], technique.id, title=technique.title,
                    priority=technique.priority, dedup_key=key,
                )
                progress["current"] = technique.id
                self.db.update_run(run_id, progress=progress)
                context = self._context(
                    challenge, attachments, classification, run_id, budget, derived
                )
                async with semaphore:
                    result = await self._execute_technique(technique, context, step_id)
                return technique, result

            # Launch all bounded branch techniques concurrently.
            outcomes = await asyncio.gather(
                *(run_one(item) for item in items[: max(1, int(budget.max_parallel))])
            )
            summaries: list[dict[str, Any]] = []
            for technique, result in outcomes:
                if result is None:
                    continue
                merge_result(technique, result)
                progress["completed"] = completed
                progress["current"] = ""
                progress["derived_files"] = derived[:200]
                self.db.update_run(run_id, progress=progress)
                self._checkpoint(
                    challenge["id"], run_id, phase=phase_name,
                    total=len(plan), completed=completed, current=technique.id,
                    status=result.status, stop_reason=stop_reason,
                )
                summaries.append({
                    "technique_id": technique.id,
                    "status": result.status,
                    "summary": (result.summary or "")[:300],
                })
            return summaries

        # Phase 2: adaptive sequential execution.
        remaining = [item for item in plan if item.id not in attempted]
        await run_sequential(remaining, "adaptive")

        # Adaptive multi-stage waves: rescan derived artifacts/fragments,
        # harvest intermediate secrets/correlations, activate additional
        # evidence-driven skills, and continue while budget remains.
        wave = 0
        while (
            not verified
            and not stop_reason
            and wave < waves_limit
            and not should_stop()
        ):
            wave += 1
            wave_started = time.monotonic()
            wave_record: dict[str, Any] = {
                "wave": wave,
                "started_at": utc_now(),
                "new_techniques": [],
            }
            try:
                if derived:
                    wave_record["derived_registration"] = self.investigation.register_derived_files(
                        challenge, derived, run_id=run_id
                    )
                wave_record["investigation_refresh"] = self.investigation.bootstrap(
                    challenge, scan=True, extract=True, run_id=run_id
                )
                self.investigation.harvest_clue_secrets(challenge, run_id=run_id)
                self.investigation.correlate(challenge, run_id=run_id)
            except Exception as exc:  # noqa: BLE001 - a wave failure must not stop the solve
                LOG.exception("adaptive wave investigation refresh failed")
                wave_record["refresh_error"] = f"{type(exc).__name__}: {exc}"[:500]
            if take_existing_strong_candidate():
                wave_record["stop"] = stop_reason
                progress.setdefault("adaptive_waves", []).append(wave_record)
                break
            evidence_terms = self._evidence_terms(challenge_id)
            try:
                tree = self.investigation.attack_tree(challenge_id)
                branch = tree.get("next_branch") or {}
                wave_record["attack_tree"] = {
                    "summary": tree.get("summary") or {},
                    "branch": {
                        key: branch.get(key)
                        for key in (
                            "id", "title", "status", "score", "source",
                            "evidence_count", "proof_gate", "next_action",
                        )
                        if key in branch
                    },
                }
                # Evidence-backed branches steer replanning; synthetic/seed
                # branches stay advisory until they acquire evidence.
                if branch.get("source") == "hypothesis" and int(branch.get("evidence_count") or 0) > 0:
                    branch_terms = branch_evidence_terms(branch, limit=6)
                    evidence_terms = list(dict.fromkeys([*branch_terms, *evidence_terms]))[:24]
                    wave_record["attack_tree_terms"] = branch_terms
                remaining_budget = max(1, int(budget.max_techniques) - int(completed))
                branch_entries = parallel_branch_techniques(
                    tree,
                    set(REGISTRY),
                    attempted=attempted,
                    limit=min(max(1, int(budget.max_parallel)), remaining_budget),
                )
                entry_by_technique = {
                    str(entry["technique_id"]): entry for entry in branch_entries
                }
                branch_techniques: list[Technique] = []
                for entry in branch_entries:
                    technique = REGISTRY.get(str(entry.get("technique_id") or ""))
                    if technique is None or technique.id in attempted:
                        continue
                    if technique.requires_network and not budget.allow_network:
                        continue
                    if technique.requires_execution and not budget.allow_execution:
                        continue
                    branch_techniques.append(technique)
                if len(branch_techniques) >= 2 and not stop_reason:
                    wave_record["attack_tree_parallel"] = [
                        {
                            "technique_id": technique.id,
                            **entry_by_technique.get(technique.id, {}),
                        }
                        for technique in branch_techniques
                    ]
                    self.db.add_investigation_event(
                        challenge_id,
                        kind="parallel_attack_tree",
                        summary=(
                            f"Wave {wave}: running {len(branch_techniques)} independent "
                            "attack-tree branch techniques in parallel."
                        ),
                        payload={
                            "wave": wave,
                            "techniques": [item.id for item in branch_techniques],
                            "branches": wave_record["attack_tree_parallel"],
                        },
                        run_id=run_id,
                    )
                    parallel_results = await run_branch_parallel(
                        branch_techniques, f"wave_{wave}_branches"
                    )
                    wave_record["attack_tree_parallel_results"] = parallel_results
                    if not stop_reason and not verified:
                        take_existing_strong_candidate()
                    if stop_reason or verified:
                        wave_record["stop"] = stop_reason
                        progress.setdefault("adaptive_waves", []).append(wave_record)
                        self.db.update_run(run_id, progress=progress)
                        break
            except Exception as exc:  # noqa: BLE001 - attack-tree planning is best-effort
                LOG.exception("attack tree planning failed")
                wave_record["attack_tree_error"] = f"{type(exc).__name__}: {exc}"[:300]
            wave_record["evidence_terms"] = len(evidence_terms)
            remaining_budget = max(1, int(budget.max_techniques) - int(completed))
            try:
                wave_plan = build_plan(
                    self.settings,
                    self.db,
                    challenge=challenge,
                    attachments=attachments,
                    classification=classification,
                    budget=budget.model_copy(update={"max_techniques": remaining_budget}),
                    evidence_terms=evidence_terms,
                    exclude_ids=attempted,
                )
            except Exception:  # noqa: BLE001
                LOG.exception("adaptive wave planning failed")
                wave_plan = []
            wave_remaining = [item for item in wave_plan if item.id not in attempted]
            wave_record["new_techniques"] = [item.id for item in wave_remaining[:30]]
            if not wave_remaining:
                wave_record["note"] = "no new evidence-driven techniques"
                wave_record["duration_ms"] = int((time.monotonic() - wave_started) * 1000)
                progress.setdefault("adaptive_waves", []).append(wave_record)
                break
            self.db.add_investigation_event(
                challenge_id,
                kind="adaptive_wave",
                summary=(
                    f"Adaptive wave {wave}: {len(wave_remaining)} new technique(s) "
                    f"from {len(evidence_terms)} evidence term(s)."
                ),
                payload={
                    "wave": wave,
                    "techniques": wave_record["new_techniques"],
                    "evidence_terms": len(evidence_terms),
                },
                run_id=run_id,
            )
            await run_sequential(wave_remaining, f"wave_{wave}")
            wave_record["completed"] = completed
            wave_record["duration_ms"] = int((time.monotonic() - wave_started) * 1000)
            progress.setdefault("adaptive_waves", []).append(wave_record)
            self.db.update_run(run_id, progress=progress)
            self._checkpoint(
                challenge["id"], run_id, phase=f"wave_{wave}",
                total=len(wave_plan), completed=completed,
                stop_reason=stop_reason, wave_techniques=wave_record["new_techniques"][:20],
            )

        if not stop_reason:
            stop_reason = "techniques_exhausted"
        if verified:
            status = "solved"
            summary = f"Verified flag: {verified['candidate']}"
        elif any(item.get("verification", {}).get("status") == "strong_candidate" for item in candidates_found):
            status = "candidate_found"
            summary = "Strong candidate recovered; not platform-verified."
        elif candidates_found:
            status = "exhausted"
            summary = "Only weak candidates found; solve techniques exhausted."
        else:
            status = "exhausted"
            summary = "No flag candidate found within the current technique budget."

        progress["stop_reason"] = stop_reason
        progress["completed"] = completed
        progress["summary"] = summary
        progress["candidate_count"] = len(candidates_found)
        try:
            progress["investigation"] = self.investigation.summary(challenge["id"])
        except Exception:  # noqa: BLE001 - summary must not stop finalization
            LOG.debug("investigation summary failed", exc_info=True)
        self.db.update_run(run_id, status=status, progress=progress)
        self._checkpoint(
            challenge["id"], run_id, phase="finished", total=len(plan),
            completed=completed, status=status, stop_reason=stop_reason,
            candidate_count=len(candidates_found),
        )

        try:
            report = write_report(self.db, self.settings, challenge)
            progress["writeup_path"] = report["path"]
        except Exception:
            LOG.exception("Write-up generation failed")
            report = {}
        try:
            sync = sync_challenge(self.settings, self.db, challenge, self.db.get_run(run_id))
            progress["neo4j"] = sync
        except Exception:
            LOG.exception("Neo4j sync failed")
        knowledge_update: dict[str, Any] = {}
        if verified:
            try:
                self.playbooks.mark_attempts_verified(challenge_id, run_id=run_id)
            except Exception:
                LOG.exception("Could not mark attempt feedback as verified")
            try:
                knowledge_update = learn_from_solve(
                    PlaybookStore(self.settings),
                    self.db,
                    challenge_id,
                    run_id=run_id,
                    evidence=str(verified.get("reason") or "Platform-verified solve."),
                )
            except Exception:
                LOG.exception("Automatic knowledge capture failed")
                knowledge_update = {"ok": False, "error": "learning_failed"}
        progress["knowledge_update"] = knowledge_update
        self.db.update_run(run_id, progress=progress, result={
            "status": status,
            "summary": summary,
            "flag": verified["candidate"] if verified else (
                next((item.get("verification", {}).get("candidate") or item.get("value", "")
                      for item in candidates_found
                      if item.get("verification", {}).get("status") == "strong_candidate"), "")
            ),
            "verified": bool(verified),
            "candidates": candidates_found[:20],
            "writeup_path": report.get("path", ""),
            "knowledge_update": knowledge_update,
        })
        # Update challenge status.
        try:
            with self.db.connect() as conn:
                conn.execute(
                    "UPDATE challenges SET status = ?, updated_at = ? WHERE id = ?",
                    ("solved" if verified else status, utc_now(), challenge["id"]),
                )
        except Exception:
            LOG.exception("Could not update challenge status")
        return self.db.get_run(run_id) or {}

    def run_sync(
        self,
        run_id: str,
        challenge_id: str,
        budget: SolveBudget,
        *,
        resume: bool = False,
        adaptive_waves: int | None = None,
    ) -> dict:
        return asyncio.run(
            self.run(
                run_id, challenge_id, budget,
                resume=resume, adaptive_waves=adaptive_waves,
            )
        )

    def status(self, challenge_id: str, run_id: str = "") -> dict:
        run = self.db.get_run(run_id) if run_id else (self.db.active_run(challenge_id) or (
            self.db.list_runs(challenge_id, limit=1)[0] if self.db.list_runs(challenge_id, limit=1) else None
        ))
        if not run:
            return {"ok": False, "error": "run not found"}
        steps = self.db.list_steps(run["id"])
        return {
            "ok": True,
            "run": run,
            "steps": [
                {
                    "id": item["id"],
                    "technique_id": item["technique_id"],
                    "status": item["status"],
                    "summary": item["summary"][:500],
                    "duration_ms": item["duration_ms"],
                }
                for item in steps
            ],
            "evidence": evidence_summary(self.db, challenge_id),
            "candidates": self.db.list_candidates(challenge_id),
            "handoffs": (run.get("progress_json") or {}).get("external_handoffs", []),
            "knowledge_hints": (run.get("progress_json") or {}).get("knowledge_hints", []),
        }


class SolveManager:
    """Owns background solver threads and exposes a synchronous workflow mode."""

    def __init__(self, settings: Settings, db: Database) -> None:
        self.settings = settings
        self.db = db
        self.engine = SolveEngine(settings, db)
        self._threads: dict[str, threading.Thread] = {}
        self._lock = threading.Lock()
        self.db.recover_interrupted_runs(max_age_seconds=600)
        seed_techniques(db, [item.spec().model_dump() for item in REGISTRY.values()])

    def start(
        self,
        challenge_id: str,
        budget: SolveBudget,
        *,
        background: bool = True,
        resume: bool = False,
        adaptive_waves: int | None = None,
    ) -> tuple[dict, bool]:
        self.db.recover_interrupted_runs(max_age_seconds=600)
        run, created = self.db.claim_run(
            challenge_id, mode="autonomous", budget=budget.model_dump()
        )
        if not created:
            return run, False
        if resume:
            try:
                self.db.add_investigation_event(
                    challenge_id,
                    kind="resume_requested",
                    summary="Resuming investigation; previously successful techniques will be skipped.",
                    payload={"run_id": run["id"]},
                    run_id=run["id"],
                )
            except Exception:  # noqa: BLE001
                LOG.debug("resume event write failed", exc_info=True)
        if not background:
            try:
                result = self.engine.run_sync(
                    run["id"], challenge_id, budget,
                    resume=resume, adaptive_waves=adaptive_waves,
                )
                return result, True
            except Exception:
                LOG.exception("Synchronous solve %s crashed", run["id"])
                self.db.update_run(
                    run["id"], status="failed",
                    progress={"stop_reason": "engine_crash", "error": traceback.format_exc()[-4000:]},
                )
                raise
        thread = threading.Thread(
            target=self._thread_main,
            args=(run["id"], challenge_id, budget, resume, adaptive_waves),
            name=f"solve-{run['id']}",
            daemon=True,
        )
        with self._lock:
            self._threads[run["id"]] = thread
        thread.start()
        return run, True

    def _thread_main(
        self,
        run_id: str,
        challenge_id: str,
        budget: SolveBudget,
        resume: bool = False,
        adaptive_waves: int | None = None,
    ) -> None:
        try:
            asyncio.run(
                self.engine.run(
                    run_id, challenge_id, budget,
                    resume=resume, adaptive_waves=adaptive_waves,
                )
            )
        except Exception:
            LOG.exception("Autonomous solve %s crashed", run_id)
            self.db.update_run(
                run_id,
                status="failed",
                progress={"stop_reason": "engine_crash", "error": traceback.format_exc()[-4000:]},
            )
        finally:
            with self._lock:
                self._threads.pop(run_id, None)

    def stop(self, run_id: str) -> bool:
        return self.db.request_stop(run_id)

    def active_threads(self) -> list[str]:
        with self._lock:
            return [run_id for run_id, thread in self._threads.items() if thread.is_alive()]
