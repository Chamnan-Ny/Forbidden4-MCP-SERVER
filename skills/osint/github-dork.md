---
id: gap-osint-github-dork
name: GitHub dorking
description: Search public GitHub code/repos for leaked secrets and challenge references.
category: osint
triggers: [github, dork, source code, leak]
tools: [curl, grep]
artifacts: []
requires: [target]
auto: true
trusted: true
priority: 82
network: true
validation: authored
version: 1.0.0
level: technique
depends_on: [osint-category-overview, challenge-gus-52e00e]
references: [skill:osint-category-overview, skill:challenge-gus-52e00e]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# GitHub dorking

## Steps

### 1. Search repositories

```bash
curl -sS --max-time 15 -H 'Accept: application/vnd.github+json' \
  "https://api.github.com/search/repositories?q={target}" \
  | grep -aoE '"full_name": "[^"]+|"html_url": "[^"]+' | head -40
```

### 2. Search code references

```bash
curl -sS --max-time 15 -H 'Accept: application/vnd.github+json' \
  "https://api.github.com/search/code?q={target}+in:file" \
  | grep -aoE '"path": "[^"]+|"html_url": "[^"]+' | head -40
```

## Expected

A public repository, commit, or path containing the flag or a pivot.
