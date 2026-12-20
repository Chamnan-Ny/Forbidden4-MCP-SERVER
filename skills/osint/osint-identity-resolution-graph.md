---
id: osint-identity-resolution-graph
name: Identity resolution and username/social graph pivots
description: "Link aliases, usernames, avatars, writing style, time zones, and social accounts into a scored identity graph while controlling false positives."
category: osint
triggers: ["username enumeration", "identity resolution", "alias", "social graph", "stylometry", "avatar reuse", "telegram", "github dorking", "social media osint"]
tools: ["python3"]
optional_tools: ["python3", "curl", "exiftool"]
artifacts: []
requires: []
auto: true
trusted: true
priority: 84
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [osint-category-overview, gap-osint-username-enum]
references: [skill:osint-category-overview, skill:gap-osint-username-enum]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/OSINT-Forge-Community/osint-forge-skills"
source_license: "Apache-2.0"
---
# Identity resolution and username/social graph pivots

Use when a challenge links people, aliases, accounts, or forum handles across
platforms and the flag requires attributing one identity.

## Workflow

1. **Seed identifiers**: username, display name, email, phone, avatar image,
   repository/commit identity, writing sample, language/timezone, and platform
   IDs. Enumerate variants (prefix/suffix, leetspeak, reordering, separators).
2. **Collect candidate accounts/profiles** across authorized public sources;
   record URL, timestamp, bio, linked accounts, and archived snapshot.
3. **Score linkage signals independently**:
   - exact reusable avatar hash/perceptual hash or unique profile image
   - cross-links between accounts (website, GitHub, Telegram, email)
   - consistent timezone/activity pattern, language, interests, typing style
   - shared identifiers (handle, PGP key, wallet, repository, phone)
   - temporal consistency and account creation chronology
4. **Build a graph** with nodes/profiles and evidence edges/confidence; test
   alternative identities and flag weak/conflicting links. Do not merge two
   accounts on username similarity alone.
5. **Verify the pivot** needed for the flag (e.g., recovered account reveals
   location/email/next clue) and cite the specific post/profile evidence.

## Guardrails

Collect only public/authorized data; avoid doxxing/private data, respect
platform terms, and never assume a match is a real person without evidence.

## Research basis

- Source lead: https://github.com/OSINT-Forge-Community/osint-forge-skills (Apache-2.0)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Skill readiness check

```python
import hashlib
import shutil

optional = ["python3", "curl", "exiftool"]
print("stage_workflow_ready:", hashlib.sha256(b"osint-identity-resolution-graph").hexdigest()[:12])
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
