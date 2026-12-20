# Day 31 — Metadata Forensics — " No Artifact Left Behind"

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A043019A0E824FA7`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-31/metadata-forensics.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-31/metadata-forensics.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (base attempt): Everything is evidence now. Reconstruct the complete execution-and-delivery chain, defend every edge with primary metadata, and identify the tempting conclusion the corpus does not support. Most of that prose is flavour. The attempt has exactly one scored answer id, and it asks for one JSON array. What is delivered. One archive, metadata-day-31-evidence.zip, holding one member, case-001.zip. That inner zip (variant-specific SHA-256 d97f6bde…061dfcd0 on our base) contains exactly 22 extensionless members, all under artifacts/ — there is no loose readme.txt and no nested case-001.zip inside it: The 22 "artifacts" have no extensions, so you sniff each by its magic bytes. On our base they split into five types: ASCII PowerShell fragments (5), PNG images carrying a tEXt comment chunk (6), SQLite 3 databases (6), RFC-822 mail messages (file calls them news or mail text)

## Concept

Prompt (base attempt): Everything is evidence now. Reconstruct the complete execution-and-delivery chain, defend every edge with primary metadata, and identify the tempting conclusion the corpus does not support. Most of that prose is flavour. The attempt has exactly one scored answer id, and it asks for one JSON array. What is delivered. One archive, metadata-day-31-evidence.zip, holding one member, case-001.zip. That inner zip (variant-specific SHA-256 d97f6bde…061dfcd0 on our base) contains exactly 22 extensionless members, all under artifacts/ — there is no loose readme.txt and no nested case-001.zip inside it: The 22 "artifacts" have no extensions, so you sniff each by its magic bytes. On our base they split into five types: ASCII PowerShell fragments (5), PNG images carrying a tEXt comment chunk (6), SQLite 3 databases (6), RFC-822 mail messages (file calls them news or mail text)

## Objective

Reproduce the documented solution for Day 31 — Metadata Forensics — " No Artifact Left Behind" and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. The task
- Step 2 — read the "next" edge out of every member, by type
- Step 2 — read the "next" edge out of every member, by type (command 2)
- Step 2 — read the "next" edge out of every member, by type (command 3)

## Tools

python, strings, file

## Phases

### analysis: 1. The task

Prompt (base attempt): Everything is evidence now. Reconstruct the complete execution-and-delivery chain, defend every edge with primary metadata, and identify the tempting conclusion the corpus does not support. Most of that prose is flavour. The attempt has exactly one scored answer id, and it asks for one JSON array. What is delivered. One archive, metadata-day-31-evidence.zip, holding one member, case-001.zip. That inner zip (variant-specific SHA-256 d97f6bde…061dfcd0 on our base) contains e

**Expected:** artifacts/birch-bd18   artifacts/nectar-1767   artifacts/bramble-e622 …   (22 total)

### analysis: Step 2 — read the "next" edge out of every member, by type

There are five edge encodings. Each points at exactly one other member by its bare name. PowerShell fragment — Invoke-Item, Start-Process, or & of .\: PNG tEXt comment — next=, or done … on the terminal node: Inner zip — a run.txt member saying execute : Mail message — a base64 attachment route.txt decoding to open: or forwarded to: : SQLite database — a launch_queue row whose target column is the next name. Read it as a cell, not as raw bytes (Step 4 explains why):

```bash
cat artifacts/birch-bd18
# # yarrow stage faba1c
# $ErrorActionPreference = 'Stop'
# Invoke-Item '.\nectar-1767'         ->  birch-bd18 → nectar-1767
```

### analysis: Step 2 — read the "next" edge out of every member, by type (command 2)

There are five edge encodings. Each points at exactly one other member by its bare name. PowerShell fragment — Invoke-Item, Start-Process, or & of .\: PNG tEXt comment — next=, or done … on the terminal node: Inner zip — a run.txt member saying execute : Mail message — a base64 attachment route.txt decoding to open: or forwarded to: : SQLite database — a launch_queue row whose target column is the next name. Read it as a cell, not as raw bytes (Step 4 explains why):

```bash
python3 -c "import sys,struct;d=open(sys.argv[1],'rb').read();i=8
while iI',d[i:i+4])[0];t=d[i+4:i+8]
 if t==b'tEXt':print(d[i+8:i+8+n])
 i+=12+n" artifacts/nectar-1767
