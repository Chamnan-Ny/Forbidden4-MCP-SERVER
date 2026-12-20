# Product Placement (Day 13, Metadata Forensics)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9B71C29DEADB27DA`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-13/metadata-forensics.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-13/metadata-forensics.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `registry_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

All times are Eastern (UTC-4) on 2026-10-13, on this Mac's clock unless marked "server". The Mac's clock read at least 0.13 s ahead of the server's that morning: our journal has the base's start request leaving at 09:00:01.304, and the server stamped the attempt 13:00:01.176Z. The opener saw Day 13 in the challenge list at 09:00:01.17 ("the listing was sent +0.27 s and seen +1.17 s from the release", 15 ids after 25 list calls, challenges/_logs/opener.log). The Game Master's name for all three is Product Placement, with a magnifying-glass emoji in front. All three results are CORRECT as returned. "Ours solved" is solved_by.at in each result.json (13:01:31.170Z, 13:01:37.089Z, 13:01:39.043Z). The points column is the event's stated value per mode; confirm it in CourseStack. No first-solve time is on disk. When this was written no Day 13 retrospective existed: docs/retro/ holds only what w

## Concept

All times are Eastern (UTC-4) on 2026-10-13, on this Mac's clock unless marked "server". The Mac's clock read at least 0.13 s ahead of the server's that morning: our journal has the base's start request leaving at 09:00:01.304, and the server stamped the attempt 13:00:01.176Z. The opener saw Day 13 in the challenge list at 09:00:01.17 ("the listing was sent +0.27 s and seen +1.17 s from the release", 15 ids after 25 list calls, challenges/_logs/opener.log). The Game Master's name for all three is Product Placement, with a magnifying-glass emoji in front. All three results are CORRECT as returned. "Ours solved" is solved_by.at in each result.json (13:01:31.170Z, 13:01:37.089Z, 13:01:39.043Z). The points column is the event's stated value per mode; confirm it in CourseStack. No first-solve time is on disk. When this was written no Day 13 retrospective existed: docs/retro/ holds only what w

## Objective

Reproduce the documented solution for Product Placement (Day 13, Metadata Forensics) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- The short way
- The short way (command 2)
- The proper way: read the Property table

## Tools

python, strings, file, exiftool, git

## Phases

### exploitation: 3. The solve path by hand

What is asked. An MSI file is a small relational database stored inside a Microsoft compound file (the container format of old .doc and .xls files, also called OLE2 or CFB). One of its tables, Property, is a list of name and value pairs that the installer reads at install time. Three identifiers matter for the prompt. This paragraph is background from the Windows Installer documentation, not something these files explain: the row ProductCode is a GUID that identifies one product; the row Upgrade

```bash
cd ~/huntress-ctf
T=$(mktemp -d /tmp/d13-meta.XXXXXX); mkdir "$T/x"
cp challenges/day-13/metadata-forensics-day-13-product-placement/artifact/metadata-day-13-evidence.zip "$T"/
shasum -a 256 "$T/metadata-day-13-evidence.zip"      # must match the attempt's sha256
TZ=UTC unzip -l "$T/metadata-day-13-evidence.zip"    # one member: installer-001.msi, 9728 bytes
unzip -q "$T/metadata-day-13-evidence.zip" -d "$T/x" && cd "$T/x"
file installer-001.msi                               # ... MSI Installer ... Revision Number: {99BE1D60-...}
```

**Expected:** show is where each of the three is and which one the judge wants.

### analysis: The short way

MSI keeps every string of the database once, as plain bytes, in one stream. So a text search finds the answer: {DD1A80D5-0250-4F4D-B289-13096D633C61} (variant-specific) is the base's accepted answer, braces and capital letters included. The search works because the string ProductCode and its value happen to be neighbours in the string pool. That is an accident of the order in which the file was written, not a rule of the format, so it is a lead and not a proof. The file holds four GUIDs in brace

```bash
strings -a installer-001.msi | grep -o 'ProductCode{[^}]*}'
# <REDACTED_FLAG>
```

