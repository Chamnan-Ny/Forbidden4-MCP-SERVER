"""Validation and determinism checks for the fixed challenge benchmark."""

from __future__ import annotations

import hashlib
import importlib.util
import sys
import urllib.request
from pathlib import Path

import pytest

PROJECT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "benchmark_challenges", PROJECT / "scripts" / "benchmark_challenges.py"
)
assert SPEC and SPEC.loader
BENCH = importlib.util.module_from_spec(SPEC)
sys.modules["benchmark_challenges"] = BENCH
SPEC.loader.exec_module(BENCH)

SUITE_PATH = PROJECT / "benchmarks" / "challenges.json"


def _suite():
    return BENCH._load_suite(SUITE_PATH)


def _case(case_id: str) -> dict:
    return next(case for case in _suite()["cases"] if case["id"] == case_id)


def _hashes(built) -> dict[str, str]:
    return {
        path.name: hashlib.sha256(path.read_bytes()).hexdigest()
        for path in built.files
        if path.is_file()
    }


def test_suite_manifest_is_fixed_and_complete():
    suite = _suite()
    assert suite["cases"]
    assert len(suite["cases"]) == 18
    ids = [case["id"] for case in suite["cases"]]
    assert len(ids) == len(set(ids))
    categories = {case["category"] for case in suite["cases"]}
    assert {
        "crypto", "forensics", "stego", "web", "reverse", "pwn", "misc", "osint"
    } <= categories
    for case in suite["cases"]:
        assert case["expected_flag"].startswith("flag{")
        assert case["expected_flag"].endswith("}")
        assert case["builder"] in BENCH.BUILDERS
        assert case["_budget"]["max_techniques"] >= 1
        assert case["_budget"]["time_budget_seconds"] >= 10
        assert case.get("tier") in {"smoke", "full"}


@pytest.mark.parametrize(
    "case_id",
    [
        "classic-base64",
        "classic-xor",
        "modern-rsa-small",
        "modern-jwt-claims",
        "stego-png-lsb",
        "stego-png-text",
        "forensics-pcap-http",
        "forensics-git-history",
        "modern-cloudtrail-json",
        "misc-brainfuck",
        "misc-nested-archive",
        "reverse-python-bytecode",
        "pwn-elf-strings",
    ],
)
def test_file_builder_is_deterministic(tmp_path, case_id):
    case = _case(case_id)
    first = BENCH.BUILDERS[case["builder"]](case, tmp_path / "first")
    second = BENCH.BUILDERS[case["builder"]](case, tmp_path / "second")
    try:
        assert _hashes(first) == _hashes(second)
    finally:
        for built in (first, second):
            if built.cleanup:
                built.cleanup()


def test_sqlite_wal_builder_keeps_flag_in_sidecar(tmp_path):
    case = _case("modern-sqlite-wal")
    built = BENCH.BUILDERS[case["builder"]](case, tmp_path)
    assert built.files
    wal = next(path for path in built.files if path.name.endswith("-wal"))
    assert wal.stat().st_size > 0
    assert case["expected_flag"].encode() in wal.read_bytes()


@pytest.mark.parametrize(
    "case_id",
    ["web-scoped-recon", "web-sqli-error", "modern-graphql-schema"],
)
def test_web_builder_starts_a_scoped_local_target(tmp_path, case_id):
    case = _case(case_id)
    built = BENCH.BUILDERS[case["builder"]](case, tmp_path)
    try:
        assert built.target.startswith("http://127.0.0.1:")
        with urllib.request.urlopen(built.target + "/", timeout=5) as response:
            assert response.status == 200
    finally:
        if built.cleanup:
            built.cleanup()


def test_graphql_technique_recovers_schema_flag(tmp_path):
    from ctf_hunter_mcp.config import Settings
    from ctf_hunter_mcp.db import Database
    from ctf_hunter_mcp.techniques.base import TechniqueContext
    from ctf_hunter_mcp.techniques.web import web_graphql

    case = _case("modern-graphql-schema")
    built = BENCH.BUILDERS[case["builder"]](case, tmp_path)
    try:
        settings = Settings(
            workspace=tmp_path,
            challenges_dir=tmp_path / "challenges",
            reports_dir=tmp_path / "reports",
            knowledge_dir=tmp_path / "knowledge",
            data_dir=tmp_path / "data",
            cache_dir=tmp_path / "cache",
        )
        db = Database(settings.db_path)
        challenge = db.create_challenge(
            name="GraphQL technique test",
            description="Authorized local GraphQL target.",
            category="web",
            flag_regex=r"flag\{[^}]+\}",
            target=built.target,
            source_url="",
            platform_id="",
            hints=[],
            workspace=tmp_path,
            challenge_id="ch-graphql-test",
        )
        context = TechniqueContext(
            settings=settings,
            db=db,
            challenge=challenge,
            attachments=[],
            classification={"primary": "web", "signals": ["graphql"]},
            run_id="run-graphql-test",
            budget={"allow_network": True, "allow_execution": False},
        )
        result = web_graphql(context)
        assert any(
            item["value"] == case["expected_flag"]
            for item in result.candidates
        )
    finally:
        if built.cleanup:
            built.cleanup()
