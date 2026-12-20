---
id: gap-forensics-mobile-full
name: Full Android/iOS artifacts
description: Extract app data, keychains, plists, and databases from mobile backups/images.
category: forensics
triggers: [android, ios, mobile, keychain, plist]
tools: [binwalk, sqlite3, strings]
artifacts: [.ab, .zip, .tar, .dmg, .img]
requires: [attachment]
auto: true
trusted: true
priority: 81
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [forensics-category-overview, challenge-printnightmare-7d0bc7]
references: [skill:forensics-category-overview, skill:challenge-printnightmare-7d0bc7]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
optional_tools: [plutil]
---
# Full mobile artifacts

## Steps

### 1. Carve and identify

```bash
file "{attachment}"
binwalk -e --run-as=root "{attachment}" -C "{workspace}" 2>/dev/null || true
find "{workspace}" -type f \( -name '*.db' -o -name '*.plist' -o -name '*.sqlite' -o -name 'keychain*' \) -printf '%p %s\n' 2>/dev/null | head -60
```

### 2. Dump data

```bash
for db in $(find "{workspace}" -type f \( -name '*.db' -o -name '*.sqlite' \) 2>/dev/null | head -8); do
  echo "== $db"; sqlite3 "$db" ".tables" 2>/dev/null | head -10
done
strings -a "{attachment}" | grep -aE 'flag\{|token|password' | head -60
```

## Expected

App databases, keychain items, plists, or the flag.
