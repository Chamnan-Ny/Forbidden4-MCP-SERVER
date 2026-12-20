# Trust the Process (Day 14, Script Analysis lane)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-371A54904A24B952`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-14/script-analysis.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-14/script-analysis.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt is the same for all three modes: An MSBuild project looks like routine build plumbing until you follow its properties into its targets. Recover the property and target flow, compare it with earlier execution chains, and find where a trusted toolchain is doing untrusted work. No question asks where the toolchain does untrusted work, and the four project files hold nothing that would (section 3.2). As on the six days before, the prompt names a theme the questions do not ask. The questions are the lane's cumulative set, one fixed group per specimen. One member, invoke-python-stage.ps1 (the "inert typed PowerShell-to-Python handoff precursor" of earlier days), is again named by no question. The delivery. One evidence.zip (103,827 bytes, SHA-256 98b76389...af0e07c6d, variant-specific), an AES-256 encrypted zip with the password infected. It is flat: 111 files, no folder and no arch

## Concept

One hundred and eleven inert script files in fifteen file types (110 of them asked about), 971 questions. Day 14 added four MSBuild project files (.proj, an extension this lane had never been sent) and two more advanced-Bash fixtures. Nothing else moved: the 913 questions carried over from Day 13 kept their text and their answer format word for word. The no-model opener (Layer 1: the frozen copy of tools/ and solvers/ that the scheduler starts at 08:45; on this day tag , commit , which the export folder and the log paths call ) answered all three modes alone, each with one submission, and the lane's handoff said DONE 11.4 s after the release. No agent wrote a solver file, nothing was probed,

## Objective

Reproduce the documented solution for Trust the Process (Day 14, Script Analysis lane) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3.2 The new component: four MSBuild project files
- 3.2 The new component: four MSBuild project files (command 2)
- 3.2 The new component: four MSBuild project files (command 3)
- 3.3 The two new advanced-Bash fixtures

## Tools

python, file, git

## Phases

### analysis: 3.2 The new component: four MSBuild project files

Each .proj file is three lines: an XML declaration, an XML comment, and the whole project on one line. Laid out for the page: "Follow its properties into its targets", as the prompt puts it: the one property, HuntressDescriptor, carries the payload, and the one target, Analyze, does nothing but log a low-importance message. There is no UsingTask, no inline task factory and no Exec in any of the four files in any of the four variants, so building the project would run nothing. It is the tagged de

Documented artifact:

- -->

### analysis: 3.2 The new component: four MSBuild project files (command 2)

Each .proj file is three lines: an XML declaration, an XML comment, and the whole project on one line. Laid out for the page: "Follow its properties into its targets", as the prompt puts it: the one property, HuntressDescriptor, carries the payload, and the one target, Analyze, does nothing but log a low-importance message. There is no UsingTask, no inline task factory and no Exec in any of the four files in any of the four variants, so building the project would run nothing. It is the tagged de

```bash
sed -n 's/^$/\1/p' polyglot-msbuild_xml-benign-utility.proj | xxd -r -p | base64 -d; echo
sed -n 's/^$/\1/p' polyglot-msbuild_xml-downloader.proj     | tr -d '.' | xxd -r -p; echo
sed -n 's/^$/\1/p'  polyglot-msbuild_xml-launcher.proj       | xxd -r -p; echo
sed -n 's/^$/\1/p'  polyglot-msbuild_xml-staged-chain.proj   | base64 -d; echo
```

### analysis: 3.2 The new component: four MSBuild project files (command 3)

Each .proj file is three lines: an XML declaration, an XML comment, and the whole project on one line. Laid out for the page: "Follow its properties into its targets", as the prompt puts it: the one property, HuntressDescriptor, carries the payload, and the one target, Analyze, does nothing but log a low-importance message. There is no UsingTask, no inline task factory and no Exec in any of the four files in any of the four variants, so building the project would run nothing. It is the tagged de

Documented artifact:
v=3|language=msbuild_xml|role=downloader|verdict=suspicious|attack=T1105|adapter=http_client|
host_profile=standalone|obfuscation_profile=fragmented_hex|stage_profile=cross_language_handoff|
next_language=jscript|stage_count=3|steps=profile_host,decode_configuration,dispatch_language|
campaign_id=MSBUILD_XML-d5e100e6|url=https://msbuild_xml-d5e100e69e.example.invalid/stage|
file_path=/tmp/huntress-msbuild_xml/.d5e100e69ea58028.stage

### analysis: 3.3 The two new advanced-Bash fixtures

