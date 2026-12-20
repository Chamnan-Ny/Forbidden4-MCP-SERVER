"""Tests for the playbook/RAG knowledge store."""

from __future__ import annotations

from ctf_hunter_mcp.config import Settings
from ctf_hunter_mcp.playbooks import PlaybookStore, normalize_playbook


def settings(tmp_path):
    return Settings(
        workspace=tmp_path,
        challenges_dir=tmp_path / "challenges",
        reports_dir=tmp_path / "reports",
        knowledge_dir=tmp_path / "knowledge",
        data_dir=tmp_path / "data",
        cache_dir=tmp_path / "cache",
    )


def sample_playbook():
    return {
        "id": "web-jwt-test",
        "name": "JWT test playbook",
        "category": "web",
        "when": {"signals": ["jwt", "login"], "services": ["http"]},
        "steps": [
            {
                "id": "decode",
                "phase": "enumerate",
                "title": "Decode token",
                "action": "Decode the JWT.",
                "expected": "header has alg",
            }
        ],
    }


def test_normalize_and_save(tmp_path):
    store = PlaybookStore(settings(tmp_path))
    saved = store.save_playbook(sample_playbook())
    assert saved["id"] == "web-jwt-test"
    assert saved["steps"][0]["id"] == "decode"
    loaded = store.get_playbook("web-jwt-test")
    assert loaded is not None
    assert loaded["name"] == "JWT test playbook"


def test_search_and_outcome(tmp_path):
    store = PlaybookStore(settings(tmp_path))
    store.save_playbook(sample_playbook())
    results = store.search("jwt login", limit=5)
    assert any(item["title"] == "JWT test playbook" for item in results)
    outcome = store.record_outcome("web-jwt-test", step_id="decode", status="success")
    assert outcome["success_count"] == 1
    assert store.get_playbook("web-jwt-test")["success_count"] == 1


def test_writeup_chunks(tmp_path):
    store = PlaybookStore(settings(tmp_path))
    path = tmp_path / "machine.md"
    path.write_text("# Machine\n\n## Recon\nHTTP and SSH.\n\n## Foothold\nSSRF.\n", encoding="utf-8")
    chunks = store.ingest_writeup(path)
    assert len(chunks) >= 2
    results = store.search("ssrf")
    assert results


def test_redact_flags():
    from ctf_hunter_mcp.playbooks import redact_flags

    text = "user.txt: 0123456789abcdef0123456789abcdef\nTHM{example_flag}\nnormal hash 0123456789abcdef0123456789abcdef"
    out = redact_flags(text)
    assert "<REDACTED_HASH>" in out
    assert "<REDACTED_FLAG>" in out
    assert "THM{example_flag}" not in out


def test_retrieve_uses_findings_for_replanning(tmp_path):
    from ctf_hunter_mcp.playbooks import retrieve_for_challenge

    store = PlaybookStore(settings(tmp_path))
    store.save_playbook(
        {
            "name": "Nginx upload bypass",
            "category": "web",
            "description": "Inspect nginx upload handling and alternate extensions.",
            "steps": [
                {
                    "phase": "analysis",
                    "action": "Review the nginx upload response.",
                }
            ],
        }
    )
    result = retrieve_for_challenge(
        settings(tmp_path),
        {
            "name": "Resumed web challenge",
            "description": "A web challenge",
            "category": "web",
        },
        {"primary_category": "web", "signals": ["http"]},
        findings=[
            {"kind": "http_header", "value": "server nginx upload bypass"},
        ],
        limit=3,
    )
    assert result["count"] >= 1
    assert any("Nginx upload" in item["title"] for item in result["playbooks"])


def test_retrieve_prefers_playbook(tmp_path):
    from ctf_hunter_mcp.playbooks import retrieve_for_challenge

    store = PlaybookStore(settings(tmp_path))
    store.save_playbook(sample_playbook())
    path = tmp_path / "machine.md"
    path.write_text("## Recon\nJWT login web app.\n", encoding="utf-8")
    store.ingest_writeup(path, category="web")
    result = retrieve_for_challenge(
        settings(tmp_path),
        {"name": "JWT login", "description": "JWT login web app", "category": "web"},
        {"primary_category": "web", "signals": ["jwt"]},
        attachments=[{"name": "app.zip"}],
        limit=3,
    )
    assert result["count"] >= 1
    assert result["playbooks"][0]["kind"] == "playbook"


