# Metadata Forensics — Day 15: "A Word to the Wise" (lane: metadata-forensics)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0FDAD7E6A9774D09`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-15/metadata-forensics.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-15/metadata-forensics.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Metadata Forensics is a cumulative lane: every day adds one new file type / property, and the timed modes re-ask every earlier day's property on a fresh variant. The shipped solver is solvers/metadata-forensics/properties_strict.py — a strict wrapper over a stack of reader packs that answers a property plainly only when the fact *and* its answer format have been judged before, and returns None or an unsure labels.pick(...) otherwise. Day 15's twist, per drift.md / qdiff.json (produced by tools/qdiff.py at start): A new file type for this lane: .docx (OOXML). Extension docx had never been delivered to Metadata before (exts_new: ["docx"]). A new property: ooxml.external_relationship_targets, a

## Concept

Metadata Forensics is a cumulative lane: every day adds one new file type / property, and the timed modes re-ask every earlier day's property on a fresh variant. The shipped solver is solvers/metadata-forensics/properties_strict.py — a strict wrapper over a stack of reader packs that answers a property plainly only when the fact *and* its answer format have been judged before, and returns None or an unsure labels.pick(...) otherwise. Day 15's twist, per drift.md / qdiff.json (produced by tools/qdiff.py at start): A new file type for this lane: .docx (OOXML). Extension docx had never been delivered to Metadata before (exts_new: ["docx"]). A new property: ooxml.external_relationship_targets, a

## Objective

Reproduce the documented solution for Metadata Forensics — Day 15: "A Word to the Wise" (lane: metadata-forensics) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3a. The new field: external relationship targets of a `.docx
- 3a. The new field: external relationship targets of a `.docx` (command 2)
- 3a. The new field: external relationship targets of a `.docx` (command 3)
- 3b. The synthesis task: filenames in ascending SHA-256 order

## Tools

python, strings, file

## Phases

### analysis: 3a. The new field: external relationship targets of a `.docx`

A .docx is a Zip (OOXML / Open Packaging Conventions) package. Relationships live in *.rels XML parts: the package root _rels/.rels, and per-part rels like word/_rels/document.xml.rels. Each has a Target and, when it points outside the package, TargetMode="External". The internal relationships (the main document, the core-properties part) have no TargetMode (they default to Internal); the external ones are the hyperlinks / remote templates — "the document reaching somewhere it should not." Unzip

```bash
unzip -o document-15-001.docx -d docx_x        # or any zip tool
cat docx_x/word/_rels/document.xml.rels
```

**Expected:** Output for the base variant: The catch is the order.

### analysis: 3a. The new field: external relationship targets of a `.docx` (command 2)

A .docx is a Zip (OOXML / Open Packaging Conventions) package. Relationships live in *.rels XML parts: the package root _rels/.rels, and per-part rels like word/_rels/document.xml.rels. Each has a Target and, when it points outside the package, TargetMode="External". The internal relationships (the main document, the core-properties part) have no TargetMode (they default to Internal); the external ones are the hyperlinks / remote templates — "the document reaching somewhere it should not." Unzip

Documented artifact:
rId9  Target="https://example.test/evidence/d87ca62c5bb7"  TargetMode="External"
rId10 Target="https://example.test/control"                TargetMode="External"

**Expected:** Output for the base variant: The catch is the order.

### analysis: 3a. The new field: external relationship targets of a `.docx` (command 3)

A .docx is a Zip (OOXML / Open Packaging Conventions) package. Relationships live in *.rels XML parts: the package root _rels/.rels, and per-part rels like word/_rels/document.xml.rels. Each has a Target and, when it points outside the package, TargetMode="External". The internal relationships (the main document, the core-properties part) have no TargetMode (they default to Internal); the external ones are the hyperlinks / remote templates — "the document reaching somewhere it should not." Unzip

```python
import io, zipfile, json, xml.etree.ElementTree as ET
data = open("document-15-001.docx", "rb").read()
z = zipfile.ZipFile(io.BytesIO(data))
targets = []
for n in z.namelist():
    if not n.endswith(".rels"):
        continue
    for r in ET.fromstring(z.read(n)):
        if r.tag.rsplit("}", 1)[-1] == "Relationship" and (r.get("TargetMode") or "").lower() == "external":
            targets.append(r.get("Target"))
