# ctf-skills

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-62FDC1EA62B5F40D`
> Repository: ljagiello/ctf-skills
> Original path: README.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Each skill's SKILL.md has a Prerequisites section listing only the tools needed for that category. Install as you go when the agent encounters a missing tool.

## Concept

Each skill's SKILL.md has a Prerequisites section listing only the tools needed for that category. Install as you go when the agent encounters a missing tool.

## Objective

Reproduce the documented solution for ctf-skills and recover the flag.

## Prerequisites

- Two setup strategies depending on your workflow:

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Pre-install (recommended before competitions)
- Pre-install (recommended before competitions) (command 2)
- Pre-install (recommended before competitions) (command 3)
- Usage

## Tools

nmap, burpsuite, python, pwntools, file, volatility, tcpdump, radare2, ltrace, strace, git, whois, fpylll

## Phases

### analysis: Pre-install (recommended before competitions)

Use the central installer entrypoint: Run a narrower mode when you only want one tool group: Preview what would be installed (skips already-present packages): Verify what's already installed: Use --force to reinstall everything regardless of what's already present. Install logs are saved to ~/.ctf-tools/. The full package lists now live in scripts/install_ctf_tools.sh. [!TIP] The pat mode shallow-clones PayloadsAllTheThings into ~/.ctf-tools/PayloadsAllTheThings and links it at ctf-web/payloads/

```bash
bash scripts/install_ctf_tools.sh all
```

### analysis: Pre-install (recommended before competitions) (command 2)

Use the central installer entrypoint: Run a narrower mode when you only want one tool group: Preview what would be installed (skips already-present packages): Verify what's already installed: Use --force to reinstall everything regardless of what's already present. Install logs are saved to ~/.ctf-tools/. The full package lists now live in scripts/install_ctf_tools.sh. [!TIP] The pat mode shallow-clones PayloadsAllTheThings into ~/.ctf-tools/PayloadsAllTheThings and links it at ctf-web/payloads/

```bash
bash scripts/install_ctf_tools.sh python
bash scripts/install_ctf_tools.sh pat
bash scripts/install_ctf_tools.sh apt
bash scripts/install_ctf_tools.sh brew
bash scripts/install_ctf_tools.sh gems
bash scripts/install_ctf_tools.sh go
bash scripts/install_ctf_tools.sh manual
```

### analysis: Pre-install (recommended before competitions) (command 3)

Use the central installer entrypoint: Run a narrower mode when you only want one tool group: Preview what would be installed (skips already-present packages): Verify what's already installed: Use --force to reinstall everything regardless of what's already present. Install logs are saved to ~/.ctf-tools/. The full package lists now live in scripts/install_ctf_tools.sh. [!TIP] The pat mode shallow-clones PayloadsAllTheThings into ~/.ctf-tools/PayloadsAllTheThings and links it at ctf-web/payloads/

```bash
bash scripts/install_ctf_tools.sh --dry-run all
```

### analysis: Usage

Skills are loaded automatically based on context. You can also invoke the orchestrator directly:

**Expected:** /solve-challenge

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `README.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
