---
id: challenge-wkhtmltopdf-ssrf-cd26bd
name: wkhtmltopdf ssrf
description: Create a PHP payload to read local file. Then start web server in local machine. Send request to where wkhtmltopdf is affected. For example, Now we can see the system users list via a generated PDF.
category: pwn
triggers: [wkhtmltopdf ssrf, general, unknown, wkhtmltopdf, ssrf]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-8b3c36417fbf
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# wkhtmltopdf ssrf

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-8b3c36417fbf.json` (`TECH-D26F7A1A8065C696`)
**Source validation:** `imported`

## When to use

- wkhtmltopdf ssrf
- general
- Unknown

## Steps

### 1. Exploitation

Create a PHP payload to read local file. Then start web server in local machine. Send request to where wkhtmltopdf is affected. For example, Now we can see the system users list via a generated PDF.

### 2. Exploitation (command 2)

Create a PHP payload to read local file. Then start web server in local machine. Send request to where wkhtmltopdf is affected. For example, Now we can see the system users list via a generated PDF.

```bash
php -S 0.0.0.0:8000
```

### 3. Exploitation (command 3)

Create a PHP payload to read local file. Then start web server in local machine. Send request to where wkhtmltopdf is affected. For example, Now we can see the system users list via a generated PDF.

```bash
/htmltopdf?item=
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