def test_technique_metadata_is_stable_across_updates(tmp_path):
    store = PlaybookStore(settings(tmp_path))
    saved = store.save_playbook(sample_playbook())
    technique_id = saved["technique_id"]
    created_at = saved["created_at"]
    assert technique_id.startswith("TECH-")
    assert saved["validation_status"] == "unverified"
    assert saved["phases"] == saved["steps"]
    updated = store.save_playbook(
        {
            **saved,
            "description": "Updated description",
            "source": {"repository": "example/repo", "license": "MIT"},
        }
    )
    assert updated["technique_id"] == technique_id
    assert updated["created_at"] == created_at
    assert updated["source_urls"] == []
    assert updated["source_repository"] == "example/repo"


def test_near_duplicate_merge_keeps_identity_and_sources(tmp_path):
    store = PlaybookStore(settings(tmp_path))
    base = store.save_playbook(
        {
            "id": "rsa-common-modulus",
            "name": "RSA common modulus attack",
            "category": "crypto",
            "subcategory": "rsa",
            "description": (
                "Recover the plaintext when two RSA moduli share a common prime. "
                "Compute the greatest common divisor of the moduli and derive the private exponents."
            ),
            "source": {
                "repository": "example/repo-a",
                "url": "https://github.com/example/repo-a",
            },
            "steps": [
                {
                    "phase": "analysis",
                    "title": "Compute shared factor",
                    "action": "Compute the GCD of both RSA moduli.",
                    "command": "python3 -c 'from math import gcd; print(gcd(n1,n2))'",
                    "precondition": "Two RSA moduli and ciphertexts",
                },
                {
                    "phase": "exploitation",
                    "title": "Derive private exponent",
                    "action": "Recover phi and decrypt the ciphertext.",
                    "code": "d = pow(e, -1, phi)",
                },
            ],
        }
    )
    incoming = {
        "id": "shared-prime-rsa",
        "name": "Shared prime RSA recovery",
        "category": "crypto",
        "subcategory": "rsa",
        "description": (
            "Recover plaintext when RSA moduli share a common prime. Compute the "
            "greatest common divisor of the two moduli and derive private exponents."
        ),
        "source": {
            "repository": "example/repo-b",
            "url": "https://github.com/example/repo-b",
        },
        "steps": [
            {
                "phase": "analysis",
                "title": "Compute shared factor",
                "action": "Compute the GCD of both RSA moduli.",
                "command": "python3 -c 'from math import gcd; print(gcd(n1,n2))'",
                "precondition": "Two RSA moduli and ciphertexts",
            },
            {
                "phase": "exploitation",
                "title": "Decrypt with recovered key",
                "action": "Use the recovered factors to build the private key.",
                "code": "d = pow(e, -1, phi)",
            },
        ],
    }
    near = store.find_near_duplicate(incoming)
    assert near is not None
    assert near["id"] == base["id"]
    merged = store.merge_playbook(
        near, incoming, source_url="https://github.com/example/repo-b"
    )
    result = merged["playbook"]
    assert result["id"] == base["id"]
    assert result["technique_id"] == base["technique_id"]
    assert "https://github.com/example/repo-a" in result["source_urls"]
    assert "https://github.com/example/repo-b" in result["source_urls"]


