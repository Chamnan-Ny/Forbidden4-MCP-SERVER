---
id: challenge-sha1-hash-collision-attack-f48f8b
name: sha1 hash collision attack
description: There are several ways to download files. So we can select our desired files as purposes. Download the original two PDF files in SHAttered. Download two custom Files (e.g. messageA and messageB) in Chosen-Prefix Collision Example. Check if the SHA1 hash is the same as each other.
category: pwn
triggers: [sha1 hash collision attack, general, unknown, sha1, hash, collision, attack]
tools: [python]
artifacts: [.pdf]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-exploit-notes-64ba731a0493
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# sha1 hash collision attack

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-64ba731a0493.json` (`TECH-BF19003334F436F5`)
**Source validation:** `imported`

## When to use

- sha1 hash collision attack
- general
- Unknown

## Steps

### 1. 1. Download two Files

There are several ways to download files. So we can select our desired files as purposes. Download the original two PDF files in SHAttered. Download two custom Files (e.g. messageA and messageB) in Chosen-Prefix Collision Example. Check if the SHA1 hash is the same as each other.

```bash
sha1sum shattered-1.pdf
sha1sum shattered-2.pdf

sha1sum messageA
sha1sum messageB
```

### 2. 2. Host the PDF Files Locally

In the directory where the two PDF files located, start local server for using in a Python script.

```bash
python3 -m http.server 8000
```

### 3. 3. Create a Python Script

For example, create a “test.py”.

```python
import requests

file1 = "shattered-1.pdf"
file2 = "shattered-2.pdf"

pdf_1 = requests.get(f'http://localhost:8000/{file1}')
pdf_2 = requests.get(f'http://localhost:8000/{file2}')

# e.g. the two values can be used as username/password.
params = {'username': pdf_1.content, 'password': pdf_2.content}
r = requests.get('https://example.com/login', params=params)
print(r.text)
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