### analysis: The short way (command 2)

MSI keeps every string of the database once, as plain bytes, in one stream. So a text search finds the answer: {DD1A80D5-0250-4F4D-B289-13096D633C61} (variant-specific) is the base's accepted answer, braces and capital letters included. The search works because the string ProductCode and its value happen to be neighbours in the string pool. That is an accident of the order in which the file was written, not a rule of the format, so it is a lead and not a proof. The file holds four GUIDs in brace

```bash
strings -a installer-001.msi | grep -o '{[0-9A-Fa-f-]\{36\}}'
# {DD1A80D5-0250-4F4D-B289-13096D633C61}   Property table, row ProductCode: the answer
# {5F63B105-6C37-46FB-B671-2AF6C4F4CD67}   Property table, row UpgradeCode
# {0DF92558-CBF2-48AC-A8C1-8DC80B710C29}   Component table, column ComponentId
# {99BE1D60-AB14-4859-85FA-9E465A88729D}   summary stream, Revision Number (the package code)
```

### analysis: The proper way: read the Property table

7-Zip lists only the installer's cabinet unless it is told to treat the file as a bare compound file. With tCompound it shows all 19 streams, the table streams with a ! in front: Three streams are needed, and each has a simple layout: _StringPool starts with two u16: a code page and a flags word (bit 0x8000 set means string ids are 3 bytes wide in the tables, clear means 2). Then one pair of u16 per string, starting with string id 1: the string's length in bytes and its reference count. Here the

```bash
7zz l -tCompound installer-001.msi        # !Property (28 bytes), !_StringPool (836), !_StringData (1627), ...
7zz x -tCompound -o"$T/streams" installer-001.msi > /dev/null
xxd "$T/streams/!Property"
# 00000000: 2400 6700 6900 6b00 6d00 6f00 7000 7200  $.g.i.k.m.o.p.r.
# 00000010: 6800 6a00 6c00 6e00 5c00 7100            h.j.l.n.\.q.
```

### analysis: The proper way: read the Property table (command 2)

7-Zip lists only the installer's cabinet unless it is told to treat the file as a bare compound file. With tCompound it shows all 19 streams, the table streams with a ! in front: Three streams are needed, and each has a simple layout: _StringPool starts with two u16: a code page and a flags word (bit 0x8000 set means string ids are 3 bytes wide in the tables, clear means 2). Then one pair of u16 per string, starting with string id 1: the string's length in bytes and its reference count. Here the

```python
import sys, struct, pathlib
d = pathlib.Path(sys.argv[1])                       # a folder made by: 7zz x -tCompound -o 
pool = (d / "!_StringPool").read_bytes()
data = (d / "!_StringData").read_bytes()
prop = (d / "!Property").read_bytes()
codepage, flags = struct.unpack_from(" %3d   %-16s %s" % (sid(r), sid(rows + r), strings[sid(r)].decode("latin-1"), strings[sid(rows + r)].decode("latin-1")))
```

### analysis: The proper way: read the Property table (command 3)

7-Zip lists only the installer's cabinet unless it is told to treat the file as a bare compound file. With tCompound it shows all 19 streams, the table streams with a ! in front: Three streams are needed, and each has a simple layout: _StringPool starts with two u16: a code page and a flags word (bit 0x8000 set means string ids are 3 bytes wide in the tables, clear means 2). Then one pair of u16 per string, starting with string id 1: the string's length in bytes and its reference count. Here the

Documented artifact:
pool: codepage 0, 208 strings, ids 2 bytes wide; Property: 7 rows
 36 -> 114   UpgradeCode      {5F63B105-6C37-46FB-B671-2AF6C4F4CD67}
103 -> 104   ALLUSERS         1
105 -> 106   Manufacturer     Huntress Labs
107 -> 108   ProductLanguage  1033
109 -> 110   ProductCode      {DD1A80D5-0250-4F4D-B289-13096D633C61}
111 ->  92   ProductName      Huntress Metadata Evidence
112 -> 113   ProductVersion   1.13.0