def test_verified_merge_queues_changes_without_overwriting_steps(tmp_path):
    from ctf_hunter_mcp.playbooks import merge_playbook_data

    existing = normalize_playbook(
        {
            "id": "validated",
            "name": "Validated technique",
            "category": "crypto",
            "validation_status": "verified",
            "verification": {
                "status": "verified",
                "tested": True,
                "notes": "Reproduced in the lab.",
                "evidence": "Exit code 0 and expected output.",
            },
            "source": {"repository": "example/repo-a"},
            "steps": [{"phase": "analysis", "action": "Run the validated step."}],
        }
    )
    incoming = {
        "id": "new-source",
        "name": "Same technique",
        "category": "crypto",
        "source": {"repository": "example/repo-b"},
        "steps": [
            {"phase": "analysis", "action": "Run the validated step."},
            {"phase": "exploitation", "action": "Run a new unverified step."},
        ],
    }
    merged = merge_playbook_data(
        existing, incoming, source_url="https://github.com/example/repo-b"
    )
    assert merged["validation_status"] == "verified"
    assert len(merged["steps"]) == 1
    assert merged["pending_review"]
    assert merged["pending_review"][0]["added_steps"] == 1


def test_playbook_version_history_and_restore(tmp_path):
    store = PlaybookStore(settings(tmp_path))
    saved = store.save_playbook(sample_playbook())
    original_name = saved["name"]
    store.save_playbook({**saved, "name": "JWT test playbook v2"})
    versions = store.list_playbook_versions(saved["id"])
    assert versions
    restored = store.restore_playbook_version(
        saved["id"], versions[0]["version"], confirm=True
    )
    assert restored["playbook"]["name"] in {original_name, "JWT test playbook v2"}
    assert store.list_playbook_versions(saved["id"])


def test_pending_review_can_be_listed_and_applied(tmp_path):
    store = PlaybookStore(settings(tmp_path))
    existing = store.save_playbook(
        {
            "id": "review-test",
            "name": "Review test",
            "category": "crypto",
            "validation_status": "verified",
            "verification": {
                "status": "verified",
                "tested": True,
                "notes": "Independent reproduction.",
                "evidence": "Exit 0.",
            },
            "source": {"repository": "example/a", "url": "https://github.com/example/a"},
            "steps": [{"phase": "analysis", "action": "Run the validated step."}],
        }
    )
    incoming = {
        "id": "incoming",
        "name": "Review test",
        "category": "crypto",
        "source": {"repository": "example/b", "url": "https://github.com/example/b"},
        "steps": [
            {"phase": "analysis", "action": "Run the validated step."},
            {"phase": "exploitation", "action": "Run the newly reported step."},
        ],
    }
    store.merge_playbook(existing, incoming, source_url="https://github.com/example/b")
    reviews = store.list_pending_reviews()
    assert reviews
    assert reviews[0]["pending"][0]["incoming_steps"]
    result = store.resolve_pending_review("review-test", action="apply", notes="Reviewed.")
    assert result["remaining"] == 0
    updated = store.get_playbook("review-test")
    assert len(updated["steps"]) == 2
    assert updated["validation_status"] == "verified"
    assert "https://github.com/example/b" in updated["source_urls"]


def test_hybrid_search_prefers_relevant_title(tmp_path):
    store = PlaybookStore(settings(tmp_path))
    store.save_playbook(
        {
            "id": "jwt-login",
            "name": "JWT login bypass",
            "category": "web",
            "description": "JWT authentication bypass using an alg=none token.",
            "steps": [{"phase": "analysis", "action": "Inspect the JWT algorithm."}],
        }
    )
    store.save_playbook(
        {
            "id": "sql-login",
            "name": "SQL injection login bypass",
            "category": "web",
            "description": "SQL injection in a login form.",
            "steps": [{"phase": "analysis", "action": "Test the login parameter."}],
        }
    )
    results = store.search("jwt login", limit=2)
    assert results
    assert results[0]["title"] == "JWT login bypass"
    assert results[0]["relevance_score"] > 0


