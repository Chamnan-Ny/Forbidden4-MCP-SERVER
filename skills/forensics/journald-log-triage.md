---
name: journald-log-triage
description: Triage systemd journal or exported log files for intrusion events and flags.
category: forensics
triggers: [journald, journalctl, systemd, log, timeline, intrusion]
tools: [file, journalctl, strings, grep]
artifacts: [.journal, .log, .export, .txt, .json]
requires: [attachment]
auto: true
trusted: true
priority: 76
network: false
validation: tested
source_playbook: p3-systemd-journald-forensics
version: 1.0.0
level: technique
depends_on: [forensics-category-overview, challenge-brim-f1d37e]
references: [skill:forensics-category-overview, skill:challenge-brim-f1d37e]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# Journald/log triage

Converted from `p3-systemd-journald-forensics`. Use when the artifact is a
journal export, a systemd journal file, or a collected Linux log.

## Steps

### 1. Identify the artifact

```bash
file "{attachment}"
ls -l "{attachment}"
```

### 2. Scan raw strings first

```bash
strings -a -n 4 "{attachment}" 2>/dev/null | grep -aE 'flag|ctf|secret|token|password|\{' | head -100 || true
```

### 3. Query the journal if it is a native journal file

```bash
journalctl --file "{attachment}" --no-pager -o short-iso 2>/dev/null \
  | grep -aE 'flag|ctf|secret|token|password|\{' | head -60 || true
```

### 4. Reconstruct the event window

```bash
journalctl --file "{attachment}" --no-pager -o short-iso 2>/dev/null \
  | tail -200
```

## Expected

A log event, unit message, or exported record contains the flag or the clue
that leads to it.

## Failure modes

- Not a native journal: use `strings`, `jq`, or the exported text/JSON.
- Journal is rotated: collect all `system@*.journal` and `user-*.journal` files.
- Binary fields: decode with `journalctl -o json` and inspect `MESSAGE`.
