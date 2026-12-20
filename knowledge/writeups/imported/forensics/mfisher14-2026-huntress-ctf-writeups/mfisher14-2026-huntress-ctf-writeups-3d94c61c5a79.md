# Seven-Zip, No Relation (Day 7, Metadata Forensics)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-455543DFE67CAC82`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-07/metadata-forensics.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-07/metadata-forensics.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `registry_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

All times are Eastern (UTC-4) on 2026-10-07, on this Mac's clock unless they are marked "server". The opener saw Day 7 in the challenge list at 09:00:00 (challenges/_logs/opener.log: "the listing was sent -0.99 s and seen +0.51 s from the release"). The Game Master's name string for all three is Seven-Zip, No Relation with a magnifying-glass emoji in front. All three results are CORRECT as returned. "Ours solved" is the at time of the CORRECT row in each attempt's verdicts.jsonl, taken when the judge's answer arrived. The lane's stream in challenges/day-07/_open/status.jsonl agrees: BASE_CORRECT at 09:00:21, TT_CORRECT at 09:00:24, DONE at 09:00:26. The saved responses carry no points and no pending field, so the points column is the event's stated value per mode, not something read from a saved file; confirm it in CourseStack. No first-solve time is on disk: there is no Day 7 folder und

## Concept

All times are Eastern (UTC-4) on 2026-10-07, on this Mac's clock unless they are marked "server". The opener saw Day 7 in the challenge list at 09:00:00 (challenges/_logs/opener.log: "the listing was sent -0.99 s and seen +0.51 s from the release"). The Game Master's name string for all three is Seven-Zip, No Relation with a magnifying-glass emoji in front. All three results are CORRECT as returned. "Ours solved" is the at time of the CORRECT row in each attempt's verdicts.jsonl, taken when the judge's answer arrived. The lane's stream in challenges/day-07/_open/status.jsonl agrees: BASE_CORRECT at 09:00:21, TT_CORRECT at 09:00:24, DONE at 09:00:26. The saved responses carry no points and no pending field, so the points column is the event's stated value per mode, not something read from a saved file; confirm it in CourseStack. No first-solve time is on disk: there is no Day 7 folder und

## Objective

Reproduce the documented solution for Seven-Zip, No Relation (Day 7, Metadata Forensics) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- 3. The solve path by hand (command 2)
- 3. The solve path by hand (command 3)
- 4. How the solver does it

## Tools

python, file, git

## Phases

### exploitation: 3. The solve path by hand

Work on a copy, never in the saved attempt: Step 1. Check the delivery and unpack one level. The SHA-256 must match attempt.json. The delivery holds one member, the zip the question is about (deflated inside it, 410 bytes unpacked on our base). Do not unpack that one: the question is about the archive as a file, not about what it contains. unzip -lv lists two stored (uncompressed) members of 48 bytes, room-01/item-1.txt and room-02/item-1.txt, with the same CRC-32 fcabc922; each holds one line,

```bash
REPO=~/huntress-ctf
ID=metadata-forensics-day-07-seven-zip-no-relation
rm -rf /tmp/mdf-day07 && cp -R $REPO/challenges/day-07/$ID /tmp/mdf-day07
mkdir -p /tmp/mdf-day07/x && cd /tmp/mdf-day07/x
```

### exploitation: 3. The solve path by hand (command 2)

Work on a copy, never in the saved attempt: Step 1. Check the delivery and unpack one level. The SHA-256 must match attempt.json. The delivery holds one member, the zip the question is about (deflated inside it, 410 bytes unpacked on our base). Do not unpack that one: the question is about the archive as a file, not about what it contains. unzip -lv lists two stored (uncompressed) members of 48 bytes, room-01/item-1.txt and room-02/item-1.txt, with the same CRC-32 fcabc922; each holds one line,

```bash
shasum -a 256 ../artifact/metadata-day-07-evidence.zip
unzip -o -q ../artifact/metadata-day-07-evidence.zip -d base
unzip -lv base/evidence-drop-001.zip
```

### exploitation: 3. The solve path by hand (command 3)

Work on a copy, never in the saved attempt: Step 1. Check the delivery and unpack one level. The SHA-256 must match attempt.json. The delivery holds one member, the zip the question is about (deflated inside it, 410 bytes unpacked on our base). Do not unpack that one: the question is about the archive as a file, not about what it contains. unzip -lv lists two stored (uncompressed) members of 48 bytes, room-01/item-1.txt and room-02/item-1.txt, with the same CRC-32 fcabc922; each holds one line,

```bash
xxd -s -22 base/evidence-drop-001.zip
# 00000184: 504b 0506 0000 0000 0200 0200 9200 0000  PK..............
# 00000194: f200 0000 0000                           ......
```

### exploitation: 4. How the solver does it

Three files in solvers/metadata-forensics/, plain Python with no dependency outside the standard library and the repo: properties_strict.py (2,228 lines) is the lane's solver, the strict registry of property names described in the Day 6 write-up. It is byte-identical to the copy in the armed export the opener ran (/). file_properties.py (479 lines), the Day 1 to 4 solver, imported for its parsers and its choice of file. Also unchanged. day_patch.py (113 lines), the only file written for Day 7: a

```python
@prop("zip.eocd_entry_count", fmt="integer")
def _eocd_entries(n, d):
    """The entry total the end-of-central-directory record states, which is a field of its own:
    zip.entry_count counts the central directory headers that are there."""
    if not _zip(d):
        return None
    at = d.rfind(b"PK\x05\x06")
    if at < 0 or len(d) < at + 22:
        raise Unknown("no end-of-central-directory record")
    total, comment = struct.unpack("<H", d[at + 10:at + 12])[0], struct.unpack("<H", d[at + 20:at + 22])[0]
    if at + 22 + comment != len(d) or total == 0xFFFF:  # a signature inside the comment, or ZIP64
        raise Unknown("the end-of-central-directory record is not the plain last record of the file")
    return total
```

