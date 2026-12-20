"""Bounded attack-tree planning over persisted hypotheses and stage state.

Hypotheses already form a tree via ``parent_id``. This module turns that tree
plus typed ``stage_state`` evidence and proof gates into a deterministic
frontier of branches the solver can schedule next. It is intentionally
node-local and additive: it never invents flags or marks a branch verified
without explicit proof.
"""

from __future__ import annotations

import json
import re
from typing import Any

_ACTIVE = {"open", "supported"}
_CLOSED = {"refuted"}
_STOP_WORDS = {
    "about", "after", "again", "artifact", "challenge", "contains", "could",
    "from", "have", "hidden", "into", "likely", "might", "other", "should",
    "that", "their", "there", "these", "this", "using", "with", "would",
}


def _tokens(text: str) -> set[str]:
    return {
        token for token in re.findall(r"[a-z0-9_]{4,}", (text or "").lower())
        if token not in _STOP_WORDS
    }


def _stage_state_proofs(node: dict[str, Any], stage_state: list[dict[str, Any]]) -> list[dict[str, Any]]:
    node_id = str(node.get("id") or "").lower()
    title = str(node.get("title") or "").lower()
    title_tokens = _tokens(title)
    matched: list[dict[str, Any]] = []
    for item in stage_state or []:
        if str(item.get("kind") or "") not in {"proof", "hypothesis", "finding", "capability"}:
            continue
        if str(item.get("status") or "") != "verified" or not str(item.get("proof") or "").strip():
            continue
        haystack = " ".join([
            str(item.get("key") or ""),
            str(item.get("source") or ""),
            str(item.get("stage") or ""),
            str(item.get("value") or "")[:400],
            str(item.get("proof") or "")[:400],
            json.dumps(item.get("metadata_json") or {}, ensure_ascii=False)[:600],
        ]).lower()
        if (node_id and node_id in haystack) or (title and title in haystack):
            matched.append(item)
            continue
        if title_tokens:
            overlap = title_tokens & _tokens(haystack)
            if len(overlap) >= 2:
                matched.append(item)
    return matched