def test_multi_query_search_deduplicates_and_explains(tmp_path):
    store = PlaybookStore(settings(tmp_path))
    store.save_playbook(
        {
            "id": "ssrf-internal",
            "name": "SSRF internal metadata access",
            "category": "web",
            "description": "Server-side request forgery reaching an internal metadata endpoint.",
            "steps": [{"phase": "analysis", "action": "Test URL fetch parameters."}],
        }
    )
    store.save_playbook(
        {
            "id": "lfi-log",
            "name": "LFI log poisoning",
            "category": "web",
            "description": "Local file inclusion chained with log poisoning.",
            "steps": [{"phase": "analysis", "action": "Read a log file through LFI."}],
        }
    )
    results = store.search_multi(
        "server side request forgery internal metadata",
        category="web",
        limit=5,
        variants=["SSRF cloud metadata", "internal service discovery"],
    )
    ids = [item["doc_id"] for item in results]
    assert len(ids) == len(set(ids))
    assert results[0]["title"] == "SSRF internal metadata access"
    assert results[0]["matched_queries"]
    assert results[0]["match_explanation"]


def test_attempt_feedback_separates_challenge_success_from_validation(tmp_path):
    store = PlaybookStore(settings(tmp_path))
    store.save_playbook(sample_playbook())
    store.record_attempt(
        challenge_id="ch-1",
        technique_id="TECH-AAAA",
        status="ok",
        success=True,
        category="web",
        duration_ms=1200,
        evidence="Produced a useful response.",
    )
    store.record_attempt(
        challenge_id="ch-2",
        technique_id="TECH-AAAA",
        status="failed",
        success=False,
        category="web",
        duration_ms=800,
        evidence="No response.",
    )
    stats = store.attempt_stats("TECH-AAAA")
    assert stats[0]["attempts"] == 2
    assert stats[0]["successes"] == 1
    assert stats[0]["verified_solves"] == 0
    marked = store.mark_attempts_verified("ch-1", verified=True)
    assert marked == 1
    assert store.attempt_stats("TECH-AAAA")[0]["verified_solves"] == 1


def test_technique_relations_are_queryable_and_rebuildable(tmp_path):
    store = PlaybookStore(settings(tmp_path))
    first = store.save_playbook(
        {
            "id": "sqli",
            "name": "SQL injection authentication bypass",
            "category": "web",
            "description": "SQL injection in a login form enables authentication bypass.",
            "steps": [{"phase": "analysis", "action": "Test the login parameter."}],
        }
    )
    second = store.save_playbook(
        {
            "id": "auth-bypass",
            "name": "Authentication bypass follow-up",
            "category": "web",
            "description": "Use a login bypass to reach the administrative panel.",
            "steps": [{"phase": "exploitation", "action": "Access the admin panel."}],
        }
    )
    linked = store.link_technique_relation(
        first["id"], second["id"], relation="follow_up", reason="login bypass leads to admin"
    )
    assert linked["ok"]
    manual = store.link_technique_relation(
        second["id"], first["id"], relation="related", reason="manual pairing"
    )
    assert manual["ok"]
    related = store.related_playbooks(first["id"])
    assert any(item["id"] == second["id"] for item in related)
    rebuilt = store.rebuild_relations()
    assert rebuilt["ok"]
    assert rebuilt["relations_inserted"] >= 0
    with store._connect() as conn:
        manual_row = conn.execute(
            "SELECT automatic FROM technique_relations "
            "WHERE source_playbook = ? AND target_playbook = ? "
            "AND relation = 'related' AND reason = 'manual pairing'",
            (second["id"], first["id"]),
        ).fetchone()
    assert manual_row is not None
    assert manual_row["automatic"] == 0


def test_attempt_and_outcome_notes_redact_secrets_and_flags(tmp_path):
    store = PlaybookStore(settings(tmp_path))
    store.save_playbook(sample_playbook())
    secret = "password=hunter2supersecret FLAG{demo_flag_value}"
    store.record_attempt(
        challenge_id="ch-redact",
        technique_id="TECH-AAAA",
        status="ok",
        success=True,
        evidence=secret,
    )
    store.record_outcome(sample_playbook()["id"], status="success", notes=secret)
    with store._connect() as conn:
        attempt = conn.execute("SELECT evidence FROM attempt_feedback").fetchone()["evidence"]
        outcome = conn.execute("SELECT notes FROM outcomes").fetchone()["notes"]
    for value in (attempt, outcome):
        assert "hunter2supersecret" not in value
        assert "demo_flag_value" not in value
        assert "REDACTED" in value


