---
id: ctf-osint-mcp-server-integration-setup
name: CTF OSINT - MCP Server Integration - Setup
description: Repository: https://github.com/microsoft/playwright-mcp (Apache-2.0, official Microsoft, tested v0.0.78+).
category: osint
triggers: [setup, general, osint, ctf, mcp, server, integration]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: ljagiello-ctf-skills-ctf-osint-mcp-server-integration-setup-9ad14af
source_type: technique
version: 1.0.0
level: technique
depends_on: [osint-category-overview]
references: [skill:osint-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# CTF OSINT - MCP Server Integration - Setup

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-ctf-osint-mcp-server-integration-setup-9ad14af.json` (`TECH-BE1DB04AB144F787`)
**Source validation:** `imported`

## When to use

- Setup
- general
- osint

## Steps

### 1. Recognize Setup

Repository: https://github.com/microsoft/playwright-mcp (Apache-2.0, official Microsoft, tested v0.0.78+).

### 2. Setup

Apply the documented setup technique with challenge-specific parameters and inspect the result.

```bash
npx @playwright/mcp@latest        # most MCP clients auto-launch this
# The browser binary is a separate download; without it every call errors with
# 'Browser "chrome-for-testing" is not installed':
npx @playwright/mcp@latest install-browser chrome-for-testing
```

## Placeholders to review

`MCP`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
