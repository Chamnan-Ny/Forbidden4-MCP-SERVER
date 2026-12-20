"""Tests for public write-up and technique ingestion."""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

import pytest

from ctf_hunter_mcp.config import Settings
from ctf_hunter_mcp.ingestion import (
    extract_technique_playbooks,
    extract_writeup,
    ingest_repository,
    repo_info,
    sanitize_text,
    static_validate_playbook,
    validate_playbook,
)
from ctf_hunter_mcp.playbooks import PlaybookError, PlaybookStore, normalize_playbook


def settings(tmp_path):
    return Settings(
        workspace=tmp_path,
        challenges_dir=tmp_path / "challenges",
        reports_dir=tmp_path / "reports",
        knowledge_dir=tmp_path / "knowledge",
        data_dir=tmp_path / "data",
        cache_dir=tmp_path / "cache",
    )


def make_repo(tmp_path):
    root = tmp_path / "repo"
    (root / "web" / "upload").mkdir(parents=True)
    (root / "crypto").mkdir()
    (root / "ctf-crypto").mkdir()
    (root / "LICENSE").write_text(
        "MIT License\n\nPermission is hereby granted, free of charge, to any person obtaining a copy.\n",
        encoding="utf-8",
    )
    (root / "README.md").write_text("# Awesome resources\n\n- [link](https://example.com)\n", encoding="utf-8")
    (root / "web" / "upload" / "README.md").write_text(
        """# Upload Lab

![Platform](https://img.shields.io/badge/Platform-TryHackMe-red)

## Description

A PHP upload form accepts alternate extensions.

## Recon

```bash
nmap -sV 10.10.10.10
```

The output shows:

```
80/tcp open  http    Apache httpd 2.4.41
```

## Exploitation

Upload `shell.php5` and trigger it:

```bash
curl 'http://10.10.10.10/uploads/shell.php5'
```

The response shows a shell. The flag is `FLAG{do_not_store_this}`.

## Lessons Learned

- Alternate PHP extensions often bypass a blacklist.
""",
        encoding="utf-8",
    )
    (root / "crypto" / "rsa.md").write_text(
        """# Small RSA

Category: Cryptography

## Description

A small public exponent leaves the message unreduced.

## Solution

```python
from Crypto.Util.number import long_to_bytes
print(long_to_bytes(pow(c, d, n)))
```
""",
        encoding="utf-8",
    )
    (root / "ctf-crypto" / "handbook.md").write_text(
        """# CTF Crypto - RSA Attacks

## Small Public Exponent

**Pattern:** Small `e` (typically 3) with a small message. Take the integer
eth root when `m^e < n`.

```python
import gmpy2
m, exact = gmpy2.iroot(c, 3)
```

**When it fails:** If the message is padded, the simple root is destroyed.
""",
        encoding="utf-8",
    )
    subprocess.run(["git", "init", "-q"], cwd=root, check=True)
    subprocess.run(["git", "config", "user.email", "test@example.com"], cwd=root, check=True)
    subprocess.run(["git", "config", "user.name", "Test"], cwd=root, check=True)
    subprocess.run(["git", "add", "-A"], cwd=root, check=True)
    subprocess.run(["git", "commit", "-qm", "fixture"], cwd=root, check=True)
    subprocess.run(
        ["git", "remote", "add", "origin", "https://github.com/example/writeups.git"],
        cwd=root,
        check=True,
    )
    return root


def test_normalize_external_phases(tmp_path):
    playbook = normalize_playbook(
        {
            "name": "SQL injection test",
            "category": "web_exploitation",
            "subcategory": "sql_injection",
            "source": {"repository": "example/repo", "url": "https://github.com/example/repo"},
            "verification": {"status": "imported", "tested": False},
            "phases": [
                {
                    "phase": "enumeration",
                    "action": "Inspect the parameter",
                    "command": "curl {target_url}",
                    "purpose": "Review the response",
                    "expect": "A database error",
                }
            ],
        }
    )
    assert playbook["category"] == "web"
    assert playbook["schema_category"] == "web_exploitation"
    assert playbook["steps"][0]["expected"] == "A database error"
    assert playbook["source"]["repository"] == "example/repo"