### analysis: The long way, from the bytes

Without 7-Zip the three streams have to be found inside the compound file. In our four files that is short, because everything is small and stored in order. Step 1: the compound-file header. Magic d0cf11e0a1b11ae1 at offset 0. The u16 at 0x1E and 0x20 are the sector sizes as powers of two; the u32 at 0x30 is the first sector of the directory; the u32 at 0x38 is the size below which a stream lives in the "mini stream". Sector n starts at file offset (n + 1) * 512. Step 2: the directory. Entries a

```bash
xxd -l 8 installer-001.msi            # d0cf 11e0 a1b1 1ae1
xxd -s 0x1e -l 4 installer-001.msi    # 0900 0600        sectors of 2^9 = 512 bytes, mini sectors of 2^6 = 64
xxd -s 0x30 -l 4 installer-001.msi    # 0c00 0000        directory starts in sector 12: offset 13 * 512 = 0x1a00
xxd -s 0x38 -l 12 installer-001.msi   # 0010 0000 0b00 0000 0100 0000   cutoff 4096; mini FAT: sector 11, 1 sector
```

**Expected:** shows ole.

### analysis: The long way, from the bytes (command 2)

Without 7-Zip the three streams have to be found inside the compound file. In our four files that is short, because everything is small and stored in order. Step 1: the compound-file header. Magic d0cf11e0a1b11ae1 at offset 0. The u16 at 0x1E and 0x20 are the sector sizes as powers of two; the u32 at 0x30 is the first sector of the directory; the u32 at 0x38 is the size below which a stream lives in the "mini stream". Sector n starts at file offset (n + 1) * 512. Step 2: the directory. Entries a

```bash
xxd -s 0x1a00 -l 128 installer-001.msi
# name "Root Entry", type 5; at +0x50 the class id 8410 0c00 0000 0000 c000 0000 0000 0046
# (000c1084-0000-0000-c000-000000000046, the class id of an MSI database);
# start sector 0, size 0x1580: the mini stream is 5504 bytes at file offset 0x200
```

**Expected:** shows ole.

### analysis: The long way, from the bytes (command 3)

Without 7-Zip the three streams have to be found inside the compound file. In our four files that is short, because everything is small and stored in order. Step 1: the compound-file header. Magic d0cf11e0a1b11ae1 at offset 0. The u16 at 0x1E and 0x20 are the sector sizes as powers of two; the u32 at 0x30 is the first sector of the directory; the u32 at 0x38 is the size below which a stream lives in the "mini stream". Sector n starts at file offset (n + 1) * 512. Step 2: the directory. Entries a

```bash
xxd -s 0x1f00 -l 128 installer-001.msi
# 00001f00: 4048 5945 f244 6845 3747 ...     units 4840 4559 44f2 4568 4737
# 00001f40: 0c00 0201 ...                    name length 12 bytes, type 2 (stream)
# 00001f70: 0000 0000 3800 0000 1c00 0000    start mini sector 0x38 = 56, size 0x1c = 28
```

**Expected:** shows ole.

### exploitation: 4. How the solver does it

The lane solver is solvers/metadata-forensics/properties_strict.py (5,371 lines), a strict registry of properties: a name such as msi.package_code maps to a reader and a format class. tools/verify.py on the base and tools/run.py on the clocks call its solve_set(questions, files, ctx). What the shipped solver did. Layer 1 ran the copy in the armed export (the commit tagged ). For the one question, _answer_question(): 1. resolve() read the property from the answer id's item pattern (dNN--NNN-): ms

```python
NEW = {
    "msi.product_code_guid": (_product_code, "uuid"),
}
```

**Expected:** ??{"k":"metadata.format/msi.product_code_guid","o":[["hyphen_lower","dd1a80d5-..."],["hyphen_upper","DD1A80D5-..."],
   ["compact_lower","dd1a80d5025..."],["compact_upper","DD1A80D5025..."],["braces_upper","{DD1A80D5-...}"]]}

### analysis: 8. Reproduce offline

