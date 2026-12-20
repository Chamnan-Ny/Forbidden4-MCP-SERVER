# AutoIt Takes Two (Day 12, Script Analysis lane)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8055BC63BDD84FEA`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-12/script-analysis.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-12/script-analysis.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt is the same for all three modes: Two inert AutoIt workflows arrived as a matched set, and each one carries half the story. Correlate them with everything you've proven so far, and decide which pairing is genuine and which is just going through the motions. No question asks about a pairing. The questions are the cumulative question set of the lane, one fixed set per specimen. The delivery. One evidence.zip (93,075 bytes, SHA-256 8fc31386...6c1215, variant-specific), an AES-encrypted zip with the password infected. It holds 99 files. Ninety-eight are named by questions; invoke-python-stage.ps1 is named by none. The stock unzip and Python's zipfile cannot read the AES entries; 7zz and pyzipper can. The questions. 855, each naming its file as evidence.zip -> . Every one has normalization: trim. By answer kind: 506 exact_text, 143 enum (the question lists its accepted values), 96 p

## Concept

Ninety-eight inert script specimens in thirteen file types, 855 questions. Day 12 added four AutoIt files (.au3) that carry their whole analysis plan in a tagged descriptor, the form Day 8 introduced, and the armed solver read all four plans with no new file. ("Armed" is the frozen copy of solvers/ and tools/ that the no-model opener, Layer 1, plays every lane from at 09:00; on this day it was tag , commit .) What cost the morning was something else: the judge re-worded 192 questions of the older components. The answers behind most of them did not move, but two words in the new texts ("Interpreter", "Classify") sent the shipped solver down the wrong branch for 66 ids. The lane closed at 09:0

## Objective

Reproduce the documented solution for AutoIt Takes Two (Day 12, Script Analysis lane) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3.2 The new component: four AutoIt files
- 3.2 The new component: four AutoIt files (command 2)
- 3.2 The new component: four AutoIt files (command 3)
- 3.3 The attack question on the older components

## Tools

python, file, git

## Phases

### analysis: 3.2 The new component: four AutoIt files

Each .au3 file is five lines: a comment, a constant, and a function that returns the constant. The comment and the constant hold the same payload, character for character, in all four files. The tag names the encoding, and each file uses a different one. All four decode with standard tools (tested on the copy): HEX is hex of the text, B64 is base64, HB64 is hex of base64, and FRAG is hex cut into 12-byte pieces (24 hex characters) joined by .. Each prints one line, a version-3 plan of fifteen ke

Documented artifact:
; HUNTRESS_ANALYSIS_V1:-
Global Const $descriptor_ = ""
Func build_plan_()
  Return $descriptor_
EndFunc

**Expected:** returns the constant.

### analysis: 3.2 The new component: four AutoIt files (command 2)

Each .au3 file is five lines: a comment, a constant, and a function that returns the constant. The comment and the constant hold the same payload, character for character, in all four files. The tag names the encoding, and each file uses a different one. All four decode with standard tools (tested on the copy): HEX is hex of the text, B64 is base64, HB64 is hex of base64, and FRAG is hex cut into 12-byte pieces (24 hex characters) joined by .. Each prints one line, a version-3 plan of fifteen ke

```bash
sed -n 's/^; HUNTRESS_ANALYSIS_V1:HEX-//p'  polyglot-autoit-benign-utility.au3 | xxd -r -p
sed -n 's/^; HUNTRESS_ANALYSIS_V1:B64-//p'  polyglot-autoit-downloader.au3     | base64 -d
sed -n 's/^; HUNTRESS_ANALYSIS_V1:HB64-//p' polyglot-autoit-launcher.au3       | xxd -r -p | base64 -d
sed -n 's/^; HUNTRESS_ANALYSIS_V1:FRAG-//p' polyglot-autoit-staged-chain.au3   | tr -d '.' | xxd -r -p
```

**Expected:** returns the constant.

### analysis: 3.2 The new component: four AutoIt files (command 3)

Each .au3 file is five lines: a comment, a constant, and a function that returns the constant. The comment and the constant hold the same payload, character for character, in all four files. The tag names the encoding, and each file uses a different one. All four decode with standard tools (tested on the copy): HEX is hex of the text, B64 is base64, HB64 is hex of base64, and FRAG is hex cut into 12-byte pieces (24 hex characters) joined by .. Each prints one line, a version-3 plan of fifteen ke

Documented artifact:
v=3|language=autoit|role=launcher|verdict=suspicious|attack=T1059|adapter=process_builder|
host_profile=standalone|obfuscation_profile=hex_base64|stage_profile=three_stage_decode_write_launch|
next_language=batch|stage_count=3|steps=decode_embedded,write_file,dispatch_process|
campaign_id=AUTOIT-02a74447|url=https://autoit-02a744470e.example.invalid/stage|
file_path=/tmp/huntress-autoit/.02a744470e2ca072.stage

**Expected:** returns the constant.

### exploitation: 3.3 The attack question on the older components

Plans of the older components (versions 1 and 2) state no attack, so the technique is read from the ordered steps. Today's rubric gives the same answers the judge accepted on Day 11: all 94 -attack ids and all 91 -role ids the two days share have the same accepted value in both keys. From the base key: "The file's interpreter" is T1059.007 for .js and .mjs, T1059.003 for .cmd/.bat, T1059.005 for .vbs, T1059.006 for .py, T1059.004 for .sh. The multi-stage chain that ends in dispatch_process holds

```bash
grep -o "Material_[0-9a-f]*='[0-9a-f]*'" host-context.sh | cut -d"'" -f2 | xxd -r -p
# v=1|steps=decode_configuration,return_configuration|adapter=readonly_configuration|stage_count=1|...
```

