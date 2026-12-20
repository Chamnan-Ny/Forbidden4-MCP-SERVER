---
id: challenge-latex-injection-ddfc3d
name: latex injection
description: Public write-up for latex injection.
category: pwn
triggers: [latex injection, general, unknown, latex, injection]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-4270a6219519
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# latex injection

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-4270a6219519.json` (`TECH-D014EA4D59AFDE34`)
**Source validation:** `imported`

## When to use

- latex injection
- general
- Unknown

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

```bash
# Read file
\<REDACTED_FLAG>
$\<REDACTED_FLAG>$
$$\<REDACTED_FLAG>$$

\<REDACTED_FLAG> # Read example.tex
$\<REDACTED_FLAG>$
$$\<REDACTED_FLAG>$$

\<REDACTED_FLAG>
$\<REDACTED_FLAG>$
$$\<REDACTED_FLAG>$$
```

### 2. Documented command 2

Run the documented command 2 and inspect its output.

```bash
\newwrite\outfile
$\newwrite\outfile$
$$\newwrite\outfile$$

\openout\outfile=cmd.tex
$\openout\outfile=cmd.tex$
$$\openout\outfile=cmd.tex$$

\write\<REDACTED_FLAG>
$\write\<REDACTED_FLAG>$
$$\write\<REDACTED_FLAG>$$
```

## Placeholders to review

`REDACTED_FLAG`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