def test_extract_writeup_redacts_flags_and_grounds_source(tmp_path):
    root = make_repo(tmp_path)
    playbook = extract_writeup(root / "web" / "upload" / "README.md", repo_info(root))
    assert playbook["name"] == "Upload Lab"
    assert playbook["category"] == "web_exploitation"
    assert playbook["subcategory"] == "file_upload"
    assert playbook["platform"] == "TryHackMe"
    assert any("curl" in step["command"] for step in playbook["phases"])
    serialized = json.dumps(playbook)
    assert "FLAG{do_not_store_this}" not in serialized
    assert "<REDACTED_FLAG>" in serialized
    assert "10.10.10.10" not in serialized
    assert playbook["source"]["license"] == "MIT"
    assert playbook["source"]["repository"] == "example/writeups"
    assert playbook["technique_id"].startswith("TECH-")
    assert playbook["validation_status"] == "unverified"
    assert playbook["source_urls"]
    assert playbook["phases"]
    report = validate_playbook(playbook)
    assert report["ok"], report


def test_extract_technique_sections(tmp_path):
    root = make_repo(tmp_path)
    playbooks = extract_technique_playbooks(root / "ctf-crypto" / "handbook.md", repo_info(root))
    assert len(playbooks) == 1
    playbook = playbooks[0]
    assert playbook["playbook_type"] == "technique"
    assert playbook["category"] == "crypto"
    assert playbook["subcategory"] == "rsa"
    assert playbook["phases"][0]["phase"] == "analysis"
    assert playbook["phases"][1]["code"]
    assert validate_playbook(playbook)["ok"]


def test_digit_prefixed_flag_is_redacted():
    from ctf_hunter_mcp.ingestion import sanitize_text

    text = "The recovered value is 404CTF{RAID_should_not_be_stored}."
    cleaned = sanitize_text(text)
    assert "404CTF{RAID_should_not_be_stored}" not in cleaned
    assert "<REDACTED_FLAG>" in cleaned


def test_validate_rejects_bad_category_and_unredacted_flag():
    report = validate_playbook(
        {
            "name": "Bad",
            "category": "not_a_category",
            "description": "Bad test",
            "source": {"repository": "example/repo"},
            "phases": [
                {
                    "phase": "exploitation",
                    "action": "Run",
                    "command": "echo FLAG{this_is_real}",
                }
            ],
        }
    )
    assert not report["ok"]
    assert any("category" in error for error in report["errors"])
    assert any("flag" in error for error in report["errors"])


def test_ingest_repository_checkpoint_and_dedupe(tmp_path):
    root = make_repo(tmp_path)
    store = PlaybookStore(settings(tmp_path))
    first = ingest_repository(store, root, mode="auto")
    assert first["imported"] >= 3
    assert first["techniques_created"] >= 3
    assert first["writeups"] >= 3
    assert first["by_category"].get("web_exploitation", 0) >= 1
    assert first["validation_results"].get("unverified", 0) >= 3
    assert first["writeups_processed"] >= 3
    with store._connect() as conn:
        assert conn.execute("SELECT COUNT(*) FROM technique_index").fetchone()[0] >= 3
    assert store.search("PHP upload form", category="web", kind="playbook")
    assert list((tmp_path / "knowledge" / "writeups" / "imported").rglob("*.md"))
    assert store.search("Upload Lab", category="web", kind="writeup")
    second = ingest_repository(store, root, mode="auto")
    assert second["cached"] >= 3
    assert second["imported"] == 0


def test_ingest_dry_run_does_not_write(tmp_path):
    root = make_repo(tmp_path)
    store = PlaybookStore(settings(tmp_path))
    report = ingest_repository(store, root, mode="auto", dry_run=True, limit=2)
    assert report["previewed"] == 2
    assert report["imported"] == 0
    assert not store.list_playbooks(limit=10)
    checkpoint_dir = tmp_path / "data" / "ingestion" / "checkpoints"
    assert not list(checkpoint_dir.glob("*.json"))


def test_update_verification_requires_reproduction(tmp_path):
    store = PlaybookStore(settings(tmp_path))
    store.save_playbook(
        {
            "name": "Verification test",
            "category": "miscellaneous",
            "source": {"repository": "example/repo", "url": "https://github.com/example/repo"},
            "steps": [{"phase": "analysis", "action": "Inspect the artifact."}],
        }
    )
    with pytest.raises(PlaybookError):
        store.update_verification("verification-test", "verified")
    result = store.update_verification(
        "verification-test",
        "tested",
        tested=True,
        notes="Ran the technique in the isolated lab.",
    )
    assert result["verification"]["status"] == "tested"
    result = store.update_verification(
        "verification-test",
        "verified",
        tested=True,
        evidence="Lab run exit code 0 and flag format matched.",
    )
    assert result["verification"]["status"] == "verified"


def test_sanitize_is_idempotent_and_keeps_markers():
    text = "The flag is FLAG{do_not_store_this} and the host is 10.10.10.10."
    first = sanitize_text(text)
    second = sanitize_text(first)
    assert "FLAG{do_not_store_this}" not in second
    assert "<REDACTED_FLAG>" in second
    assert second.count("<REDACTED_FLAG>") == 1


