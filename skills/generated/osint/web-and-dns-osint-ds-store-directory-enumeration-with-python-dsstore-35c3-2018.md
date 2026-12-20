---
id: web-and-dns-osint-ds-store-directory-enumeration-with-python-dsstore-35c3-2018
name: Web and DNS OSINT - DS Store Directory Enumeration with Python-dsstore (35C3 2018)
description: macOS .DS_Store files leak directory listings even when the web server hides them behind robots.txt or obscured paths. Download .DS_Store wherever possible (root, /uploads/, /static/) and parse it to enumerate filenames that are otherwise un-guessable.
category: osint
triggers: [ds store directory enumeration with python-dsstore 35c3 2018, general, osint, web, dns, store, directory, enumeration, python-dsstore]
tools: [curl, python, file]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 50
network: true
validation: imported
source_playbook: ljagiello-ctf-skills-web-and-dns-osint-ds-store-directory-enumeration-with-pytho
source_type: technique
version: 1.0.0
level: technique
depends_on: [osint-category-overview]
references: [skill:osint-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Web and DNS OSINT - DS Store Directory Enumeration with Python-dsstore (35C3 2018)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-web-and-dns-osint-ds-store-directory-enumeration-with-python-dsstore-1e33da8.json` (`TECH-114BA3E189A56534`)
**Source validation:** `imported`

## When to use

- DS Store Directory Enumeration with Python-dsstore (35C3 2018)
- general
- osint

## Steps

### 1. Recognize DS Store Directory Enumeration with Python-dsstore (35C3 2018)

macOS .DS_Store files leak directory listings even when the web server hides them behind robots.txt or obscured paths. Download .DS_Store wherever possible (root, /uploads/, /static/) and parse it to enumerate filenames that are otherwise un-guessable.

### 2. DS Store Directory Enumeration with Python-dsstore (35C3 2018)

Apply the documented ds store directory enumeration with python-dsstore (35c3 2018) technique with challenge-specific parameters and inspect the result.

```bash
curl -sO https://target/.DS_Store
python3 -m dsstore .DS_Store
# prints every file the Finder ever saw in that directory
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
