"""Reusable CTF knowledge: local technique statistics plus optional Neo4j graph."""

from __future__ import annotations

import hashlib
import logging
from typing import Any

from .config import Settings
from .db import Database

LOG = logging.getLogger(__name__)

try:
    from neo4j import GraphDatabase
except ImportError:  # pragma: no cover - optional dependency
    GraphDatabase = None  # type: ignore[assignment]


def seed_techniques(db: Database, specs: list[dict]) -> None:
    for spec in specs:
        db.upsert_knowledge(
            kind="technique",
            key=spec["id"],
            value={
                "title": spec["title"],
                "categories": spec["categories"],
                "description": spec.get("description", ""),
                "external_mcp": spec.get("external_mcp", ""),
                "external_tool": spec.get("external_tool", ""),
            },
            category=(spec.get("categories") or [""])[0],
        )


def record_outcome(
    db: Database,
    *,
    technique_id: str,
    category: str,
    success: bool,
    summary: str,
    challenge_id: str,
) -> None:
    db.upsert_knowledge(
        kind="technique",
        key=technique_id,
        value={
            "last_outcome": "success" if success else "no_signal",
            "last_challenge": challenge_id,
            "last_summary": summary[:1000],
        },
        category=category,
        success=success,
    )


def _driver(settings: Settings):
    if GraphDatabase is None or not settings.neo4j_uri or not settings.neo4j_password:
        return None
    return GraphDatabase.driver(
        settings.neo4j_uri,
        auth=(settings.neo4j_user, settings.neo4j_password),
        connection_timeout=8,
    )


def neo4j_status(settings: Settings) -> dict:
    driver = _driver(settings)
    if driver is None:
        return {
            "configured": bool(settings.neo4j_uri and settings.neo4j_password),
            "reachable": False,
            "reason": "neo4j driver or configuration missing",
        }
    try:
        driver.verify_connectivity()
        with driver.session(database=settings.neo4j_database) as session:
            record = session.run("RETURN 1 AS ok").single()
        return {
            "configured": True,
            "reachable": bool(record and record["ok"] == 1),
            "uri": settings.neo4j_uri,
            "database": settings.neo4j_database,
        }
    except Exception as exc:  # driver raises several exception types
        return {"configured": True, "reachable": False, "reason": str(exc)[:500]}
    finally:
        driver.close()


def sync_challenge(settings: Settings, db: Database, challenge: dict, run: dict | None = None) -> dict:
    driver = _driver(settings)
    if driver is None:
        return {"ok": False, "reason": "neo4j_not_configured"}
    candidates = db.list_candidates(challenge["id"])
    findings = db.list_findings(challenge["id"], limit=100)
    steps = db.list_steps(run["id"]) if run else []
    try:
        with driver.session(database=settings.neo4j_database) as session:
            session.run(
                """
                MERGE (c:Challenge {id: $id})
                SET c.name = $name, c.category = $category, c.status = $status,
                    c.updated_at = datetime()
                MERGE (cat:Category {name: $category})
                MERGE (c)-[:HAS_CATEGORY]->(cat)
                """,
                id=challenge["id"],
                name=challenge["name"],
                category=challenge["category"],
                status=challenge["status"],
            )
            for step in steps:
                session.run(
                    """
                    MATCH (c:Challenge {id: $challenge_id})
                    MERGE (t:Technique {id: $technique_id})
                    MERGE (c)-[r:USED]->(t)
                    SET r.status = $status, r.duration_ms = $duration_ms
                    """,
                    challenge_id=challenge["id"],
                    technique_id=step["technique_id"],
                    status=step["status"],
                    duration_ms=step["duration_ms"],
                )
            for finding in findings[:50]:
                if finding["kind"].startswith("clue:"):
                    continue
                session.run(
                    """
                    MATCH (c:Challenge {id: $challenge_id})
                    MERGE (f:Finding {id: $finding_id})
                    SET f.kind = $kind, f.value = $value, f.source = $source,
                        f.confidence = $confidence
                    MERGE (c)-[:HAS_FINDING]->(f)
                    """,
                    challenge_id=challenge["id"],
                    finding_id=f"{challenge['id']}:{finding['id']}",
                    kind=finding["kind"],
                    value=str(finding["value"])[:2000],
                    source=str(finding["source"])[:500],
                    confidence=finding["confidence"],
                )
            for candidate in candidates[:20]:
                value_hash = hashlib.sha256(candidate["value"].encode()).hexdigest()
                session.run(
                    """
                    MATCH (c:Challenge {id: $challenge_id})
                    MERGE (v:Candidate {value_hash: $value_hash})
                    SET v.status = $status, v.confidence = $confidence,
                        v.prefix = $prefix
                    MERGE (c)-[:HAS_CANDIDATE]->(v)
                    """,
                    challenge_id=challenge["id"],
                    value_hash=value_hash,
                    status=candidate["status"],
                    confidence=candidate["confidence"],
                    prefix=candidate["value"].split("{", 1)[0],
                )
        return {"ok": True, "challenge_id": challenge["id"], "steps": len(steps), "findings": min(len(findings), 50)}
    except Exception as exc:
        LOG.warning("Neo4j sync failed: %s", exc)
        return {"ok": False, "reason": str(exc)[:500]}
    finally:
        driver.close()


def search_graph(settings: Settings, query: str, limit: int = 10) -> dict:
    driver = _driver(settings)
    if driver is None:
        return {"ok": False, "reason": "neo4j_not_configured", "rows": []}
    try:
        with driver.session(database=settings.neo4j_database) as session:
            result = session.run(
                """
                MATCH (c:Challenge)-[r]->(n)
                WHERE toLower(c.name) CONTAINS toLower($q)
                   OR toLower(coalesce(n.value, n.status, '')) CONTAINS toLower($q)
                   OR toLower(coalesce(n.id, '')) CONTAINS toLower($q)
                RETURN c.name AS challenge, type(r) AS relation,
                       labels(n) AS labels, coalesce(n.value, n.status, n.id, '') AS value
                LIMIT $limit
                """,
                q=query,
                limit=limit,
            )
            rows = [dict(record) for record in result]
        return {"ok": True, "rows": rows}
    except Exception as exc:
        return {"ok": False, "reason": str(exc)[:500], "rows": []}
    finally:
        driver.close()


def search(
    db: Database,
    settings: Settings,
    query: str,
    *,
    category: str = "",
    limit: int = 20,
    include_graph: bool = True,
) -> dict:
    local = db.search_knowledge(query, category=category, limit=limit)
    graph: dict[str, Any] = {"ok": False, "rows": []}
    if include_graph:
        graph = search_graph(settings, query, limit=limit)
    return {
        "query": query,
        "local": local,
        "graph": graph,
        "local_count": len(local),
        "graph_count": len(graph.get("rows", [])),
    }
