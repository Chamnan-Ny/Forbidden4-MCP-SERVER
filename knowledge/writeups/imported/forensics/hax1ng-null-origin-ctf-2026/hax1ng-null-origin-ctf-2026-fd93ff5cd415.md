# Slackwater

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7DAD14202DE9991C`
> Repository: hax1ng/null-origin-ctf-2026
> Original path: forensics/14-slackwater/README.md
> Source: https://github.com/hax1ng/null-origin-ctf-2026/blob/57584281593077d9fa43d9607d8e3ee7b9d4030a/forensics/14-slackwater/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `file_recovery`
**Platform:** Unknown
**Difficulty:** 

## Description

Slack water is the turn of the tide, when the surface tells you nothing. This came out of a device someone stopped using in a hurry. The download is a raw card image, card.img. A local verifier and a sealed confirmation file ship with it, but neither is needed to recover the answer. Note: this challenge is part of an internal forensics chain and uses the Null0rigin{...} (with a zero) chain-internal flag format.

## Concept

Reproduce the documented solution for Slackwater and recover the flag.

## Objective

Reproduce the documented solution for Slackwater and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 6/6 snippets parsed; none executed.

## Indicators

- Initial Analysis
- Initial Analysis (command 2)
- The Vulnerability / Core Concept
- The Vulnerability / Core Concept (command 2)

## Tools

python, strings, file

## Phases

### analysis: Initial Analysis

First things first — identify the image and sweep it for readable flag-shaped strings: file calls it a FAT32 volume labelled NULLCARD. The strings sweep finds fourteen* unique flag-shaped values — things like , , , and . That's the first tell: a three-attempt verifier plus fourteen tempting answers means the strings are decoys, not the flag. The "surface tells you nothing," exactly like

```bash
file card.img
strings -a card.img | grep -oE 'Null0rigin\{[a-z_]+\}' | sort -u
```

**Expected:** 512 bytes per logical sector
4096 bytes per cluster
32 reserved sectors
1 FAT
224 sectors per FAT
Root directory start at cluster 2
Data area starts at byte 131072 (sector 256)
28618 data clusters

### analysis: Initial Analysis (command 2)

First things first — identify the image and sweep it for readable flag-shaped strings: file calls it a FAT32 volume labelled NULLCARD. The strings sweep finds fourteen* unique flag-shaped values — things like , , , and . That's the first tell: a three-attempt verifier plus fourteen tempting answers means the strings are decoys, not the flag. The "surface tells you nothing," exactly like

```bash
fsck.fat -vn card.img
```

**Expected:** 512 bytes per logical sector
4096 bytes per cluster
32 reserved sectors
1 FAT
224 sectors per FAT
Root directory start at cluster 2
Data area starts at byte 131072 (sector 256)
28618 data clusters

### analysis: The Vulnerability / Core Concept

The data area begins at 0x20000 (cluster 2 = the root directory). Dumping it shows normal JPEGs, a README.TXT, and one deleted entry: FAT deletion just overwrites the first filename byte with 0xe5, so the original 8.3 name was FLAG.TXT. Its entry says it starts at cluster 98 and is 86 bytes. A cluster's byte offset on this image is 0x20000 + (cluster - 2) * 4096, so cluster 98 lands at 0x80000: So the easy deleted-file recovery is *also* a decoy — and README.TXT even spells out that Null0rigin{s

```bash
xxd -s 0x20000 -l 0x1a0 card.img
# 00020160: e54c 4147 2020 2020 5458 5420 ...
```

**Expected:** shows normal JPEGs, a README.

### analysis: The Vulnerability / Core Concept (command 2)

The data area begins at 0x20000 (cluster 2 = the root directory). Dumping it shows normal JPEGs, a README.TXT, and one deleted entry: FAT deletion just overwrites the first filename byte with 0xe5, so the original 8.3 name was FLAG.TXT. Its entry says it starts at cluster 98 and is 86 bytes. A cluster's byte offset on this image is 0x20000 + (cluster - 2) * 4096, so cluster 98 lands at 0x80000: So the easy deleted-file recovery is *also* a decoy — and README.TXT even spells out that Null0rigin{s

```bash
dd if=card.img bs=1 skip=$((0x80000)) count=86 status=none
# "the flag isn't here.
#  (this file is a decoy -- it's recoverable, and that's the point)"
```

**Expected:** shows normal JPEGs, a README.

### exploitation: Exploitation

Map each cluster from 100 onward to one pixel — nonzero FAT entry = black, zero = white. There are 28,520 cluster states from cluster 100 to the end: exactly 36 rows of 792 pixels, plus 8 padding bits. Dump it as a P1 PBM (solve_slackwater.py): Open the resulting bitmap and the allocation pattern reads as text:

```python
import struct
from pathlib import Path

disk = Path("card.img").read_bytes()
bps      = struct.unpack_from("<H", disk, 11)[0]
reserved = struct.unpack_from("<H", disk, 14)[0]
spf      = struct.unpack_from("<I", disk, 36)[0]
fat = struct.unpack_from(f"<{(spf*bps)//4}I", disk, reserved * bps)

start, width, height = 100, 792, 36
bits = [1 if (fat[c] & 0x0fffffff) else 0
        for c in range(start, start + width * height)]

with open("slackwater_fat_map.pbm", "w") as out:
    out.write(f"P1\n{width} {height}\n")
    for y in range(height):
        out.write(" ".join(map(str, bits[y*width:(y+1)*width])) + "\n")
```

### exploitation: Exploitation (command 2)

Map each cluster from 100 onward to one pixel — nonzero FAT entry = black, zero = white. There are 28,520 cluster states from cluster 100 to the end: exactly 36 rows of 792 pixels, plus 8 padding bits. Dump it as a P1 PBM (solve_slackwater.py): Open the resulting bitmap and the allocation pattern reads as text:

```bash
python3 solve_slackwater.py
```

## Lessons Learned

- When a filesystem challenge buries you in plausible flag strings, that volume
- FAT allocation state (the FAT table) can carry a payload independent of the
- Always check a suspicious image read-only (fsck.fat -vn, no mount). The

## Source

- Repository: `hax1ng/null-origin-ctf-2026`
- Path: `forensics/14-slackwater/README.md`
- Commit: `57584281593077d9fa43d9607d8e3ee7b9d4030a`
- URL: https://github.com/hax1ng/null-origin-ctf-2026/blob/57584281593077d9fa43d9607d8e3ee7b9d4030a/forensics/14-slackwater/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