**Expected:** returned None.

### exploitation: 4. How the solver does it (command 2)

Three files in solvers/metadata-forensics/, plain Python with no dependency outside the standard library and the repo: properties_strict.py (2,228 lines) is the lane's solver, the strict registry of property names described in the Day 6 write-up. It is byte-identical to the copy in the armed export the opener ran (/). file_properties.py (479 lines), the Day 1 to 4 solver, imported for its parsers and its choice of file. Also unchanged. day_patch.py (113 lines), the only file written for Day 7: a

```python
NEW = {
    # EOCD offset 10: total number of entries in the central directory (the registered reader).
    "zip.eocd_total_entries": (M.lookup("zip.eocd_entry_count").fn, "integer"),
}
```

**Expected:** returned None.

### analysis: 8. Reproduce offline

Every command below works on a copy under /tmp and makes no Game Master request. tools/preflight.py --replay only reads the attempt, but it needs the copy to sit under a day-NN// path to find the lane's solver. To see the answer before and after the judge accepted integer, and without the patch, call solve_set the way the runner does. HUNTRESS_CHALLENGES pointed at an empty folder hides the runtime ledger, and the mask (honoured only with HUNTRESS_TESTING=1) hides the seed's accepted name: The s

```bash
REPO=~/huntress-ctf
ID=metadata-forensics-day-07-seven-zip-no-relation
rm -rf /tmp/mdf-replay7 && mkdir -p /tmp/mdf-replay7/day-07
cp -R $REPO/challenges/day-07/$ID /tmp/mdf-replay7/day-07/
cd /tmp/mdf-replay7

# Replay each mode against its key.json: "answered" 1, 1 and 2, "unsure" [], "equals_key" true, exit 0.
# solver_stderr shows the UNKNOWN PROPERTY page and "answered by day_patch.py" per id.
for m in "" /time_trial /mastery; do
  $REPO/.venv/bin/python $REPO/tools/preflight.py --replay /tmp/mdf-replay7/day-07/$ID$m
done

# Coverage with the patch: "covered (zip.eocd_total_entries)", exit 0.
$REPO/.venv/bin/python $REPO/solvers/metadata-forensics/properties_strict.py --coverage day-07/$ID/attempt.json
# The armed export (no day_patch.py beside it): "property zip.eocd_total_entries is not registered ...", exit 1.
$REPO/.venv/bin/python /solvers/metadata-forensics/properties_strict.py \
  --coverage day-07/$ID/attempt.json
```

**Expected:** output is the unsure answer the resumed verify.

### analysis: 8. Reproduce offline (command 2)

Every command below works on a copy under /tmp and makes no Game Master request. tools/preflight.py --replay only reads the attempt, but it needs the copy to sit under a day-NN// path to find the lane's solver. To see the answer before and after the judge accepted integer, and without the patch, call solve_set the way the runner does. HUNTRESS_CHALLENGES pointed at an empty folder hides the runtime ledger, and the mask (honoured only with HUNTRESS_TESTING=1) hides the seed's accepted name: The s

```bash
mkdir -p /tmp/mdf-empty
cat > /tmp/mdf-replay7/ask.py  {i.filename}": z.read(i) for i in z.infolist()}}
q = dict(att["questions"][0], qid=att["answer_ids"][0], answer_id=att["answer_ids"][0])
q["member"] = q["artifact"].split("-> ")[-1]
print(ps.solve_set([q], files, {"set": 1, "delivery_name": dname, "delivery": blob, "attempt": att}))
EOF
A=day-07/$ID
Z=$A/artifact/metadata-day-07-evidence.zip
$REPO/.venv/bin/python -I ask.py $REPO/solvers/metadata-forensics/properties_strict.py $A/attempt.json $Z 2>/dev/null
# {'d07-zip-001-zip-eocd-total-entries': '2'}
HUNTRESS_CHALLENGES=/tmp/mdf-empty HUNTRESS_TESTING=1 HUNTRESS_LEDGER_MASK=metadata.format/zip.eocd_total_entries \
  $REPO/.venv/bin/python -I ask.py $REPO/solvers/metadata-forensics/properties_strict.py $A/attempt.json $Z 2>/dev/null
# {'d07-zip-001-zip-eocd-total-entries': '??{"k":"metadata.format/zip.eocd_total_entries","o":[["integer","2"]]}'}
$REPO/.venv/bin/python -I ask.py /solvers/metadata-forensics/properties_strict.py \
  $A/attempt.json $Z 2>/dev/null
# {'d07-zip-001-zip-eocd-total-entries': None}
```

**Expected:** output is the unsure answer the resumed verify.

## Lessons Learned

- A new name for a fact the solver already read cost about 19 seconds on the base. The opener stopped the
- About 2 of those seconds were the clock lock. The resumed verify.py started at 09:00:19 and waited for
- A live day_patch.py does not reach Layer 1. The opener loads properties_strict.py from the armed
- Read the triage page for a registered fact with the same meaning. UNKNOWN PROPERTY is followed by every
- Claim versus count. The prompt points at archives whose stated total disagrees with their contents.
- "Empty space." No delivered zip had a gap, a comment, padding or directory entries. If one does,

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-07/metadata-forensics.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-07/metadata-forensics.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
