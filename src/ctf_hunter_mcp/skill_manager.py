"""Structured skill management: validation, dependencies, activation, hierarchy.

The existing ``SkillStore`` remains the index/execution layer. This module adds
the management layer on top of it:

- discovery and metadata registry (version, level, dependencies, references,
  evaluation status);
- validation (missing instructions/tools/dependencies, broken references,
  duplicates, cycles);
- hierarchical views (category -> technique -> advanced);
- dependency resolution with cycle detection;
- dynamic activation ranked from challenge + classification + evidence terms;
- weak-skill identification for continuous improvement.
"""

from __future__ import annotations

import hashlib
import json
import logging
import re
import time
from collections import Counter, defaultdict
from typing import Any

from .capabilities import CapabilityManager
from .config import Settings
from .skills import Skill, SkillStore, _extract_steps, _matches_artifact, _missing_requirement, _trigger_hit

LOG = logging.getLogger(__name__)

LEVELS = ("category", "technique", "advanced")
SEMVER_RE = re.compile(r"^\d+(?:\.\d+){0,2}(?:[-+][A-Za-z0-9.-]+)?$")
KNOWN_REQUIRED_FLAGS = {"attachment", "target"}


class SkillManager:
    def __init__(self, settings: Settings, store: SkillStore | None = None) -> None:
        self.settings = settings
        self.store = store or SkillStore(settings)
        self._capabilities: CapabilityManager | None = None
        try:
            self.store.sync()
        except Exception:  # noqa: BLE001 - discovery errors surface elsewhere
            LOG.debug("skill sync failed during manager init", exc_info=True)

    @property
    def capabilities(self) -> CapabilityManager:
        if self._capabilities is None:
            self._capabilities = CapabilityManager(self.settings)
        return self._capabilities

    # ------------------------------------------------------------- DB views
    def _metadata_rows(self) -> list[dict[str, Any]]:
        """All skill rows without body; cheap for catalog/validation indexes."""
        with self.store.store._connect() as conn:
            rows = conn.execute(
                "SELECT doc_id, title, category, source, metadata_json, updated_at "
                "FROM documents WHERE kind = 'skill' ORDER BY category, title"
            ).fetchall()
        result: list[dict[str, Any]] = []
        for row in rows:
            try:
                metadata = json.loads(row["metadata_json"] or "{}")
            except (TypeError, ValueError):
                metadata = {}
            result.append({
                "doc_id": row["doc_id"],
                "title": row["title"],
                "category": row["category"],
                "source": row["source"],
                "metadata": metadata,
                "updated_at": row["updated_at"],
            })
        return result

    def _doc_body(self, doc_id: str) -> str:
        with self.store.store._connect() as conn:
            row = conn.execute(
                "SELECT body FROM documents WHERE doc_id = ?", (doc_id,)
            ).fetchone()
        return str(row["body"] or "") if row else ""

    def _skill_from_row(self, row: dict[str, Any], *, body: str = "") -> Skill:
        doc = {
            "doc_id": row["doc_id"],
            "title": row["title"],
            "category": row["category"],
            "source": row["source"],
            "metadata": row.get("metadata") or {},
            "body": body,
        }
        return Skill.from_document(doc)

    def _all_skills(self, *, active_only: bool = False) -> list[Skill]:
        self.store.sync()
        skills: list[Skill] = []
        for row in self._metadata_rows():
            skill = self._skill_from_row(row)
            if active_only and not (skill.auto and skill.trusted):
                continue
            skills.append(skill)
        return skills

    # ------------------------------------------------------------- registry
    def registry(
        self,
        *,
        category: str = "",
        active_only: bool = False,
        limit: int = 200,
    ) -> dict[str, Any]:
        wanted = str(category or "").strip().lower()
        rows = self._metadata_rows()
        stats = self.store.stats_map()
        items = []
        for row in rows:
            skill = self._skill_from_row(row)
            if wanted and skill.category.lower() != wanted:
                continue
            if active_only and not (skill.auto and skill.trusted):
                continue
            items.append(self._summary(skill, stats.get(skill.id, {})))
            if limit and len(items) >= limit:
                break
        levels = Counter(item["level"] for item in items)
        categories = Counter(item["category"] for item in items)
        return {
            "count": len(items),
            "total_indexed": len(rows),
            "levels": dict(levels),
            "categories": dict(categories),
            "skills": items,
        }

    @staticmethod
    def _summary(skill: Skill, stat: dict[str, Any] | None = None) -> dict[str, Any]:
        stat = stat or {}
        return {
            "id": skill.id,
            "name": skill.name,
            "category": skill.category,
            "description": skill.description[:300],
            "level": skill.level,
            "version": skill.version,
            "evaluation_status": skill.evaluation_status,
            "validation": skill.validation,
            "depends_on": skill.depends_on,
            "references": skill.references,
            "tools": skill.tools,
            "triggers": skill.triggers[:20],
            "artifacts": skill.artifacts,
            "requires": skill.requires,
            "auto": skill.auto,
            "trusted": skill.trusted,
            "priority": skill.priority,
            "runs": int(stat.get("runs") or 0),
            "ok_runs": int(stat.get("ok_runs") or 0),
            "failures": int(stat.get("failures") or 0),
            "created_at": skill.created_at,
            "updated_at": skill.updated_at,
            "source_url": skill.source_url,
            "source_license": skill.source_license,
        }

    def overview(self, *, category: str = "", active_only: bool = False) -> dict[str, Any]:
        wanted = str(category or "").strip().lower()
        rows = self._metadata_rows()
        stats = self.store.stats_map()
        levels: Counter = Counter()
        categories: Counter = Counter()
        active = 0
        dependencies = 0
        missing_dependencies = 0
        all_names = {row["doc_id"].removeprefix("skill:") for row in rows}
        coverage: Counter = Counter()
        tracked_fields = (
            "version", "level", "depends_on", "references",
            "created_at", "updated_at", "evaluation_status",
        )
        for row in rows:
            skill = self._skill_from_row(row)
            if wanted and skill.category.lower() != wanted:
                continue
            if active_only and not (skill.auto and skill.trusted):
                continue
            if skill.auto and skill.trusted:
                active += 1
            levels[skill.level] += 1
            categories[skill.category] += 1
            dependencies += len(skill.depends_on)
            missing_dependencies += sum(1 for dep in skill.depends_on if dep not in all_names)
            metadata = row.get("metadata") or {}
            explicit = set(metadata.get("explicit_fields") or [])
            for field in tracked_fields:
                if field in explicit:
                    coverage[field] += 1
        checked = sum(categories.values())
        return {
            "total_indexed": len(rows),
            "active": active,
            "levels": dict(levels),
            "categories": dict(categories),
            "dependency_edges": dependencies,
            "missing_dependencies": missing_dependencies,
            "metadata_coverage": {
                field: {
                    "count": int(coverage.get(field, 0)),
                    "rate": round(coverage.get(field, 0) / checked, 3) if checked else 0.0,
                }
                for field in tracked_fields
            },
            "skills_with_runs": len(stats),
            "skill_run_total": sum(int(item.get("runs") or 0) for item in stats.values()),
        }

    # ------------------------------------------------------------- validation
    def validate_skill(
        self,
        skill: Skill,
        *,
        names: set[str] | None = None,
        name_counts: Counter | None = None,
        body_hashes: dict[str, list[str]] | None = None,
        caps: CapabilityManager | None = None,
    ) -> dict[str, Any]:
        names = names if names is not None else {item.id for item in self._all_skills()}
        caps = caps or self.capabilities
        issues: list[dict[str, str]] = []

        def issue(code: str, severity: str, message: str) -> None:
            issues.append({"code": code, "severity": severity, "message": message})

        if not skill.id:
            issue("missing_id", "error", "skill has no id")
        if not skill.name:
            issue("missing_name", "error", "skill has no name")
        if not skill.description:
            issue("missing_description", "warning", "skill has no description")
        if not skill.body or len(skill.body.strip()) < 40:
            issue("missing_instructions", "error", "skill body is empty or too short to be a workflow")
        elif not any(
            marker in skill.body.lower()
            for marker in ("```", "##", "step", "workflow", "run ", "check", "inspect")
        ):
            issue("missing_instructions", "warning", "skill body has no recognizable instructions")
        if not skill.triggers:
            issue("missing_triggers", "warning", "skill has no activation triggers")
        if not SEMVER_RE.match(skill.version or ""):
            issue("invalid_version", "warning", f"version is not semver-like: {skill.version}")
        if skill.level not in LEVELS:
            issue("invalid_level", "warning", f"level must be one of {LEVELS}: {skill.level}")
        unknown_requires = [item for item in skill.requires if item.lower() not in KNOWN_REQUIRED_FLAGS]
        if unknown_requires:
            issue("unknown_requirement", "warning", f"unknown requires entries: {unknown_requires}")
        for dependency in skill.depends_on:
            if dependency not in names:
                issue("missing_dependency", "error", f"depends_on references unknown skill: {dependency}")
        for reference in skill.references:
            ref = str(reference).strip()
            if ref.startswith("skill:"):
                target = ref.removeprefix("skill:")
                if target not in names:
                    issue("broken_reference", "warning", f"reference not found: {ref}")
        if name_counts is not None:
            key = (skill.category.lower(), skill.name.strip().lower())
            if name_counts.get(key, 0) > 1:
                issue("duplicate_name", "warning", f"duplicate skill name in category: {skill.name}")
        if body_hashes is not None and skill.body:
            digest = hashlib.sha256(skill.body.strip().encode("utf-8")).hexdigest()
            owners = body_hashes.get(digest) or []
            if len(owners) > 1:
                others = [owner for owner in owners if owner != skill.id]
                issue("duplicate_content", "warning", f"same body as: {', '.join(others[:5])}")
        missing_tools = caps.missing_for_tools(skill.tools) if skill.tools else []
        for missing in missing_tools:
            available = ", ".join(missing.get("available_alternatives") or []) or "none detected"
            issue(
                "missing_tool",
                "warning",
                f"tool unavailable: {missing['tool']} (available alternatives: {available})",
            )
        missing_optional = (
            caps.missing_for_tools(skill.optional_tools) if skill.optional_tools else []
        )
        for missing in missing_optional:
            available = ", ".join(missing.get("available_alternatives") or []) or "none detected"
            issue(
                "optional_tool_unavailable",
                "info",
                f"optional tool unavailable: {missing['tool']} (alternatives: {available})",
            )
        # Cycle detection starting at this skill.
        cycle = self._find_cycle(skill.id, names)
        if cycle:
            issue("dependency_cycle", "error", "dependency cycle: " + " -> ".join(cycle))
        errors = sum(1 for item in issues if item["severity"] == "error")
        warnings = sum(1 for item in issues if item["severity"] == "warning")
        return {
            "skill_id": skill.id,
            "name": skill.name,
            "category": skill.category,
            "ok": errors == 0,
            "error_count": errors,
            "warning_count": warnings,
            "issues": issues,
            "missing_tools": missing_tools,
            "missing_optional_tools": missing_optional,
            "dependencies": skill.depends_on,
            "version": skill.version,
            "level": skill.level,
        }

    def _dependency_map(self) -> dict[str, list[str]]:
        mapping: dict[str, list[str]] = {}
        for row in self._metadata_rows():
            skill = self._skill_from_row(row)
            mapping[skill.id] = list(skill.depends_on)
        return mapping

    def _find_cycle(self, start: str, names: set[str]) -> list[str]:
        mapping = getattr(self, "_cycle_map", None)
        if mapping is None:
            mapping = self._dependency_map()
            self._cycle_map = mapping
        path: list[str] = []
        visiting: set[str] = set()
        done: set[str] = set()

        def dfs(node: str) -> list[str]:
            if node in visiting:
                index = path.index(node) if node in path else 0
                return [*path[index:], node]
            if node in done or node not in names:
                return []
            visiting.add(node)
            path.append(node)
            for dep in mapping.get(node, []):
                found = dfs(dep)
                if found:
                    return found
            path.pop()
            visiting.discard(node)
            done.add(node)
            return []

        return dfs(start)

    def validate_all(
        self,
        *,
        category: str = "",
        skill_id: str = "",
        limit: int = 500,
        include_ok: bool = False,
    ) -> dict[str, Any]:
        try:
            self._cycle_map = self._dependency_map()
        except Exception:  # noqa: BLE001
            self._cycle_map = {}
        rows = self._metadata_rows()
        all_skills = [self._skill_from_row(row) for row in rows]
        names = {skill.id for skill in all_skills}
        name_counts = Counter(
            (skill.category.lower(), skill.name.strip().lower()) for skill in all_skills
        )
        # Body hashes require bodies; compute for target scope only when bounded.
        target = []
        wanted_category = str(category or "").strip().lower()
        for row in rows:
            skill = self._skill_from_row(row)
            if skill_id and skill.id != skill_id:
                continue
            if wanted_category and skill.category.lower() != wanted_category:
                continue
            target.append(skill)
            if limit and len(target) >= limit:
                break
        body_hashes: dict[str, list[str]] = defaultdict(list)
        bodies: dict[str, str] = {}
        for skill in target:
            body = self._doc_body(f"skill:{skill.id}")
            skill.body = body
            bodies[skill.id] = body
            if body:
                digest = hashlib.sha256(body.strip().encode("utf-8")).hexdigest()
                body_hashes[digest].append(skill.id)
        caps = self.capabilities
        results = []
        invalid = 0
        warnings = 0
        issue_counts: Counter = Counter()
        for skill in target:
            result = self.validate_skill(
                skill,
                names=names,
                name_counts=name_counts,
                body_hashes=body_hashes,
                caps=caps,
            )
            if not result["ok"]:
                invalid += 1
            warnings += result["warning_count"]
            for item in result["issues"]:
                issue_counts[item["code"]] += 1
            if include_ok or not result["ok"] or result["warning_count"] or result["issues"]:
                results.append(result)
        results.sort(key=lambda item: (-item["error_count"], -item["warning_count"], item["skill_id"]))
        return {
            "checked": len(target),
            "total_skills": len(rows),
            "invalid": invalid,
            "warning_count": warnings,
            "issue_counts": dict(issue_counts),
            "results": results[:100],
            "truncated": len(results) > 100,
        }

    # ------------------------------------------------------------- dependencies
    def resolve_dependencies(
        self, skill_ids: list[str], *, max_depth: int = 8
    ) -> dict[str, Any]:
        mapping = self._dependency_map()
        titles: dict[str, Skill] = {}
        rows_by_id = {row["doc_id"].removeprefix("skill:"): row for row in self._metadata_rows()}
        for sid, row in rows_by_id.items():
            titles[sid] = self._skill_from_row(row)
        order: list[str] = []
        visiting: set[str] = set()
        visited: set[str] = set()
        missing: list[str] = []
        cycles: list[list[str]] = []
        edges: dict[str, list[str]] = {}
        planned: set[str] = set()

        def visit(node: str, path: list[str], depth: int) -> None:
            if node in visiting:
                try:
                    start = path.index(node)
                    cycle = [*path[start:], node]
                except ValueError:
                    cycle = [node]
                if cycle not in cycles:
                    cycles.append(cycle)
                return
            if node in visited:
                return
            if depth > max_depth:
                missing.append(f"depth-exceeded:{node}")
                return
            if node not in mapping:
                if node not in missing:
                    missing.append(node)
                return
            visiting.add(node)
            deps = list(mapping.get(node) or [])
            edges[node] = deps
            for dep in deps:
                visit(dep, [*path, node], depth + 1)
            visiting.discard(node)
            visited.add(node)
            if node not in planned:
                order.append(node)
                planned.add(node)

        for requested in skill_ids:
            requested = str(requested).removeprefix("skill:")
            if requested not in mapping:
                if requested not in missing:
                    missing.append(requested)
                continue
            visit(requested, [], 0)
        return {
            "order": order,
            "requested": [str(item).removeprefix("skill:") for item in skill_ids],
            "missing": missing,
            "cycles": cycles,
            "edges": edges,
            "details": [
                {
                    "id": sid,
                    "name": titles[sid].name if sid in titles else "",
                    "category": titles[sid].category if sid in titles else "",
                    "level": titles[sid].level if sid in titles else "",
                }
                for sid in order
                if sid in titles
            ],
        }

    # ------------------------------------------------------------- hierarchy
    def hierarchy(self, *, category: str = "") -> dict[str, Any]:
        wanted = str(category or "").strip().lower()
        grouped: dict[str, dict[str, list[dict[str, Any]]]] = defaultdict(
            lambda: {level: [] for level in LEVELS}
        )
        edges = []
        for row in self._metadata_rows():
            skill = self._skill_from_row(row)
            if wanted and skill.category.lower() != wanted:
                continue
            level = skill.level if skill.level in LEVELS else "technique"
            grouped[skill.category][level].append({
                "id": skill.id,
                "name": skill.name,
                "version": skill.version,
                "validation": skill.validation,
                "depends_on": skill.depends_on,
            })
            for dep in skill.depends_on:
                edges.append({"from": skill.id, "to": dep})
        return {
            "category": wanted,
            "categories": {
                category: {
                    "levels": levels,
                    "counts": {level: len(items) for level, items in levels.items()},
                }
                for category, levels in sorted(grouped.items())
            },
            "dependency_edges": edges,
            "levels": list(LEVELS),
        }

    # ------------------------------------------------------------- activation
    def activate(
        self,
        challenge: dict[str, Any],
        classification: dict[str, Any] | None = None,
        *,
        attachments: list[dict[str, Any]] | None = None,
        evidence_terms: list[str] | None = None,
        limit: int = 6,
        include_dependencies: bool = True,
    ) -> list[dict[str, Any]]:
        classification = classification or {}
        attachments = list(
            attachments if attachments is not None else challenge.get("attachments") or []
        )
        primary = str(
            classification.get("primary") or classification.get("primary_category") or ""
        ).lower()
        secondary = [
            str(item).lower() for item in (classification.get("secondary") or [])
            if isinstance(item, str)
        ]
        parts = [
            challenge.get("name", ""),
            challenge.get("description", ""),
            challenge.get("category", ""),
            primary,
            " ".join(secondary),
            " ".join(str(item) for item in classification.get("signals", []) or []),
            " ".join(str(item.get("name", "")) for item in attachments),
            " ".join(str(item) for item in (evidence_terms or [])),
        ]
        query = " ".join(str(part) for part in parts if part)[:4000]
        lowered = query.lower()
        tokens = set(re.findall(r"[a-z0-9_.+-]{2,}", lowered))
        attachment_names = [
            str(item.get("name") or item.get("stored_path") or "")
            for item in attachments
        ]
        skills = self._all_skills(active_only=True)
        stats = self.store.stats_map()
        caps = self.capabilities
        missing_cache: dict[tuple[str, ...], list[dict[str, Any]]] = {}
        self._cycle_map = None
        scored: list[tuple[float, Skill, dict[str, Any]]] = []
        for skill in skills:
            if _missing_requirement(skill, challenge, attachments):
                continue
            artifact_match = bool(skill.artifacts) and any(
                _matches_artifact(name, skill.artifacts) for name in attachment_names
            )
            if skill.artifacts and not artifact_match:
                continue
            hits = sum(1 for trigger in skill.triggers if _trigger_hit(trigger, lowered, tokens))
            category_match = bool(primary and skill.category.lower() == primary)
            secondary_match = bool(
                not category_match and skill.category.lower() in secondary
            )
            if not hits and not artifact_match:
                continue
            reasons: list[str] = []
            score = float(hits) * 3.0
            if hits:
                reasons.append(f"trigger_hits={hits}")
            if category_match:
                score += 2.0
                reasons.append("primary_category")
            if secondary_match:
                score += 1.0
                reasons.append("secondary_category")
            if artifact_match:
                score += 3.0
                reasons.append("artifact_match")
            score += min(1.0, skill.priority / 100.0)
            if skill.evaluation_status in {"verified", "tested"}:
                score += 0.75
                reasons.append(f"evaluation={skill.evaluation_status}")
            elif skill.validation in {"tested", "authored"}:
                score += 0.35
                reasons.append(f"validation={skill.validation}")
            stat = stats.get(skill.id)
            if stat and stat["runs"]:
                runs = max(1, int(stat["runs"]))
                success_rate = int(stat["ok_runs"]) / runs
                failure_rate = int(stat["failures"]) / runs
                score += success_rate * 3.0
                score -= failure_rate * 3.0
                if int(stat["failures"]) >= 3 and int(stat["ok_runs"]) == 0:
                    score -= 4.0
                    reasons.append("previously_failing")
            tool_key = tuple(skill.tools)
            if skill.tools:
                missing = missing_cache.get(tool_key)
                if missing is None:
                    missing = caps.missing_for_tools(skill.tools)
                    missing_cache[tool_key] = missing
                if missing:
                    score -= min(1.5, 0.5 * len(missing))
                    reasons.append(f"missing_tools={','.join(item['tool'] for item in missing)}")
            else:
                missing = []
            skill.match_score = score
            scored.append((score, skill, {
                "reasons": reasons,
                "missing_tools": missing,
                "primary_category_match": category_match,
                "secondary_category_match": secondary_match,
                "artifact_match": artifact_match,
            }))
        scored.sort(key=lambda item: (-item[0], item[1].id))
        chosen = scored[: max(1, min(int(limit), 20))]
        selected_ids = [skill.id for _, skill, _ in chosen]
        detail_by_id: dict[str, dict[str, Any]] = {}
        chosen_map: dict[str, Skill] = {}
        for score, skill, detail in chosen:
            skill.body = self._doc_body(f"skill:{skill.id}")
            detail_by_id[skill.id] = {
                "selected": True,
                "score": round(score, 3),
                "dependency_of": [],
                **detail,
            }
            chosen_map[skill.id] = skill
        ordered_ids: list[str] = []
        dependency_entries: list[dict[str, Any]] = []
        if include_dependencies and selected_ids:
            resolution = self.resolve_dependencies(selected_ids)
            for dependency_id in resolution["order"]:
                if dependency_id in chosen_map:
                    if dependency_id not in ordered_ids:
                        ordered_ids.append(dependency_id)
                    continue
                row = next(
                    (item for item in self._metadata_rows()
                     if item["doc_id"] == f"skill:{dependency_id}"),
                    None,
                )
                if row is None:
                    continue
                dep_skill = self._skill_from_row(row)
                dep_body = self._doc_body(f"skill:{dependency_id}")
                dep_skill.body = dep_body
                dependency_entries.append({
                    "skill": dep_skill,
                    "dependency_of": [
                        owner for owner, owner_skill in chosen_map.items()
                        if dependency_id in owner_skill.depends_on
                    ],
                })
        activated: list[dict[str, Any]] = []
        for entry in dependency_entries:
            skill = entry["skill"]
            activated.append(self._activation_view(
                skill,
                selected=False,
                score=0.0,
                detail={
                    "reasons": ["dependency"],
                    "missing_tools": caps.missing_for_tools(skill.tools) if skill.tools else [],
                    "dependency_of": entry["dependency_of"],
                },
            ))
        for skill_id in ordered_ids:
            skill = chosen_map[skill_id]
            detail = detail_by_id[skill_id]
            activated.append(self._activation_view(
                skill, selected=True, score=float(detail["score"]), detail=detail
            ))
        return activated

    def _activation_view(
        self,
        skill: Skill,
        *,
        selected: bool,
        score: float,
        detail: dict[str, Any],
    ) -> dict[str, Any]:
        return {
            "id": skill.id,
            "name": skill.name,
            "description": skill.description,
            "category": skill.category,
            "triggers": skill.triggers,
            "tools": skill.tools,
            "optional_tools": skill.optional_tools,
            "artifacts": skill.artifacts,
            "requires": skill.requires,
            "level": skill.level,
            "version": skill.version,
            "evaluation_status": skill.evaluation_status,
            "validation": skill.validation,
            "auto": skill.auto,
            "trusted": skill.trusted,
            "priority": skill.priority,
            "network": skill.network,
            "sandbox": skill.sandbox,
            "source_playbook": skill.source_playbook,
            "source_type": skill.source_type,
            "body": skill.body[:6000],
            "steps": len(_extract_steps(skill.body)) if skill.body else 0,
            "executable": bool(_extract_steps(skill.body)) if skill.body else False,
            "depends_on": skill.depends_on,
            "references": skill.references,
            "selected": selected,
            "score": round(score, 3),
            "match_score": round(score, 3),
            "reasons": detail.get("reasons", []),
            "missing_tools": detail.get("missing_tools", []),
            "dependency_of": detail.get("dependency_of", []),
        }

    # ------------------------------------------------------------- weak skills
    def weak_skills(self, *, limit: int = 20, min_runs: int = 1) -> dict[str, Any]:
        stats = self.store.stats_map()
        rows = {row["doc_id"].removeprefix("skill:"): row for row in self._metadata_rows()}
        mapping = self._dependency_map()
        weak: list[dict[str, Any]] = []
        for skill_id, stat in stats.items():
            runs = int(stat.get("runs") or 0)
            if runs < min_runs:
                continue
            ok_runs = int(stat.get("ok_runs") or 0)
            failures = int(stat.get("failures") or 0)
            candidate_runs = int(stat.get("candidate_runs") or 0)
            success_rate = ok_runs / runs if runs else 0.0
            failure_rate = failures / runs if runs else 0.0
            yield_rate = candidate_runs / runs if runs else 0.0
            reasons: list[str] = []
            if failures >= 3 and ok_runs == 0:
                reasons.append("failing_without_success")
            elif failure_rate >= 0.5:
                reasons.append(f"high_failure_rate={failure_rate:.2f}")
            elif success_rate < 0.4:
                reasons.append(f"low_success_rate={success_rate:.2f}")
            if yield_rate < 0.2 and runs >= 3:
                reasons.append(f"low_candidate_yield={yield_rate:.2f}")
            if not reasons:
                continue
            row = rows.get(skill_id)
            skill = self._skill_from_row(row) if row else None
            issues = []
            if skill:
                for dep in mapping.get(skill_id, []):
                    if dep not in rows:
                        issues.append(f"missing_dependency:{dep}")
            recommendation = []
            if "failing_without_success" in reasons:
                recommendation.append("add regression fixture or disable auto until fixed")
            if any(item.startswith("low_candidate_yield") for item in reasons):
                recommendation.append("improve flag extraction/verification step or triggers")
            if issues:
                recommendation.append("repair skill dependencies")
            weak.append({
                "id": skill_id,
                "name": skill.name if skill else skill_id,
                "category": skill.category if skill else "",
                "runs": runs,
                "ok_runs": ok_runs,
                "failures": failures,
                "candidate_runs": candidate_runs,
                "success_rate": round(success_rate, 3),
                "failure_rate": round(failure_rate, 3),
                "reasons": reasons,
                "validation_issues": issues,
                "recommendations": recommendation or ["review skill steps and add a test fixture"],
            })
        weak.sort(key=lambda item: (-item["failures"], item["success_rate"], item["id"]))
        return {
            "count": len(weak),
            "active_skills_with_runs": len(stats),
            "weak": weak[: max(1, min(int(limit), 200))],
        }