print("file order:", json.dumps(targets, separators=(",", ":")))
print("sorted    :", json.dumps(sorted(targets), separators=(",", ":")))
```

**Expected:** Output for the base variant: The catch is the order.

### analysis: 3b. The synthesis task: filenames in ascending SHA-256 order

Read the exact filename list out of the question text (after Files:), hash each file's full bytes, sort the names by digest ascending, and emit a compact JSON array: For the Time Trial variant this is ["camera-001.jpg","telemetry-agent-001.exe","evidence-note.txt","document-15-001.docx"] (variant-specific: each delivery's identity-file bytes differ, so the order changes per set — the Mastery log shows four distinct orders across its five sets, sets 2 and 5 happening to coincide).

```python
import hashlib, json, zipfile, os
z = zipfile.ZipFile("evidence.zip")
members = {os.path.basename(i.filename): z.read(i) for i in z.infolist() if not i.is_dir()}
names = ["evidence-note.txt","camera-001.jpg","telemetry-agent-001.exe","document-15-001.docx"]
order = [n for _, n in sorted((hashlib.sha256(members[n]).hexdigest(), n) for n in names)]
print(json.dumps(order, separators=(",", ":")))
```

**Expected:** shows four distinct orders across its five sets, sets 2 and 5 happening to coincide).

### analysis: 8. Reproduce offline

Work on a copy — never run tools in place on a saved attempt (tools/run.py, even --offline, rewrites files inside the folder). To replay the full solver against a saved attempt without touching the original, copy the attempt folder (as above) and run the repo's offline replay on the copy, e.g. It makes no Game Master request and compares the solver's output against the copy's key.json. Compare the printed answers with time_trial/key.json and the two conventions in §6.

```bash
REPO=~/huntress-ctf
PY="$REPO/.venv/bin/python"
SRC="$REPO/challenges/day-15/metadata-forensics-day-15-word-to-the-wise"
cp -R "$SRC" /tmp/md15 && cd /tmp/md15

# (a) Base: external relationship targets, sorted  — expect the sorted JSON array
"$PY" -I - members/document-15-001.docx <<'PY'
import sys, io, zipfile, json, xml.etree.ElementTree as ET
z = zipfile.ZipFile(io.BytesIO(open(sys.argv[1],"rb").read()))
t = [r.get("Target") for n in z.namelist() if n.endswith(".rels")
     for r in ET.fromstring(z.read(n))
     if r.tag.rsplit("}",1)[-1]=="Relationship" and (r.get("TargetMode") or "").lower()=="external"]
print(json.dumps(sorted(t), separators=(",", ":")))
PY

# (b) Time Trial: synthesis order  — expect filenames by ascending SHA-256
"$PY" -I - time_trial/artifact/evidence.zip <<'PY'
import sys, os, zipfile, hashlib, json
z = zipfile.ZipFile(sys.argv[1])
m = {os.path.basename(i.filename): z.read(i) for i in z.infolist() if not i.is_dir()}
names = ["evidence-note.txt","camera-001.jpg","telemetry-agent-001.exe","document-15-001.docx"]
print(json.dumps([n for _,n in sorted((hashlib.sha256(m[n]).hexdigest(), n) for n in names)],
                 separators=(",", ":")))
PY
```

**Expected:** output against the copy's key.

### analysis: 8. Reproduce offline (command 2)

Work on a copy — never run tools in place on a saved attempt (tools/run.py, even --offline, rewrites files inside the folder). To replay the full solver against a saved attempt without touching the original, copy the attempt folder (as above) and run the repo's offline replay on the copy, e.g. It makes no Game Master request and compares the solver's output against the copy's key.json. Compare the printed answers with time_trial/key.json and the two conventions in §6.

```bash
cd "$REPO"
"$PY" tools/preflight.py --replay /tmp/md15/time_trial \
    --solver solvers/metadata-forensics/properties_strict.py
```

**Expected:** output against the copy's key.

## Lessons Learned

- The only real cost was ordering. The bytes were easy; the two rejected/partial moments were both
- A single wrong answer in a batch sinks nothing extra here because the untimed base is probed one id
- Check first next time: for any new "list / JSON array" metadata property, probe sorted vs.
- OOXML internal vs external: the discriminator is TargetMode="External". Do not include the

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-15/metadata-forensics.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-15/metadata-forensics.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