def build_attack_tree(
    hypotheses: list[dict[str, Any]],
    stage_state: list[dict[str, Any]] | None = None,
    *,
    category: str = "",
    max_nodes: int = 200,
) -> dict[str, Any]:
    stage_state = list(stage_state or [])
    nodes: dict[str, dict[str, Any]] = {}
    for raw in (hypotheses or [])[:max(1, int(max_nodes))]:
        item = dict(raw)
        node_id = str(item.get("id") or "")
        if not node_id:
            continue
        evidence = list(item.get("evidence") or [])
        non_seed = [ref for ref in evidence if isinstance(ref, dict) and ref.get("type") != "seed"]
        status = str(item.get("status") or "open").lower()
        confidence = float(item.get("confidence") or 0.0)
        rank_score = float(item.get("rank_score") or 0.0)
        if rank_score <= 0:
            rank_score = confidence + min(0.2, 0.04 * len(non_seed))
            rank_score += {"supported": 0.1, "confirmed": 0.2, "refuted": -0.3}.get(status, 0.0)
        proofs = _stage_state_proofs(item, stage_state)
        techniques = [str(tech) for tech in (item.get("techniques") or [])]
        attempted = [str(tech) for tech in (item.get("attempted_techniques") or [])]
        untried = [tech for tech in techniques if tech not in attempted]
        proof_gate = {
            "required": True,
            "satisfied": bool(proofs),
            "proof_count": len(proofs),
            "proof_keys": [
                f"{entry.get('kind')}:{entry.get('key')}" for entry in proofs[:5]
            ],
        }
        nodes[node_id] = {
            "id": node_id,
            "parent_id": str(item.get("parent_id") or ""),
            "title": str(item.get("title") or ""),
            "description": str(item.get("description") or ""),
            "category": str(item.get("category") or category or "misc"),
            "status": status,
            "confidence": round(confidence, 3),
            "score": round(max(0.0, min(1.8, rank_score)), 3),
            "evidence_count": len(non_seed),
            "evidence": non_seed[-10:],
            "techniques": techniques,
            "attempted_techniques": attempted,
            "untried_techniques": untried,
            "proof_gate": proof_gate,
            "children_ids": [],
            "depth": 0,
            "blocked_by": "",
            "blocked": False,
            "source": "hypothesis",
            "next_action": "",
        }

    # Wire children only when the parent exists in this challenge tree.
    for node in nodes.values():
        parent_id = node["parent_id"]
        if parent_id and parent_id in nodes and parent_id != node["id"]:
            nodes[parent_id]["children_ids"].append(node["id"])
        elif parent_id and parent_id not in nodes:
            # Orphaned parent reference: treat as a root, keep the raw pointer.
            node["parent_id"] = ""

    roots = [
        node for node in nodes.values()
        if not node["parent_id"] or node["parent_id"] not in nodes
    ]

    def walk(node: dict[str, Any], depth: int, blocked_by: str, seen: set[str]) -> None:
        node["depth"] = depth
        if blocked_by:
            node["blocked"] = True
            node["blocked_by"] = blocked_by
        else:
            # A refuted node blocks itself and every descendant.
            if node["status"] in _CLOSED:
                node["blocked"] = True
                node["blocked_by"] = node["id"]
                blocked_by = node["id"]
            else:
                blocked_by = ""
            node["blocked_by"] = blocked_by
            node["blocked"] = bool(blocked_by)
        if node["id"] in seen:
            return
        seen.add(node["id"])
        for child_id in node["children_ids"]:
            child = nodes.get(child_id)
            if child is not None:
                walk(child, depth + 1, node["blocked_by"], seen)

    seen_global: set[str] = set()
    for root in sorted(roots, key=lambda item: (-item["score"], item["id"])):
        walk(root, 0, "", seen_global)
    # Disconnected cycles (should not happen, but never loop forever).
    for node in sorted(nodes.values(), key=lambda item: (-item["score"], item["id"])):
        if node["id"] not in seen_global:
            walk(node, 0, "", seen_global)

    frontier: list[dict[str, Any]] = []
    for node in nodes.values():
        if node["blocked"] or node["status"] in _CLOSED:
            continue
        proof_ok = bool(node["proof_gate"]["satisfied"])
        if node["status"] == "confirmed" and not proof_ok:
            # Confirmed status without a verified proof item is a gate, not a
            # reason to skip the branch.
            eligible = True
        elif node["status"] in _ACTIVE:
            eligible = True
        else:
            eligible = False
        if not eligible:
            continue
        score = node["score"]
        if node["status"] == "supported":
            score += 0.04
        elif node["status"] == "confirmed" and proof_ok:
            score += 0.02
        if node["untried_techniques"]:
            score += 0.03
        if node["status"] == "confirmed" and not proof_ok:
            score += 0.08
            node["next_action"] = (
                "Record explicit proof with record_stage_state(kind=proof, "
                "status=verified, proof=...) before treating this branch as verified."
            )
        elif node["untried_techniques"]:
            node["next_action"] = (
                "Run untried branch technique(s): "
                + ", ".join(node["untried_techniques"][:5])
            )
        elif node["evidence_count"] == 0:
            node["next_action"] = (
                "Collect artifact/evidence matching this branch before advancing."
            )
        else:
            node["next_action"] = (
                "Replan with this branch's evidence terms and verify the next gate."
            )
        node["score"] = round(min(1.8, score), 3)
        frontier.append(node)

    frontier.sort(key=lambda item: (-item["score"], item["id"]))
    for index, node in enumerate(frontier, start=1):
        node["frontier_rank"] = index

    next_branch: dict[str, Any] | None = frontier[0] if frontier else None
    if next_branch is None:
        # No open hypotheses: emit deterministic seed branches from the
        # category planner rather than leaving the scheduler idle.
        try:
            from .planner import HYPOTHESES

            titles = list(HYPOTHESES.get(category or "misc", HYPOTHESES.get("misc", [])))[:3]
        except Exception:  # noqa: BLE001
            titles = []
        synthetic = []
        for index, title in enumerate(titles, start=1):
            node = {
                "id": f"seed-branch-{index}",
                "parent_id": "",
                "title": title,
                "description": "Synthetic branch generated from category hypotheses.",
                "category": category or "misc",
                "status": "open",
                "confidence": 0.5,
                "score": round(0.45 - index * 0.02, 3),
                "evidence_count": 0,
                "evidence": [],
                "techniques": [],
                "attempted_techniques": [],
                "untried_techniques": [],
                "proof_gate": {
                    "required": True,
                    "satisfied": False,
                    "proof_count": 0,
                    "proof_keys": [],
                },
                "children_ids": [],
                "depth": 0,
                "blocked_by": "",
                "blocked": False,
                "source": "synthetic",
                "frontier_rank": index,
                "next_action": "Seed a hypothesis with add_hypothesis, then collect supporting evidence.",
            }
            synthetic.append(node)
        if synthetic:
            next_branch = synthetic[0]
            frontier = synthetic
        else:
            next_branch = None

    # Detect duplicate/cycle node ids only for reporting; the tree is already
    # cycle-safe via walk().
    return {
        "category": category or "misc",
        "nodes": sorted(nodes.values(), key=lambda item: (item["depth"], -item["score"], item["id"])),
        "frontier": frontier[:50],
        "next_branch": next_branch,
        "root_count": len(roots),
        "summary": {
            "nodes": len(nodes),
            "frontier": len(frontier),
            "blocked": sum(1 for node in nodes.values() if node["blocked"]),
            "supported": sum(1 for node in nodes.values() if node["status"] == "supported"),
            "confirmed": sum(1 for node in nodes.values() if node["status"] == "confirmed"),
            "refuted": sum(1 for node in nodes.values() if node["status"] == "refuted"),
            "proof_gates_satisfied": sum(
                1 for node in nodes.values() if node["proof_gate"]["satisfied"]
            ),
            "next_branch_id": (next_branch or {}).get("id", ""),
            "next_branch_source": (next_branch or {}).get("source", ""),
        },
    }