def test_v1_playbook_gets_v2_defaults_without_rewriting():
    from ctf_hunter_mcp.playbooks import normalize_playbook

    normalized = normalize_playbook(sample_playbook())
    assert normalized["schema_version"] == "1.0"
    assert normalized["record_scope"] == "challenge"
    assert normalized["search_visibility"] == "evidence"
    assert normalized["required_evidence"] == []
    assert normalized["estimated_time"] == {
        "min_minutes": 0,
        "max_minutes": 0,
        "notes": "",
    }
    assert normalized["steps"][0]["order"] == 1
    assert normalized["steps"][0]["commands"] == []
    assert normalized["steps"][0]["failure_alternatives"] == []


def test_v2_rich_fields_round_trip(tmp_path):
    store = PlaybookStore(settings(tmp_path))
    payload = {
        "schema_version": "2.0",
        "id": "v2-rich",
        "name": "Rich v2 technique",
        "category": "pwn",
        "subcategory": "heap",
        "playbook_type": "technique",
        "record_scope": "technique",
        "search_visibility": "technique",
        "difficulty": "hard",
        "difficulty_rationale": "requires allocator knowledge",
        "estimated_time": {"min_minutes": 20, "max_minutes": 45, "notes": "local lab"},
        "when": {"signals": ["tcache"], "not_for": ["no heap primitive"]},
        "required_evidence": [
            {"kind": "artifact", "description": "binary and libc", "required": True}
        ],
        "prerequisite_checks": [
            {"kind": "tool", "description": "pwntools", "command": "python3 -c 'import pwn'"}
        ],
        "tool_details": [{"name": "pwntools", "version": ">=4", "required": True}],
        "expected_results": {"success_criteria": ["shell"], "artifacts": ["leak"]},
        "failure_modes": [{"symptom": "no leak", "alternative": "try unsorted bin"}],
        "aliases": ["tcache poisoning"],
        "related_techniques": ["TECH-AAAAAAAAAAAAAAAA"],
        "steps": [
            {
                "order": 1,
                "phase": "analysis",
                "title": "Leak heap",
                "action": "Leak a heap pointer.",
                "commands": [{"shell": "python3 solve.py", "expected": "0x..."}],
                "expected": "heap address",
                "evidence": "leaked pointer",
                "fallback": "try stdout leak",
                "failure_alternatives": ["unsorted bin leak"],
                "timeout_seconds": 30,
            }
        ],
    }
    saved = store.save_playbook(payload)
    assert saved["schema_version"] == "2.0"
    assert saved["required_evidence"][0]["description"] == "binary and libc"
    assert saved["prerequisite_checks"][0]["command"].startswith("python3")
    assert saved["tool_details"][0]["name"] == "pwntools"
    assert saved["expected_results"]["success_criteria"] == ["shell"]
    assert saved["failure_modes"][0]["alternative"] == "try unsorted bin"
    assert saved["estimated_time"]["max_minutes"] == 45
    assert saved["steps"][0]["commands"][0]["shell"] == "python3 solve.py"
    loaded = store.get_playbook("v2-rich")
    assert loaded is not None
    assert loaded["aliases"] == ["tcache poisoning"]
    assert loaded["steps"][0]["order"] == 1


def test_secret_detection_queues_review_without_rewriting():
    from ctf_hunter_mcp.playbooks import normalize_playbook

    payload = {
        "id": "secret-technique",
        "name": "Technique with a leaked value",
        "category": "crypto",
        "playbook_type": "technique",
        "description": "Use the key FLAG{demo_secret_value} to decrypt the file.",
        "steps": [{"phase": "analysis", "action": "Inspect the key."}],
    }
    normalized = normalize_playbook(payload)
    assert normalized["secrets_policy"]["contains_live_secrets"] is False
    assert "possible_secret" in normalized["quality_flags"]
    assert "FLAG{demo_secret_value}" in normalized["description"]
    reviews = normalized["pending_review"]
    assert any(item.get("kind") == "secret_redaction" for item in reviews)
    assert "description" in next(
        item for item in reviews if item.get("kind") == "secret_redaction"
    )["fields"]


