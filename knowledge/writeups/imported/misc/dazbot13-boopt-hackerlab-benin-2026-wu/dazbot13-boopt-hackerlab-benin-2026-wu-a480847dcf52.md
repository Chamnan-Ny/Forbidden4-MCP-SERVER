# The Fall of JANUS : Q5 · No Witnesses (100 pts)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A16B3D2318306221`
> Repository: DazBot13-boopt/hackerlab-benin-2026-wu
> Original path: janus/05-no-witnesses.md
> Source: https://github.com/DazBot13-boopt/hackerlab-benin-2026-wu/blob/facce28709e521f4750037cadaaef9d6356eb723/janus/05-no-witnesses.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Hackerlab Benin 2026 Wu
**Difficulty:** 

## Description

L'USN Journal ($Extend\$J) garde l'historique des modifications sur chaque fichier. Flag : <REDACTED_FLAG>

## Concept

L'USN Journal ($Extend\$J) garde l'historique des modifications sur chaque fichier. Flag : <REDACTED_FLAG>

## Objective

Reproduce the documented solution for The Fall of JANUS : Q5 · No Witnesses (100 pts) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Parse USN
- Flag

## Tools

python

## Phases

### analysis: Parse USN

Sortie : La première suppression (18:28:59) est la trace de l'attaquant qui nettoie avant que le ransomware n'arrive 30 min plus tard. Arrondi à la minute supérieure (seconds > 30) → 18:29.

```python
import re, struct
from datetime import datetime, timezone

d = open("$J","rb").read()
pat = b"v\x00e\x00r\x00d\x00i\x00c\x00t\x00s\x00_\x00d\x00u\x00m\x00p"

def ft(x):
    return datetime.fromtimestamp(x/1e7 - 11644473600, tz=timezone.utc)

for m in re.finditer(re.escape(pat), d):
    pos = m.start()
    for back in range(16, 512, 4):
        s = pos - back
        if s < 0: break
        rl = struct.unpack("<I", d[s:s+4])[0]
        if 60 <= rl <= 1024 and struct.unpack("<H", d[s+4:s+6])[0] in (2,3):
            fnlen = struct.unpack("<H", d[s+56:s+58])[0]
            fnoff = struct.unpack("<H", d[s+58:s+60])[0]
            fname = d[s+fnoff:s+fnoff+fnlen].decode("utf-16-le","replace")
            if "verdicts_dump.sql" in fname and fname.endswith(".sql"):
                ts = struct.unpack("<Q", d[s+32:s+40])[0]
                reason = struct.unpack("<I", d[s+40:s+44])[0]
                if reason & 0x200:     # FILE_DELETE
                    print(ft(ts), hex(reason), fname)
            break
```

**Expected:** 2026-11-08 18:28:59.834606 UTC   FILE_DELETE|CLOSE   verdicts_dump.sql
2026-11-08 18:59:35.599018 UTC   FILE_DELETE|CLOSE   verdicts_dump.sql   # ransomware

### flag_recovery: Flag

Timezone : convention UTC pour ce chall (aligné avec Q4).

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `DazBot13-boopt/hackerlab-benin-2026-wu`
- Path: `janus/05-no-witnesses.md`
- Commit: `facce28709e521f4750037cadaaef9d6356eb723`
- URL: https://github.com/DazBot13-boopt/hackerlab-benin-2026-wu/blob/facce28709e521f4750037cadaaef9d6356eb723/janus/05-no-witnesses.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