def test_static_validation_parses_without_executing():
    playbook = {
        "name": "Static check",
        "category": "miscellaneous",
        "source": {"repository": "example/repo"},
        "steps": [
            {
                "phase": "analysis",
                "action": "Run the snippet.",
                "code": "raise SystemExit('must not execute')",
                "language": "python",
            },
            {
                "phase": "exploitation",
                "action": "Broken snippet.",
                "code": "def broken(:\n    pass",
                "language": "python",
            },
            {
                "phase": "verification",
                "action": "Check the host.",
                "command": "echo ok",
                "language": "bash",
            },
        ],
    }
    result = static_validate_playbook(playbook)
    assert result["method"] == "static_parse_only"
    assert result["checked"] == 3
    assert result["passed"] == 2
    assert result["failed"] == 1
    assert len(result["failures"]) == 1


def test_validate_ignores_flag_fragments_split_across_fields():
    report = validate_playbook(
        {
            "name": "Split flag",
            "category": "forensics",
            "description": "A technique that recovers two separately drawn flag halves.",
            "source": {
                "repository": "example/repo",
                "url": "https://github.com/example/repo",
                "license": "MIT",
            },
            "phases": [
                {"phase": "analysis", "action": "Observe the first half.", "expected": "PREFIX{first_half"},
                {"phase": "exploitation", "action": "Observe the second half.", "expected": "second_half}"},
            ],
        }
    )
    assert report["ok"], report


def test_generic_heading_falls_back_to_filename(tmp_path):
    root = tmp_path / "repo"
    (root / "crypto").mkdir(parents=True)
    (root / "crypto" / "common-modulus.md").write_text(
        """# CTF Challenge Writeup

## Analysis

The challenge uses an RSA common modulus mistake.

## Exploitation

```python
from math import gcd
```
""",
        encoding="utf-8",
    )
    playbook = extract_writeup(
        root / "crypto" / "common-modulus.md",
        repo_info(root),
        relative=Path("crypto/common-modulus.md"),
    )
    assert playbook["name"] == "common modulus"


def test_placeholder_flag_format_is_allowed():
    report = validate_playbook(
        {
            "name": "Placeholder flag",
            "category": "miscellaneous",
            "description": "A technique template with a documented placeholder.",
            "source": {
                "repository": "example/repo",
                "url": "https://github.com/example/repo",
                "license": "MIT",
            },
            "flag_method": {"format": "PREFIX{token_one_token_two}"},
            "phases": [{"phase": "analysis", "action": "Inspect the artifact."}],
        }
    )
    assert report["ok"], report


def test_extract_writeup_documents_prerequisites(tmp_path):
    root = tmp_path / "repo"
    (root / "crypto").mkdir(parents=True)
    (root / "crypto" / "rsa.md").write_text(
        """# RSA low exponent

## Requirements

- Python 3
- pycryptodome

```bash
pip install pycryptodome
```

## Solution

Recover the plaintext with a low public exponent.

```python
from Crypto.Util.number import long_to_bytes
print(long_to_bytes(42))
```
""",
        encoding="utf-8",
    )
    playbook = extract_writeup(
        root / "crypto" / "rsa.md",
        repo_info(root),
        relative=Path("crypto/rsa.md"),
    )
    precondition = playbook["phases"][0].get("precondition", "")
    assert "Python 3" in precondition
    assert "pip install pycryptodome" in precondition


def test_notebook_conversion_preserves_markdown_and_code(tmp_path):
    from ctf_hunter_mcp.ingestion import notebook_markdown

    notebook = {
        "metadata": {"kernelspec": {"language": "python"}},
        "cells": [
            {"cell_type": "markdown", "source": ["# Notebook Challenge\n", "\n", "Analyze the artifact.\n"]},
            {"cell_type": "code", "source": ["print('ok')\n"]},
        ],
    }
    path = tmp_path / "main.ipynb"
    path.write_text(json.dumps(notebook), encoding="utf-8")
    text = notebook_markdown(path)
    assert "# Notebook Challenge" in text
    assert "```python" in text
    assert "print('ok')" in text


def test_bom_heading_and_default_misc_category(tmp_path):
    root = tmp_path / "repo"
    (root / "notes").mkdir(parents=True)
    path = root / "notes" / "vault.md"
    path.write_text(
        "\ufeff# Vault Prompt Injection\n\n## Analysis\n\n"
        "The challenge exposes an LLM with a token oracle and policy leak.\n\n"
        "```python\nprint('analyze')\n```\n",
        encoding="utf-8",
    )
    playbook = extract_writeup(
        path, repo_info(root), relative=Path("notes/vault.md")
    )
    assert playbook["name"] == "Vault Prompt Injection"
    assert playbook["category"] == "miscellaneous"