def test_challenge_context_is_not_indexed():
    from ctf_hunter_mcp.playbooks import normalize_playbook, playbook_text

    payload = {
        "id": "challenge-secret",
        "name": "Challenge with secret",
        "category": "forensics",
        "playbook_type": "challenge",
        "record_scope": "challenge",
        "description": "A challenge record.",
        "challenge_context": {
            "event": "DemoCTF",
            "sensitive_values": ["FLAG{demo_challenge_secret}"],
        },
        "steps": [{"phase": "analysis", "action": "Inspect the artifact."}],
    }
    normalized = normalize_playbook(payload)
    text = playbook_text(normalized)
    assert "FLAG{demo_challenge_secret}" not in text
    assert normalized["secrets_policy"]["contains_live_secrets"] is True
    assert "challenge_secret_present" in normalized["quality_flags"]


def test_duplicate_step_orders_are_normalized():
    from ctf_hunter_mcp.playbooks import normalize_playbook

    payload = {
        "id": "order-test",
        "name": "Order test",
        "steps": [
            {"order": 1, "phase": "analysis", "action": "first"},
            {"order": 1, "phase": "analysis", "action": "second"},
        ],
    }
    normalized = normalize_playbook(payload)
    assert [step["order"] for step in normalized["steps"]] == [1, 2]


def test_verified_merge_queues_schema_upgrade():
    from ctf_hunter_mcp.playbooks import merge_playbook_data, normalize_playbook

    existing = normalize_playbook(
        {
            "id": "verified-v1",
            "name": "Verified v1",
            "category": "crypto",
            "validation_status": "verified",
            "verification": {"status": "verified", "tested": True},
            "steps": [{"phase": "analysis", "action": "Keep this step."}],
        }
    )
    incoming = {
        "schema_version": "2.0",
        "id": "verified-v1",
        "name": "Verified v1",
        "category": "crypto",
        "required_evidence": [
            {"kind": "artifact", "description": "ciphertext sample"}
        ],
        "estimated_time": {"min_minutes": 5, "max_minutes": 10},
        "steps": [{"phase": "analysis", "action": "New step."}],
    }
    merged = merge_playbook_data(existing, incoming)
    assert merged["validation_status"] == "verified"
    assert merged["steps"][0]["action"] == "Keep this step."
    assert any(
        item.get("kind") == "schema_upgrade"
        for item in merged.get("pending_review", [])
    )


def test_writeup_doc_ids_unique_for_same_basename(tmp_path):
    store = PlaybookStore(settings(tmp_path))
    first = tmp_path / "bandit" / "level01.md"
    second = tmp_path / "natas" / "level01.md"
    first.parent.mkdir(parents=True)
    second.parent.mkdir(parents=True)
    first.write_text("# Bandit level 1\n\nalpha\n", encoding="utf-8")
    second.write_text("# Natas level 1\n\nbeta\n", encoding="utf-8")

    first_saved = store.ingest_writeup(first)
    second_saved = store.ingest_writeup(second)

    assert {item["doc_id"] for item in first_saved}.isdisjoint(
        {item["doc_id"] for item in second_saved}
    )
    sources = {
        document["source"]
        for document in store.list_documents(kind="writeup", limit=20)
    }
    assert str(first.resolve()) in sources
    assert str(second.resolve()) in sources


def test_prune_missing_dry_run_keeps_documents(tmp_path):
    store = PlaybookStore(settings(tmp_path))
    path = tmp_path / "knowledge" / "playbooks" / "temp-prune.json"
    path.parent.mkdir(parents=True)
    store.save_playbook(sample_playbook(), path=path)
    assert path.is_file()
    path.unlink()

    assert store.prune_missing(dry_run=True) >= 1
    assert store.get_playbook("web-jwt-test") is not None

    assert store.prune_missing() >= 1
    assert store.get_playbook("web-jwt-test") is None
