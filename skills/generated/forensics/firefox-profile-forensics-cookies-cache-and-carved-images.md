---
id: firefox-profile-forensics-cookies-cache-and-carved-images
name: Firefox profile forensics — cookies, cache, and carved images
description: A Firefox profile forensic workflow: inventory cookies/history/session/cache, query cookies.sqlite and places.sqlite, decode suspicious values, identify the file type by magic, and import/carve the hidden Targa image.
category: forensics
triggers: [firefox, cookies.sqlite, places.sqlite, browser forensics, carving, profile, forensics, cookies, cache, carved]
tools: [sqlite3, binwalk, file]
artifacts: [.sqlite, .json]
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: forensics-tech-firefox-profile-forensics-cookies-cache-and-carved-images-3c8d7a4
source_type: technique
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [GIMP]
---
# Firefox profile forensics — cookies, cache, and carved images

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `forensics-tech-firefox-profile-forensics-cookies-cache-and-carved-images-3c8d7a4.json` (`TECH-465EE59189ED2BB9`)
**Source validation:** `imported`

## When to use

- Firefox
- cookies.sqlite
- places.sqlite
- browser forensics
- carving

## Steps

### 1. Inventory the browser profile

Collect cookies.sqlite, places.sqlite, sessionstore-backups, logins.json, cache, and storage from the Firefox profile.

**Expected:** A complete browser-profile inventory.

### 2. Inspect cookies and history

Query cookies.sqlite and places.sqlite for suspicious host/value pairs; decode Base64/hex blobs.

```bash
sqlite3 cookies.sqlite 'select host,name,value from moz_cookies;'
```

**Expected:** Suspicious cookie/history entries.

### 3. Carve and identify payloads

Decode the cookie value, check magic bytes, and import raw image data into GIMP or carve it with binwalk.

```bash
base64 -d cookie.b64 > payload.bin
file payload.bin
```

**Expected:** The hidden image/payload.

### 4. Validate the flag

Read the recovered image/text and extract the flag.

**Expected:** The flag.

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
