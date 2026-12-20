---
id: gap-forensics-mobile-backup
name: Android/iOS backup forensics
description: Parse Android/iOS backups for messages, keys, databases, and flags.
category: forensics
triggers: [android backup, ios backup, mobile forensics, itunes]
tools: [sqlite3, strings, binwalk, unzip]
artifacts: [.ab, .zip, .tar, .backup]
requires: [attachment]
auto: true
trusted: true
priority: 82
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [forensics-category-overview, challenge-phishing-emails-4-3df9bd]
references: [skill:forensics-category-overview, skill:challenge-phishing-emails-4-3df9bd]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Mobile backup

## Steps

### 1. Identify and unpack

```bash
file "{attachment}"
binwalk -e --run-as=root "{attachment}" -C "{workspace}" 2>/dev/null || true
find "{workspace}" -type f \( -name '*.db' -o -name '*.sqlite' -o -name 'Manifest.db' \) -printf '%p %s\n' 2>/dev/null | head -40
```

### 2. Query databases and strings

```bash
for db in $(find "{workspace}" -type f \( -name '*.db' -o -name '*.sqlite' \) 2>/dev/null | head -10); do
  echo "== $db"
  sqlite3 "$db" ".tables" 2>/dev/null | head -10
done
strings -a "{attachment}" | grep -aE 'flag\{|password|token' | head -60
```

## Expected

Messages, saved credentials, database rows, or the flag.
