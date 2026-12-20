---
id: forensics-mobile-chat-keychain-recovery
name: Mobile backup, keychain, and chat database recovery
description: "Unpack Android/iOS backups, recover keychain/keystore secrets, decrypt chat/SQLite databases, and correlate mobile artifacts."
category: forensics
triggers: ["android backup", "ios backup", "keychain", "keystore", "whatsapp", "signal", "telegram", "chat database", "mobile forensics", "sqlite wal", "ab backup", "ipa"]
tools: ["python3"]
optional_tools: ["sqlite3", "jadx", "apktool", "frida", "plistutil", "strings", "openssl", "python3"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 85
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [forensics-category-overview, gap-forensics-mobile-full]
references: [skill:forensics-category-overview, skill:gap-forensics-mobile-full]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/ljagiello/ctf-skills"
source_license: "MIT"
---
# Mobile backup, keychain, and chat database recovery

Use for Android/iOS app data, backups, or extracted app containers where
messages/credentials are encrypted or stored in SQLite/WAL/plist files.

## Workflow

1. **Identify container/format**: Android `adb backup`/tar, iOS MobileSync
   backup (`Manifest.db`/`Manifest.plist`), app sandbox (`databases/`,
   `shared_prefs/`, `files/`), keychain/keystore dumps; note OS/app version.
2. **Recover keys**: inspect shared preferences, plist, keystore/keychain,
   app source (jadx/Frida), hardcoded/password-derived keys, backup encryption
   metadata and keybag; decrypt backup/copy where authorized.
3. **Database recovery**: copy SQLite plus `-wal`/`-shm`/journal; inspect schema,
   deleted rows/freelist, timestamps, encrypted app DBs (WhatsApp/Signal/
   Telegram/custom); decrypt with recovered keys and preserve original copies.
4. **Chat/artifact correlation**: map contacts/group IDs to messages, media,
   attachments, call logs, location/deep links, and account identifiers in a
   timeline. Check deleted/edit history and media cache.
5. **Keychain/secrets**: enumerate identity/preferences/generic password
   entries, access groups, and app tokens; use recovered values only for the
   authorized challenge target.

## Evidence

Document manifest IDs, DB schema/table names, decryption key provenance, and
hashes of extracted artifacts. If a key is missing, report the cryptographic
boundary instead of brute-forcing modern KDFs indefinitely.

## Research basis

- Source lead: https://github.com/ljagiello/ctf-skills (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["sqlite", "keychain", "keystore", "whatsapp", "signal", "telegram", "msgstore", "manifest", "plist", "backup", "sharedprefs", "databases"]
optional = ["sqlite3", "jadx", "apktool", "frida", "plistutil", "strings", "openssl", "python3"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