An advanced-Bash fixture keeps a version-1 plan in a Material_ constant and names its encoding in a two-part Codec_ label, |: (The labels, the XOR key and the campaign ids are variant-specific.) Five of the seven answers are plan fields: feature, primitive, campaign_id, stage_count, and steps with > for the commas. The other two are fixed for the whole family and are not in the bytes: role advanced_syntax (the question's enum lists it) and attack T1059.004 (the question text asks for the Bash su

```bash
grep -o "Codec_[0-9a-f]*='[^']*'" getopts-state.sh brace-expansion.sh
# getopts-state.sh:Codec_3e7a7e74='xor_hex|3e'
# brace-expansion.sh:Codec_af82ab21='reversed_base64|'
grep -o "Material_[0-9a-f]*='[^']*'" getopts-state.sh | cut -d"'" -f2 | xxd -r -p \
  | perl -pe '$_ ^= chr(0x3e) x length'; echo
# v=1|feature=getopts_state|primitive=option_parser_state|campaign_id=BASHX-1B7A395C|stage_count=1|steps=recognize_syntax,reconstruct_intent
grep -o "Material_[0-9a-f]*='[^']*'" brace-expansion.sh | cut -d"'" -f2 | rev | base64 -d; echo
# v=1|feature=brace_expansion|primitive=cartesian_brace_expansion|campaign_id=BASHX-285D1960|stage_count=1|steps=recognize_syntax,reconstruct_intent
```

### analysis: 8. Reproduce offline

Make no Game Master request, and never run a tool inside the saved attempt folder. Copy the attempts first, keeping the day and challenge folder names. These are the commands run for this write-up, with only the scratch path changed. The lane solver on the three saved attempts. The columns are questions, answered plain, unsure, missing, equal to key.json, and seconds (the last differs a little from run to run). A checksum of every file of the copy before and after the replays was the same. What

```bash
REPO=~/huntress-ctf
cd $REPO
mkdir -p /tmp/sa14/day-14
rsync -a challenges/day-14/script-analysis-day-14-msbuild-trusted-project-abuse /tmp/sa14/day-14/
W=/tmp/sa14/day-14/script-analysis-day-14-msbuild-trusted-project-abuse

for d in $W $W/time_trial $W/mastery; do
  PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -B tools/preflight.py --replay $d \
      --solver solvers/script-analysis/analyze.py 2>/dev/null \
    | .venv/bin/python -c 'import json,sys; o=json.load(sys.stdin); print(o["questions"], o["answered"], len(o["unsure"]), len(o["missing"]), o["equals_key"], o["seconds"])'
done
# 971 971 0 0 True 0.33
# 971 971 0 0 True 0.326
# 1942 1942 0 0 True 0.762
```

### analysis: 8. Reproduce offline (command 2)

Make no Game Master request, and never run a tool inside the saved attempt folder. Copy the attempts first, keeping the day and challenge folder names. These are the commands run for this write-up, with only the scratch path changed. The lane solver on the three saved attempts. The columns are questions, answered plain, unsure, missing, equal to key.json, and seconds (the last differs a little from run to run). A checksum of every file of the copy before and after the replays was the same. What

```bash
mkdir -p /tmp/sa14/armed /tmp/sa14/empty
git archive  solvers | tar -x -C /tmp/sa14/armed
for d in $W $W/time_trial $W/mastery; do
  HUNTRESS_CHALLENGES=/tmp/sa14/empty PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -B \
      tools/preflight.py --replay $d --solver /tmp/sa14/armed/solvers/script-analysis/analyze.py 2>/dev/null \
    | .venv/bin/python -c 'import json,sys; o=json.load(sys.stdin); print(o["answered"], len(o["unsure"]), len(o["diffs"]), o["equals_key"])'
done
# 971 0 0 True
# 971 0 0 True
# 1942 0 0 True
```

### analysis: 8. Reproduce offline (command 3)

Make no Game Master request, and never run a tool inside the saved attempt folder. Copy the attempts first, keeping the day and challenge folder names. These are the commands run for this write-up, with only the scratch path changed. The lane solver on the three saved attempts. The columns are questions, answered plain, unsure, missing, equal to key.json, and seconds (the last differs a little from run to run). A checksum of every file of the copy before and after the replays was the same. What

```bash
cat > /tmp/sa14/nosolver.py  2 else ""  # "set1" or "set2" for a Mastery set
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
    m = re.search(r"HUNTRESS_ANALYSIS_V1:([A-Z0-9]+)-([^\s<>]+)", open(name, errors="replace").read())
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

mkdir -p /tmp/sa14/x && cd /tmp/sa14/x
7zz x -pinfected -y $W/artifact/evidence.zip >/dev/null
$REPO/.venv/bin/python -I /tmp/sa14/nosolver.py $W
# 38 desc
```

## Lessons Learned

- Where the 11.4 s went (_open/timing.jsonl for the steps,
- Why a new extension cost no probe. Three things built before the day:
- The one-copy rule was the near miss. Today's XML host held the second
- The review note's Bash question is answered by the four variants.
- The prompt named a theme the questions never asked. The look-ahead
- Not done: no fuzz of MSBuild-specific forms (the descriptor in an item

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-14/script-analysis.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-14/script-analysis.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