All of this makes no Game Master request. tools/preflight.py --replay wants the copy under a day-NN// path; elsewhere it asks for --solver PATH. The first three commands read the real ledger, where braces_upper is accepted for the key, so they answer plain. The fifth shows the answer as the patch first gave it: "got": "??{\"k\":\"metadata.format/ msi.product_code_guid\",\"o\":[[\"hyphen_lower\",...],...,[\"braces_upper\",\"{DD1A80D5-...}\"]]}", the right form last. The last prints "answered": 0,

```bash
cd ~/huntress-ctf
T=$(mktemp -d /tmp/d13-meta-replay.XXXXXX); mkdir -p "$T/day-13" "$T/no-ledger"
cp -R challenges/day-13/metadata-forensics-day-13-product-placement "$T/day-13/"
A="$T/day-13/metadata-forensics-day-13-product-placement"

# The current solver with day_patch.py: each prints JSON with "equals_key": true, no missing, no unsure (exit 0)
.venv/bin/python tools/preflight.py --replay "$A"              # 1 answer, about 0.03 s
.venv/bin/python tools/preflight.py --replay "$A/time_trial"   # 1 answer
.venv/bin/python tools/preflight.py --replay "$A/mastery"      # 2 answers, about 0.03 s

# Is the question covered? Prints "covered (msi.product_code_guid)" per id
.venv/bin/python solvers/metadata-forensics/properties_strict.py --coverage "$A/mastery/attempt.json"

# The patch before its probes: with an empty ledger the answer is unsure, five options (exit 1)
HUNTRESS_CHALLENGES="$T/no-ledger" .venv/bin/python tools/preflight.py --replay "$A"

# Layer 1 at 09:00:02: the armed solver, whose day_patch.py is the empty template, answers nothing (exit 1)
.venv/bin/python tools/preflight.py --replay "$A" \
  --solver /solvers/metadata-forensics/properties_strict.py
```

**Expected:** shows the answer as the patch first gave it: "got": "??{\"k\":\"metadata.

### analysis: 8. Reproduce offline (command 2)

All of this makes no Game Master request. tools/preflight.py --replay wants the copy under a day-NN// path; elsewhere it asks for --solver PATH. The first three commands read the real ledger, where braces_upper is accepted for the key, so they answer plain. The fifth shows the answer as the patch first gave it: "got": "??{\"k\":\"metadata.format/ msi.product_code_guid\",\"o\":[[\"hyphen_lower\",...],...,[\"braces_upper\",\"{DD1A80D5-...}\"]]}", the right form last. The last prints "answered": 0,

```bash
mkdir "$T/m" && cd "$T/m"
cp "$A/mastery/artifact/metadata-forensics-day-13-product-placement-mastery.zip" .
unzip -q metadata-forensics-day-13-product-placement-mastery.zip
unzip -q metadata-day-13-evidence-01.zip && unzip -q metadata-day-13-evidence-02.zip
for f in installer-*.msi; do
  7zz x -tCompound -o"$T/m/s-$f" "$f" > /dev/null
  echo -n "$f  "; python3 -I "$T/msiprop.py" "$T/m/s-$f" | grep ProductCode
done
```

**Expected:** shows the answer as the patch first gave it: "got": "??{\"k\":\"metadata.

## Lessons Learned

- Where the 89.8 seconds went (the agent's steps by the record stamps of its transcript). 5.3 s to the
- The permission prompt is not where row 282 puts it. Backlog row 282 (docs/improvements.md) records
- The list call. open_day.py's list call has a 10 s timeout and reports any exception as error. The
- The probe order cost four requests and about 5 s. The class uuid offers lowercase with hyphens
- Two of the four rejected probes could not have been right. compact_lower and compact_upper have no
- The GUID the usual tools print is the package code. file and exiftool show the summary stream's
- A known namespace is not a reader. Day 12 stopped on a namespace the solver had never heard of. Day 13
- The clocks proved less than they seem to. All four files gave the same answer. The Time Trial and the

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-13/metadata-forensics.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-13/metadata-forensics.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
