# Seeing Double: Day 30, Metadata Forensics

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C6361A7AEF87DB3A`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-30/metadata-forensics.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-30/metadata-forensics.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (the same in every mode): The corpus is too large for manual browsing. Build a relationship map from exact identity, semantic identity, containment, and claimed provenance—then expose the fabricated cluster. The prompt covers more than the questions do. Every question is about exact identity only: identical SHA-256 digests. Delivered bytes (base). metadata-day-30-evidence.zip (SHA-256 876a4402…, variant-specific) is not encrypted and holds one member, cluster-001.zip (18,000 bytes). Inside that zip are 31 files: delivery-manifest.json, a JSON object ("schema": "huntress.artifact_delivery_manifest.v1") whose artifacts list gives, for each of the 30 other files, its id, filename, path, content_type, family, producer_id, size_bytes and sha256. In each family the -01 file names a real producer (text_template, structured_image or structured_zip) and -02 … -06 say producer_id: "duplicat

## Concept

Prompt (the same in every mode): The corpus is too large for manual browsing. Build a relationship map from exact identity, semantic identity, containment, and claimed provenance—then expose the fabricated cluster. The prompt covers more than the questions do. Every question is about exact identity only: identical SHA-256 digests. Delivered bytes (base). metadata-day-30-evidence.zip (SHA-256 876a4402…, variant-specific) is not encrypted and holds one member, cluster-001.zip (18,000 bytes). Inside that zip are 31 files: delivery-manifest.json, a JSON object ("schema": "huntress.artifact_delivery_manifest.v1") whose artifacts list gives, for each of the 30 other files, its id, filename, path, content_type, family, producer_id, size_bytes and sha256. In each family the -01 file names a real producer (text_template, structured_image or structured_zip) and -02 … -06 say producer_id: "duplicat

## Objective

Reproduce the documented solution for Seeing Double: Day 30, Metadata Forensics and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2.2 The rest of a timed set (35 questions)
- 7. Reproduce offline
- 7. Reproduce offline (command 2)

## Tools

python, file

## Phases

### analysis: 2.2 The rest of a timed set (35 questions)

The other 34 questions in a timed set come from earlier days, and each one asks for one property of one file in evidence.zip. Each was solved by hand in its own earlier write-up (writeups/day-NN/metadata-forensics.md). Here is what each one reads. The example values come from our Time Trial and are variant-specific. You can check the synthesis order by hand: That order is our Time Trial's key.json value for metadata-day-30-synthesis-sha256-order. The "What to read" column above summarises the ea

```bash
mkdir -p /tmp/d30tt && cd /tmp/d30tt && unzip -o -q /path/to/time_trial/artifact/evidence.zip
# the six file names come from the question text (variant-specific)
for f in evidence-note-145d1d.txt document-001.pdf shortcut-001.lnk collector-001.elf events-001.evtx cluster-001.zip
do shasum -a 256 "$f"; done | sort | awk '{print $2}'
# prints, one per line: document-001.pdf shortcut-001.lnk cluster-001.zip collector-001.elf
#                       evidence-note-145d1d.txt events-001.evtx
```

### analysis: 7. Reproduce offline

None of this makes a Game Master request. Always work on a copy, because tools/run.py, even with --offline, rewrites files inside an attempt folder. Step 2 depends on solvers/metadata-forensics/day_patch_live.py and the two accepted keys in conventions.json. Once the patch is folded into a shipped reader, the same command replays without it. To derive the answer by hand from the bytes, use this independent script. It does not depend on the solver: All 16 saved clusters (the base, the Time Trial

```bash
cd ~/huntress-ctf

# 1. Copy the saved attempt (base, with time_trial/ and mastery/ beneath it).
rm -rf /tmp/d30meta
cp -R challenges/day-30/metadata-forensics-day-30-seeing-double /tmp/d30meta

# 2. Replay the solver (properties_strict.py + the promoted day_patch_live.py + the seed's accepted names).
#    The replay prints one JSON object; the one-liner shows questions, answered, missing, unsure,
#    equals_key and seconds.
for d in /tmp/d30meta /tmp/d30meta/time_trial /tmp/d30meta/mastery; do
  .venv/bin/python tools/preflight.py --replay "$d" \
      --solver solvers/metadata-forensics/properties_strict.py 2>/dev/null \
    | .venv/bin/python -c 'import json,sys; j=json.load(sys.stdin); print(j["questions"], j["answered"], len(j["missing"]), len(j["unsure"]), j["equals_key"], j["seconds"])'
done
#   1 1 0 0 True 0.055
#   35 35 0 0 True 0.114
#   490 490 0 0 True 0.675        (seconds vary with machine load)
```

### analysis: 7. Reproduce offline (command 2)

None of this makes a Game Master request. Always work on a copy, because tools/run.py, even with --offline, rewrites files inside an attempt folder. Step 2 depends on solvers/metadata-forensics/day_patch_live.py and the two accepted keys in conventions.json. Once the patch is folded into a shipped reader, the same command replays without it. To derive the answer by hand from the bytes, use this independent script. It does not depend on the solver: All 16 saved clusters (the base, the Time Trial

```bash
cat > /tmp/d30groups.py = 2]
    return json.dumps(sorted(dup), separators=(",", ":"))

outer = zipfile.ZipFile(sys.argv[1])
inner = sys.argv[2] if len(sys.argv) > 2 else None
if inner:                                          # Mastery: evidence-NN.zip inside the bundle
    outer = zipfile.ZipFile(io.BytesIO(outer.read(inner)))
print(groups(outer.read("cluster-001.zip")))
PY

cd /tmp/d30meta
P=~/huntress-ctf/.venv/bin/python
$P -I /tmp/d30groups.py artifact/metadata-day-30-evidence.zip
$P -I /tmp/d30groups.py time_trial/artifact/evidence.zip
$P -I /tmp/d30groups.py mastery/artifact/metadata-forensics-day-30-seeing-double-mastery.zip evidence-04.zip
# Each line equals the matching key.json value, for example set 4 (variant-specific):
#   [["cobalt-47","yarrow-37"],["drift-12","ember-94","estuary-96","obsidian-62"]]
```

## Lessons Learned

- About three minutes were lost because the order was learned on a sorted base. The base accepted
- The bisect ran under the request governor. The log shows seven waits, about 123 s in all, for the untimed
- The proposer's guesses did not fit the question. It offered single-digest arrays on the base and the
- Watch for same-size decoys. In 15 of the 16 saved clusters, grouping by size gives a different answer from
- The prompt is broader than the question. The prompt also speaks of "semantic identity, containment, and
- Check first next time: for a JSON array of names from a container, try the stem rendering (no

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-30/metadata-forensics.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-30/metadata-forensics.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