# b'Comment\x00next=bramble-e622'       ->  nectar-1767 → bramble-e622
# (orchard-e5bc's chunk is b'Comment\x00done a1b46417'  -> terminal)
```

### analysis: Step 2 — read the "next" edge out of every member, by type (command 3)

There are five edge encodings. Each points at exactly one other member by its bare name. PowerShell fragment — Invoke-Item, Start-Process, or & of .\: PNG tEXt comment — next=, or done … on the terminal node: Inner zip — a run.txt member saying execute : Mail message — a base64 attachment route.txt decoding to open: or forwarded to: : SQLite database — a launch_queue row whose target column is the next name. Read it as a cell, not as raw bytes (Step 4 explains why):

```bash
unzip -p artifacts/birch-41eb run.txt     # execute tundra-269b
```

### analysis: Step 3 — build the graph, find the one root, walk to the terminal

Collecting all 22 edges on our base gives a directed graph with two components: The real chain — the single member with no incoming edge (birch-bd18) walked forward until a member names nobody (orchard-e5bc, whose PNG says done): birch-bd18 → nectar-1767 → bramble-e622 → orchard-e5bc The decoy — the other 18 members form one closed cycle that nobody from outside ever enters (ember-4110 → summit-3e35 → obsidian-383c → lagoon-792d → meadow-d023 → jetty-62cc → nimbus-7805 → garnet-315d → prairie-61

**Expected:** ["birch-bd18","nectar-1767","bramble-e622","orchard-e5bc"]

### analysis: 7. Reproduce offline

Never run the live tools in place on a saved attempt — tools/run.py (even --offline) rewrites files inside the attempt folder. Copy it to /tmp first and replay the copy. Derive the chain by hand from the already-extracted members (no tools needed): The key.json next to each attempt folder records the exact JSON array the judge accepted for that variant.

```bash
cd ~/huntress-ctf
VENV=.venv/bin/python
BASE=challenges/day-31/metadata-forensics-day-31-no-artifact-left-behind

# 1) Replay the base on a copy, with the live patch in place:
cp -R "$BASE" /tmp/d31-base
$VENV tools/preflight.py --replay /tmp/d31-base \
      --solver solvers/metadata-forensics/properties_strict.py
#   -> compares the solver's output against /tmp/d31-base/key.json

# Same for the timed variants. --solver is required for every /tmp copy: once the attempt is
# outside the repo's day-NN// tree, preflight cannot infer the lane from the path and
# refuses with "name the solver with --solver PATH" (this is why the base command above also
# passes --solver).
SOLVER=solvers/metadata-forensics/properties_strict.py
cp -R "$BASE/time_trial" /tmp/d31-tt && $VENV tools/preflight.py --replay /tmp/d31-tt --solver "$SOLVER"
cp -R "$BASE/mastery"    /tmp/d31-ma && $VENV tools/preflight.py --replay /tmp/d31-ma --solver "$SOLVER"
#   -> each prints "equals_key": true (36 answers for the Time Trial, 540 for the Mastery)
```

### analysis: 7. Reproduce offline (command 2)

Never run the live tools in place on a saved attempt — tools/run.py (even --offline) rewrites files inside the attempt folder. Copy it to /tmp first and replay the copy. Derive the chain by hand from the already-extracted members (no tools needed): The key.json next to each attempt folder records the exact JSON array the judge accepted for that variant.

```bash
cd "$BASE/members/artifacts"
# dump every forward edge (tested against this attempt's 22 members):
for f in *; do
  $VENV -Ic "
import sys,struct,zipfile,email,sqlite3,io
f=sys.argv[1]; b=open(f,'rb').read(); hits=[]
if b[:8]==b'\x89PNG\r\n\x1a\n':
    i=8
    while i+12I',b[i:i+4])[0]
        if b[i+4:i+8]==b'tEXt': hits.append(b[i+8:i+8+n].split(b'\x00',1)[-1].decode().strip())
        i+=12+n
elif b[:2]==b'PK':
    z=zipfile.ZipFile(io.BytesIO(b))
    if 'run.txt' in z.namelist(): hits=[z.read('run.txt').decode().strip()]
elif b[:16]==b'SQLite format 3\x00':
    c=sqlite3.connect(':memory:'); c.deserialize(b)
    for (t,) in c.execute(\"select name from sqlite_master where type='table'\").fetchall():
        for r in c.execute('select * from \"%s\"'%t): hits.append(str(r))     # read the cell
elif b.lower().startswith(b'from:'):
    m=email.message_from_bytes(b)
    hits=[p.get_payload(decode=True).decode().strip() for p in m.walk() if p.get_filename()]
else:
    hits=[b.decode('latin1','replace').strip().splitlines()[-1]]              # PowerShell line
print(f,'->',hits)
" "$f"
done
# then: the member no other member names is the root; walk its single 'next' to 'done'.
```

## Lessons Learned

- No reader for the new field → STOP at the opening.
- Layer 1 ran the armed, shipped properties_strict.py, which has no graph.* reader.
- It logged UNKNOWN PROPERTY / NO SYNONYM and a STOP whose reason was base open: banked 0, remaining - (missing 1, bad 0, open keys 0) at 09:00:16 — about 13.5 s after the opener started the base attempt (09:00:02.7), i.e.
- This is the expected morning-of behaviour for a brand-new component: the opener writes a fixpacket.md, the lane agents adapt, and the base reopened CORRECT at 09:03:00.9.
- The ~2m44s gap was the entire cost of the day for this lane — the write-and-promote of one reader file.
- The SQLite "false second chain" pitfall — verified.

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-31/metadata-forensics.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-31/metadata-forensics.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