def parallel_branch_techniques(
    tree: dict[str, Any],
    available_ids: set[str] | list[str] | tuple[str, ...],
    *,
    attempted: set[str] | None = None,
    limit: int = 3,
) -> list[dict[str, Any]]:
    """Return concrete techniques linked to distinct frontier branches.

    Used by adaptive waves to execute independent branch work concurrently,
    bounded by the caller's ``max_parallel`` budget. Techniques that were
    already attempted or are absent from the registry are skipped.
    """
    available = set(available_ids or ())
    attempted = set(attempted or ())
    selected: list[dict[str, Any]] = []
    seen: set[str] = set()
    for branch in tree.get("frontier") or []:
        if str(branch.get("source") or "") != "hypothesis":
            continue
        for technique_id in branch.get("untried_techniques") or []:
            clean = str(technique_id)
            if (
                not clean
                or clean in attempted
                or clean in seen
                or (available and clean not in available)
            ):
                continue
            seen.add(clean)
            selected.append({
                "branch_id": str(branch.get("id") or ""),
                "branch_title": str(branch.get("title") or ""),
                "branch_score": float(branch.get("score") or 0.0),
                "technique_id": clean,
            })
            if len(selected) >= max(1, int(limit)):
                return selected
    return selected


def branch_evidence_terms(branch: dict[str, Any] | None, *, limit: int = 8) -> list[str]:
    """Turn a frontier branch into planner evidence terms."""
    if not branch:
        return []
    terms: list[str] = []
    title = str(branch.get("title") or "").strip()
    if title:
        terms.append(f"attack_branch {title[:220]}")
    description = str(branch.get("description") or "").strip()
    if description:
        terms.append(f"attack_branch_detail {description[:220]}")
    for technique in (branch.get("untried_techniques") or [])[:4]:
        terms.append(f"attack_branch_technique {technique}")
    for ref in (branch.get("evidence") or [])[-3:]:
        if not isinstance(ref, dict):
            continue
        summary = ref.get("summary") or ref.get("note") or ref.get("source") or ""
        if summary:
            terms.append(f"attack_branch_evidence {str(summary)[:180]}")
    deduped: list[str] = []
    for term in terms:
        if term not in deduped:
            deduped.append(term)
    return deduped[: max(1, int(limit))]
