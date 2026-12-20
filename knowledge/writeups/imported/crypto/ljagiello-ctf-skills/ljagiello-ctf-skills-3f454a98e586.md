# Contributing to ctf-skills

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-659FD5DD471521E0`
> Repository: ljagiello/ctf-skills
> Original path: CONTRIBUTING.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/CONTRIBUTING.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Python 3.12+ Node.js (for markdownlint) pre-commit

## Concept

Python 3.12+ Node.js (for markdownlint) pre-commit

## Objective

Reproduce the documented solution for Contributing to ctf-skills and recover the flag.

## Prerequisites

- Python 3.12+ Node.js (for markdownlint) pre-commit Install: pip install pre-commit; pip install pytest

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Thanks for helping expand the CTF skills collection. This guide covers how to set up your environment, add techniques, create new skill categories, and get your PR merged.

## Tools

python, file, sage

## Phases

### analysis: Install pre-commit hooks

This installs hooks that run automatically on every commit: trailing-whitespace and end-of-file-fixer — basic formatting check-yaml — validates YAML files check-added-large-files — prevents accidental binary commits ruff — Python linter and formatter (for files in scripts/) shellcheck — static analysis for shell scripts markdownlint-cli2 — Markdown linter (all .md files)

```bash
pip install pre-commit
pre-commit install
```

### analysis: Technique Name (Optional CTF/Year Attribution)

Brief description of when and why to use this technique. Key insight: One or two sentences explaining the core idea. Conventions: Start each technique with an h2 (##) heading Include working code examples in fenced code blocks with a language tag Use placeholder hostnames (example.com, attacker.com) — never real infrastructure Attribute the source CTF/competition in the heading when known Keep explanations concise — this is a quick reference, not a tutorial

Documented artifact:
# Working payload or code example
# Use realistic but safe placeholder targets (example.com, attacker.com)

### analysis: Creating a New Skill Category

A new skill category is a directory at the repo root containing at minimum a SKILL.md file. The SKILL.md must have YAML frontmatter with these required fields: Frontmatter rules enforced by tests:

Documented artifact:
---
name: ctf-newcategory
description: >-
  Provides [category] techniques for CTF challenges. Use when [trigger conditions].
license: MIT
compatibility: Requires filesystem-based agent (Claude Code or similar) with bash, Python 3, and internet access for tool installation.
allowed-tools: Bash Read Write Edit Glob Grep Task WebFetch WebSearch
metadata:
  user-invocable: "false"
---

### analysis: Running Tests Locally

Run tests with the project's Python (CI uses 3.14). Local scratch (one-off experiments, ad-hoc scripts) should not be committed. Keep the tree clean of .venv//venv/ and stray debug files.

```bash
# Run all tests
python -m pytest tests/ -v

# Run just the frontmatter validation
python -m pytest tests/test_skill_frontmatter.py -v

# Crypto snippet vectors (pure-Python, Sage fallbacks collapsed)
python -m pytest tests/test_crypto_snippets.py -v

# Verify all ctf-crypto python code blocks compile / syntax-check
python scripts/verify_crypto_examples.py

# Run the security auditor on a specific skill
python3 scripts/skill_security_auditor.py ctf-web --strict --json
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `CONTRIBUTING.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/CONTRIBUTING.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
