---
id: gap-forensics-browser-artifacts
name: Browser history and cookies
description: Query Chrome/Firefox history, downloads, and cookies from a profile or disk image.
category: forensics
triggers: [browser, chrome, firefox, history, cookies]
tools: [sqlite3, strings, grep]
artifacts: [.sqlite, .db]
requires: [attachment]
auto: true
trusted: true
priority: 83
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [forensics-category-overview, challenge-disk-disk-sleuth-aae51f]
references: [skill:forensics-category-overview, skill:challenge-disk-disk-sleuth-aae51f]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Browser artifacts

## Steps

### 1. Query SQLite stores

```bash
for db in History Cookies "Login Data" places.sqlite cookies.sqlite; do
  echo "== $db"
  sqlite3 "{attachment}" "select name from sqlite_master where type='table';" 2>/dev/null | head -20
done
```

### 2. Extract URLs and values

```bash
sqlite3 "{attachment}" "select url,title from urls limit 50;" 2>/dev/null | head -60
strings -a "{attachment}" | grep -aE 'https?://|flag\{' | head -60
```

## Expected

Visited URLs, downloaded files, saved credentials, or the flag.
