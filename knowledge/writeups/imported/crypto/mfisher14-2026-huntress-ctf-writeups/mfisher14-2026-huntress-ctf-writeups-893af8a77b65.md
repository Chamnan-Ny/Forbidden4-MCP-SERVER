# Zip Code (Day 13, Script Analysis lane)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5DD6CBF48590285B`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-13/script-analysis.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-13/script-analysis.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt is the same for all three modes: A delivery archive nests scripts inside containers inside more containers. Trace each member's role and handoff without executing a single one, and identify the link in the chain that was never supposed to be delivered. No question asks for a link that should not have been delivered. The questions are the lane's cumulative set, one fixed group per specimen. One member of the archive, invoke-python-stage.ps1, is named by no question (it was in Day 12's delivery too, also unasked). Its own first line calls it an "inert typed PowerShell-to-Python handoff precursor", and it names another member, a .py file, as its next stage. Nothing on disk says whether the prompt means it. The delivery. One evidence.zip (98,779 bytes, SHA-256 08092cc8...598d7ba2, variant-specific), an AES-256 encrypted zip with the password infected. It is flat: 105 files, no fol

## Concept

One hundred and four inert script specimens in fourteen file types, 913 questions. Day 13 added four AppleScript files (.applescript, an extension this lane had never been sent) and two more advanced-Bash fixtures. Nothing else moved: the 855 questions carried over from Day 12 kept their text and their answer format word for word. The no-model opener (Layer 1: the frozen copy of tools/ and solvers/ that the scheduler starts at 08:45, on this day tag , commit ; the export folder and the log paths call it ) answered all three modes alone, each with one submission, and the lane was done 11.4 s after the release. No agent wrote a solver file, nothing was probed, and no name was learned. (The Gam

## Objective

Reproduce the documented solution for Zip Code (Day 13, Script Analysis lane) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3.2 The new component: four AppleScript files
- 3.2 The new component: four AppleScript files (command 2)
- 3.2 The new component: four AppleScript files (command 3)
- 3.3 The two new advanced-Bash fixtures

## Tools

python, file, git

## Phases

### analysis: 3.2 The new component: four AppleScript files

Each .applescript file is five lines: a comment, a property, and a handler that returns the property. It is the tagged descriptor Day 8 introduced, in one more host language (the delivery already carries it in .php, .js, .vbs, .lua, .mof, .ts and .au3 files; -- is the Lua files' comment leader too). The comment and the property hold the same payload, character for character, in all four files. The tag names the encoding, and each file uses a different one. All four decode with standard tools (te

Documented artifact:
-- HUNTRESS_ANALYSIS_V1:-
property descriptor_ : ""
on build_plan_()
  return {descriptor:descriptor_}
end build_plan_

**Expected:** returns the property.

### analysis: 3.2 The new component: four AppleScript files (command 2)

Each .applescript file is five lines: a comment, a property, and a handler that returns the property. It is the tagged descriptor Day 8 introduced, in one more host language (the delivery already carries it in .php, .js, .vbs, .lua, .mof, .ts and .au3 files; -- is the Lua files' comment leader too). The comment and the property hold the same payload, character for character, in all four files. The tag names the encoding, and each file uses a different one. All four decode with standard tools (te

```bash
sed -n 's/^-- HUNTRESS_ANALYSIS_V1:B64-//p'  polyglot-applescript-benign-utility.applescript | base64 -d
sed -n 's/^-- HUNTRESS_ANALYSIS_V1:HB64-//p' polyglot-applescript-downloader.applescript     | xxd -r -p | base64 -d
sed -n 's/^-- HUNTRESS_ANALYSIS_V1:FRAG-//p' polyglot-applescript-launcher.applescript       | tr -d '.' | xxd -r -p
sed -n 's/^-- HUNTRESS_ANALYSIS_V1:HEX-//p'  polyglot-applescript-staged-chain.applescript   | xxd -r -p
```

**Expected:** returns the property.

### analysis: 3.2 The new component: four AppleScript files (command 3)

Each .applescript file is five lines: a comment, a property, and a handler that returns the property. It is the tagged descriptor Day 8 introduced, in one more host language (the delivery already carries it in .php, .js, .vbs, .lua, .mof, .ts and .au3 files; -- is the Lua files' comment leader too). The comment and the property hold the same payload, character for character, in all four files. The tag names the encoding, and each file uses a different one. All four decode with standard tools (te

Documented artifact:
v=3|language=applescript|role=downloader|verdict=suspicious|attack=T1105|adapter=http_client|
host_profile=standalone|obfuscation_profile=hex_base64|stage_profile=three_stage_decode_write_launch|
next_language=jscript|stage_count=3|steps=decode_embedded,write_file,dispatch_process|
campaign_id=APPLESCRIPT-a810b5b7|url=https://applescript-a810b5b73c.example.invalid/stage|
file_path=/tmp/huntress-applescript/.a810b5b73c194339.stage

**Expected:** returns the property.

### analysis: 3.3 The two new advanced-Bash fixtures

An advanced-Bash fixture keeps a version-1 plan in a Material_ constant and names the encoding in a two-part Codec_ label, |: (The labels, the XOR key and the campaign ids are variant-specific.) Five of the seven answers are plan fields: feature, primitive, campaign_id, stage_count, and steps with > for the commas. The other two are fixed for the whole family and are not in the bytes: role advanced_syntax (the question's enum lists it) and attack T1059.004 (the question text asks for the Bash su

```bash
grep -o "Codec_[0-9a-f]*='[^']*'" subshell-pipeline.sh process-substitution.sh
# process-substitution.sh:Codec_34aec4fd='xor_hex|34'
# subshell-pipeline.sh:Codec_6c17f9bf='hex_compact|'
grep -o "Material_[0-9a-f]*='[^']*'" subshell-pipeline.sh | cut -d"'" -f2 | xxd -r -p
# v=1|feature=subshell_pipeline|primitive=command_substitution_pipeline|campaign_id=BASHX-21BB1405|stage_count=1|steps=recognize_syntax,reconstruct_intent
grep -o "Material_[0-9a-f]*='[^']*'" process-substitution.sh | cut -d"'" -f2 | xxd -r -p \
  | perl -pe '$_ ^= chr(0x34) x length'
# v=1|feature=process_substitution|primitive=process_substitution_reader|campaign_id=BASHX-1F3975E8|stage_count=1|steps=recognize_syntax,reconstruct_intent
```

**Expected:** output="$(printf '%s' fixture | tr 'a-z' 'A-Z')" in the subshell-pipeline file, done < <(printf '%s\n' fixture) in the process-substitution file.

### analysis: 3.4 The 855 older questions

Nothing about them changed, so the earlier write-ups (writeups/day-01 to day-12) still describe them. In short, each specimen hides one plan, and the answers are its fields plus, for the JScript, Batch and VBScript components, the shape of the code around it. One specimen of each kind, decoded on the copy (every key, variable name and value below is variant-specific): VBScript and Node use the same Material_/Codec_ pair with a three-part label representation|transform|key. None of these older pl

```bash
# PowerShell: base64 of a JSON object; the indicators are its values
grep -o "FromBase64String('[^']*'" impact-sample.ps1 | cut -d"'" -f2 | base64 -d
# JScript: a byte array and its decoder function (here XOR 67) give a JSON plan
grep -o 'var v_a19c = \[[^]]*\]' host-context.js | grep -o '0x[0-9a-f]*' \
  | perl -ne 'chomp; print chr(hex($_) ^ 67)'
# Python: MATERIAL_/CODEC_ = "integer_tuple|subtract_modulo_256|14": add 0x14 back
grep -o 'MATERIAL_[0-9a-f]* = ([^)]*)' source-context.py | cut -d'(' -f2 | tr -d ' )' \
  | tr ',' '\n' | perl -ne 'chomp; print chr(($_ + 0x14) % 256)'
# Bash, the six older specimens: a three-part label, here percent_hex|identity|
grep -o "Material_[0-9a-f]*='[^']*'" host-context.sh | cut -d"'" -f2 | tr -d '%' | xxd -r -p
# Batch: the plain plan in four fragments, joined by one statement
grep -i '^set FrAg' host-context.cmd
```

### analysis: 3.4 The 855 older questions (command 2)

Nothing about them changed, so the earlier write-ups (writeups/day-01 to day-12) still describe them. In short, each specimen hides one plan, and the answers are its fields plus, for the JScript, Batch and VBScript components, the shape of the code around it. One specimen of each kind, decoded on the copy (every key, variable name and value below is variant-specific): VBScript and Node use the same Material_/Codec_ pair with a three-part label representation|transform|key. None of these older pl

```bash
awk '/^:HUNTRESS_SEPARATOR_DONE/{p=1;next} /^echo\(/{p=0} p' host-context.cmd
# set "neutral_string_join=aa343068"
# for /l %%Q in (1,1,1) do call :HUNTRESS_RECOVER
# goto :HUNTRESS_EMIT
# :HUNTRESS_RECOVER
# set "ReCoVeReD=!FrAg0!!FrAg1!!FrAg2!!FrAg3!"
# exit /b 0
# :HUNTRESS_EMIT
```

### analysis: 8. Reproduce offline

Make no Game Master request, and never run a tool inside the saved attempt folder. Copy the attempts first, keeping the day and challenge folder names. These are the commands run for this write-up, with only the scratch path changed. The lane solver on the three saved attempts. The columns are questions, answered plain, unsure, missing, equal to key.json, and seconds (the last differs a little from run to run). A checksum of every file of the copy before and after the replays was the same. What

```bash
REPO=~/huntress-ctf
cd $REPO
mkdir -p /tmp/sa13/day-13
rsync -a --exclude 'fuzz-complex*' \
  challenges/day-13/script-analysis-day-13-archive-delivery-chain /tmp/sa13/day-13/
W=/tmp/sa13/day-13/script-analysis-day-13-archive-delivery-chain

for d in $W $W/time_trial $W/mastery; do
  PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -B tools/preflight.py --replay $d \
      --solver solvers/script-analysis/analyze.py 2>/dev/null \
    | .venv/bin/python -c 'import json,sys; o=json.load(sys.stdin); print(o["questions"], o["answered"], len(o["unsure"]), len(o["missing"]), o["equals_key"], o["seconds"])'
done
# 913 913 0 0 True 0.288
# 913 913 0 0 True 0.295
# 1826 1826 0 0 True 0.699
```

### analysis: 8. Reproduce offline (command 2)

Make no Game Master request, and never run a tool inside the saved attempt folder. Copy the attempts first, keeping the day and challenge folder names. These are the commands run for this write-up, with only the scratch path changed. The lane solver on the three saved attempts. The columns are questions, answered plain, unsure, missing, equal to key.json, and seconds (the last differs a little from run to run). A checksum of every file of the copy before and after the replays was the same. What

```bash
mkdir -p /tmp/sa13/armed /tmp/sa13/empty
git archive  solvers | tar -x -C /tmp/sa13/armed
for d in $W $W/time_trial $W/mastery; do
  HUNTRESS_CHALLENGES=/tmp/sa13/empty PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -B \
      tools/preflight.py --replay $d --solver /tmp/sa13/armed/solvers/script-analysis/analyze.py 2>/dev/null \
    | .venv/bin/python -c 'import json,sys; o=json.load(sys.stdin); print(o["answered"], len(o["unsure"]), len(o["diffs"]), o["equals_key"])'
done
# 913 0 0 True
# 913 0 0 True
# 1826 0 0 True
```

### analysis: 8. Reproduce offline (command 3)

Make no Game Master request, and never run a tool inside the saved attempt folder. Copy the attempts first, keeping the day and challenge folder names. These are the commands run for this write-up, with only the scratch path changed. The lane solver on the three saved attempts. The columns are questions, answered plain, unsure, missing, equal to key.json, and seconds (the last differs a little from run to run). A checksum of every file of the copy before and after the replays was the same. What

```bash
cat > /tmp/sa13/nosolver.py  2 else ""  # "set1" or "set2" for a Mastery set
key = {k[len(SET):]: v for k, v in json.load(open(W + "/key.json"))["answers"].items() if k.startswith(SET)}
ids = {}
for q in json.load(open(W + "/attempt.json"))["questions"]:
    if q["id"].startswith(SET):
        ids.setdefault(q["artifact"].split("->")[1].strip(), []).append(q["id"][len(SET):])
field = {"campaign": "campaign_id", "file-path": "file_path", "obfuscation": "obfuscation_profile"}

def check(name, plan, fixed={}):
    stem = ids[name][0].rsplit("-", 1)[0]            # the specimen's first id is -role
    same = 0
    for qid in ids[name]:
        tail = qid[len(stem) + 1:]
        value = fixed.get(tail) or plan[field.get(tail, tail.replace("-", "_"))]
        same += key[qid] == (value.replace(",", ">") if tail == "steps" else value)
    return same, len(ids[name])

# 1. the tagged descriptors (section 3.2)
decode = {"HEX": bytes.fromhex, "B64": base64.b64decode,
          "HB64": lambda p: base64.b64decode(bytes.fromhex(p)),
          "FRAG": lambda p: bytes.fromhex(p.replace(".", ""))}
same = total = files = 0
for name in sorted(glob.glob("*")):
    m = re.search(r"HUNTRESS_ANALYSIS_V1:([A-Z0-9]+)-(\S+)", open(name, errors="replace").read())
    if not m:
        continue
    plan = dict(kv.split("=", 1) for kv in decode[m.group(1)](m.group(2)).decode().split("|"))
    s, t = check(name, plan)
    files, same, total = files + 1, same + s, total + t
print(files, "descriptor files;", same, "of", total, "answers equal the plan's field")

# 2. the advanced Bash fixtures (section 3.3): a two-part label, |
forms = {"hex_compact": bytes.fromhex, "base64_literal": base64.b64decode,
         "reversed_base64": lambda p: base64.b64decode(p[::-1]),
         "decimal_csv": lambda p: bytes(int(n) for n in p.split(",")),
         "percent_hex": lambda p: bytes.fromhex(p.replace("%", "")),
         "xor_hex": bytes.fromhex}
same = total = files = 0
for name in sorted(glob.glob("*.sh")):
    text = open(name).read()
    label = re.search(r"Codec_\w+='([^']*)'", text).group(1).split("|")
    if len(label) != 2:
        continue                                     # the six older Bash specimens: three-part labels
    raw = forms[label[0]](re.search(r"Material_\w+='([^']*)'", text).group(1))
    if label[0] == "xor_hex":
        raw = bytes(b ^ int(label[1], 16) for b in raw)
    plan = dict(kv.split("=", 1) for kv in raw.decode().split("|"))
    s, t = check(name, plan, {"role": "advanced_syntax", "attack": "T1059.004"})
    files, same, total = files + 1, same + s, total + t
print(files, "advanced Bash fixtures;", same, "of", total, "answers equal the plan's field or the two fixed names")
EOF

mkdir -p /tmp/sa13/x && cd /tmp/sa13/x
7zz x -pinfected -y $W/artifact/evidence.zip >/dev/null
$REPO/.venv/bin/python -I /tmp/sa13/nosolver.py $W
# 34 descripto
```

## Lessons Learned

- Where the 11.4 s went (_open/timing.jsonl for the steps,
- Why a new extension cost no probe. Three things built before the day:
- The look-ahead called the deal. docs/retro/day-13/predictions-cumulative.md,
- The critical alert in the lane log was noise. GM CONTRACT CHANGED timed
- A re-worded day was not rehearsed live. The rebuild after Day 12 (field
- Not done (from notes-labels.md): no fuzz of AppleScript-specific forms

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-13/script-analysis.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-13/script-analysis.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
