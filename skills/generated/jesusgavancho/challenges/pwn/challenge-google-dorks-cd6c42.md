---
id: challenge-google-dorks-cd6c42
name: google dorks
description: If we want to get search results with specific country and language, set parameters gl and hl.
category: pwn
triggers: [google dorks, general, unknown, google, dorks]
tools: [file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-exploit-notes-97342f2f23ef
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# google dorks

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-97342f2f23ef.json` (`TECH-4F2B3DA01806B817`)
**Source validation:** `imported`

## When to use

- google dorks
- general
- Unknown

## Steps

### 1. Cache/Archive

Search the latest cached results.

```bash
cache:examle.com
```

### 2. Country & Language

If we want to get search results with specific country and language, set parameters gl and hl.

```bash
# gl=us: United States
# hl=en: English
https://www.google.com/search?q=apple&gl=us&hl=en
```

### 3. Directory Listing

Search websites which allow directory listings. We can retrieve all files if it's enabled in websites.

```bash
intext: "Index of /admin"
intext: "Index of /wp-admin"
site:example.com intext: "Index of /admin"
```

### 4. File Types

Specify the filetype e.g. pdf.

```bash
filetype:pdf
filetype:pdf "email address"
```

### 5. Title

Searche keywords contained in page title.

```bash
intitle:pentesting
```

### 6. URL

Search all URLs containing specific keyword e.g. TLD (com, eu, io, etc.).

```bash
inurl:edu
inurl:edu "login"
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