def test_documented_script_import_and_sibling_writeup_skip(tmp_path):
    from ctf_hunter_mcp.ingestion import extract_script_playbook

    root = tmp_path / "repo"
    script_dir = root / "crypto" / "rsa"
    script_dir.mkdir(parents=True)
    script = script_dir / "solve.py"
    script.write_text(
        '"""RSA common-modulus solver.\n\n'
        'Recover the shared prime with gcd, derive both private exponents, and decrypt.\n'
        '"""\n'
        "from math import gcd\n"
        "def solve(n1, n2, e, c):\n"
        "    p = gcd(n1, n2)\n"
        "    q1, q2 = n1 // p, n2 // p\n"
        "    phi1, phi2 = (p - 1) * (q1 - 1), (p - 1) * (q2 - 1)\n"
        "    d1, d2 = pow(e, -1, phi1), pow(e, -1, phi2)\n"
        "    return pow(c, d1, n1), pow(c, d2, n2)\n"
        "print(solve(1, 2, 3, 4))\n",
        encoding="utf-8",
    )
    playbook = extract_script_playbook(
        script, repo_info(root), relative=Path("crypto/rsa/solve.py")
    )
    assert playbook["playbook_type"] == "script"
    assert playbook["category"] == "crypto"
    assert any(step.get("code") for step in playbook["phases"])

    (script_dir / "README.md").write_text(
        "# RSA writeup\n\nThe writeup already documents the solve script.\n",
        encoding="utf-8",
    )
    assert extract_script_playbook(
        script, repo_info(root), relative=Path("crypto/rsa/solve.py")
    ) == {}


def test_thin_files_are_indexed_as_writeups(tmp_path):
    root = tmp_path / "repo"
    (root / "notes").mkdir(parents=True)
    (root / "notes" / "resources.md").write_text(
        "# Resources\n\n"
        "- [One](https://example.com/1)\n"
        "- [Two](https://example.com/2)\n"
        "- [Three](https://example.com/3)\n",
        encoding="utf-8",
    )
    store = PlaybookStore(settings(tmp_path))
    first = ingest_repository(store, root)
    assert first["rejected"] == 0
    assert first["writeup_only"] == 1
    checkpoint = json.loads(Path(first["checkpoint"]).read_text())
    assert checkpoint["files"]["notes/resources.md"]["status"] == "writeup_indexed"
    second = ingest_repository(store, root)
    assert second["cached"] >= 1
    assert second["rejected"] == 0
    assert second["writeup_only"] == 0


def test_documented_c_file_import(tmp_path):
    from ctf_hunter_mcp.ingestion import extract_script_playbook

    root = tmp_path / "repo"
    target = root / "heap" / "fastbin_dup.c"
    target.parent.mkdir(parents=True)
    target.write_text(
        "/*\n"
        "Fastbin dup: double-free a fastbin chunk, then allocate it twice.\n"
        "Use this when two allocations can overlap after a double free.\n"
        "*/\n"
        "#include <stdlib.h>\n"
        "int main(void) {\n"
        "    void *a = malloc(0x20);\n"
        "    free(a); free(a);\n"
        "    void *b = malloc(0x20);\n"
        "    void *c = malloc(0x20);\n"
        "    return b == c;\n"
        "}\n",
        encoding="utf-8",
    )
    playbook = extract_script_playbook(
        target, repo_info(root), relative=Path("heap/fastbin_dup.c")
    )
    assert playbook["playbook_type"] == "script"
    assert any(step.get("language") == "c" for step in playbook["phases"])
    assert "double-free" in playbook["description"]


def test_ingest_repository_indexes_thin_writeup(tmp_path):
    root = tmp_path / "thin-repo"
    note = root / "Bandit" / "level01.md"
    note.parent.mkdir(parents=True)
    note.write_text(
        "# Bandit Level 1\n\nA short note without code or a flag.\n",
        encoding="utf-8",
    )
    store = PlaybookStore(settings(tmp_path))

    report = ingest_repository(store, root, mode="writeup", limit=0)

    assert report["rejected"] == 0
    assert report["writeup_only"] == 1
    assert report["writeup_chunks"] >= 1
    sources = {
        document["source"]
        for document in store.list_documents(kind="writeup", limit=20)
    }
    assert str(note.resolve()) in sources