### analysis: 3.4 Batch: expansion and control

A Batch specimen keeps its plan in four fragments (set "item0=v=1|steps=...", or unquoted with the pipes escaped, set item0=v=1^|steps=...; the variable names differ per file). One statement joins them, and the two re-worded questions are about that statement only. Print the block between the separator label and the echo: Expansion is the literal form of the joining set: The echo(!x! line that follows uses delayed expansion in every one of the 36 Batch specimens of the day and is not the answer.

```bash
awk '/^:HUNTRESS_SEPARATOR_DONE/{p=1;next} /^echo\(/{p=0} p' host-context.cmd
# set "neutral_arithmetic=169f9e4b"
# call set "item9=%%item0%%%%item1%%%%item2%%%%item3%%"
```

### analysis: 8. Reproduce offline

Make no Game Master request, and never run a tool inside the saved attempt folder. Copy the attempts first, keeping the day and challenge folder names. These are the commands used for this write-up and run again by its fact-check, with only the scratch path changed. The lane solver on the three saved attempts. The command replays with whatever solvers/script-analysis/analyze.py the working tree holds. The output shown is that of the solver as played (analyze.py with the hook and day_patch.py), l

```bash
REPO=~/huntress-ctf
cd $REPO
mkdir -p /tmp/sa12/day-12
rsync -a --exclude 'fuzz-complex*' \
  challenges/day-12/script-analysis-day-12-autoit-workflow-pair /tmp/sa12/day-12/
W=/tmp/sa12/day-12/script-analysis-day-12-autoit-workflow-pair

for d in $W $W/time_trial $W/mastery; do
  PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -B tools/preflight.py --replay $d \
      --solver solvers/script-analysis/analyze.py 2>/dev/null \
    | .venv/bin/python -c 'import json,sys; o=json.load(sys.stdin); print(o["questions"], o["answered"], len(o["unsure"]), len(o["missing"]), o["equals_key"], o["seconds"])'
done
# 855 855 0 0 True 0.38
# 855 855 0 0 True 0.40
# 1710 1710 0 0 True 0.90
```

**Expected:** output shown is that of the solver as played (analyze.

### analysis: 8. Reproduce offline (command 2)

Make no Game Master request, and never run a tool inside the saved attempt folder. Copy the attempts first, keeping the day and challenge folder names. These are the commands used for this write-up and run again by its fact-check, with only the scratch path changed. The lane solver on the three saved attempts. The command replays with whatever solvers/script-analysis/analyze.py the working tree holds. The output shown is that of the solver as played (analyze.py with the hook and day_patch.py), l

```bash
mkdir -p /tmp/sa12/armed /tmp/sa12/empty
git archive  solvers | tar -x -C /tmp/sa12/armed
HUNTRESS_CHALLENGES=/tmp/sa12/empty PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -B \
    tools/preflight.py --replay $W --solver /tmp/sa12/armed/solvers/script-analysis/analyze.py 2>/dev/null \
  | .venv/bin/python -c 'import json,sys; o=json.load(sys.stdin); print(o["answered"], len(o["unsure"]), len(o["diffs"]), o["equals_key"])'
# 829 26 66 False
```

**Expected:** output shown is that of the solver as played (analyze.

### analysis: 8. Reproduce offline (command 3)

Make no Game Master request, and never run a tool inside the saved attempt folder. Copy the attempts first, keeping the day and challenge folder names. These are the commands used for this write-up and run again by its fact-check, with only the scratch path changed. The lane solver on the three saved attempts. The command replays with whatever solvers/script-analysis/analyze.py the working tree holds. The output shown is that of the solver as played (analyze.py with the hook and day_patch.py), l

```bash
mkdir -p /tmp/sa12/x && cd /tmp/sa12/x
7zz x -pinfected -y $W/artifact/evidence.zip >/dev/null
$REPO/.venv/bin/python -I - $W ")[1].strip(), []).append(q["id"])
decode = {"HEX": bytes.fromhex, "B64": base64.b64decode,
          "HB64": lambda p: base64.b64decode(bytes.fromhex(p)),
          "FRAG": lambda p: bytes.fromhex(p.replace(".", ""))}
field = {"campaign": "campaign_id", "file-path": "file_path", "obfuscation": "obfuscation_profile"}
same = total = files = 0
for name in sorted(glob.glob("*")):
    m = re.search(r"HUNTRESS_ANALYSIS_V1:([A-Z0-9]+)-(\S+)", open(name, errors="replace").read())
    if not m:
        continue
    files += 1
    plan = dict(kv.split("=", 1) for kv in decode[m.group(1)](m.group(2)).decode().split("|"))
    stem = ids[name][0].rsplit("-", 1)[0]            # the specimen's first id is -role
    for qid in ids[name]:
        tail = qid[len(stem) + 1:]
        value = plan[field.get(tail, tail.replace("-", "_"))]
        total += 1
        same += key[qid] == (value.replace(",", ">") if tail == "steps" else value)
print(files, "descriptor files;", same, "of", total, "answers equal the plan's field")
EOF
# 30 descriptor files; 330 of 330 answers equal the plan's field
```

**Expected:** output shown is that of the solver as played (analyze.

## Lessons Learned

- generic.answer() has a Day 7 rule: an attack question whose text holds the
- batch.field_of() tests \bClassify\b before expansion form, so both new
- The first idea for the fix was itself wrong once: for a descriptor whose
- notes.md says the for_once rule "was not shown by any variant today".

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-12/script-analysis.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-12/script-analysis.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
