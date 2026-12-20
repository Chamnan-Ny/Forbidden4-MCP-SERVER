# Day 18, Script Analysis: Orphan Process (process-story)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0EE4A4D9324EDB72`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-18/script-analysis.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-18/script-analysis.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (base attempt.json, name 📜 Orphan Process): Source code describes which process should spawn which, and native telemetry keeps its own record of events. Reconstruct the static process tree, and catch the child claiming a parent it never had. As on Day 17, the prompt is flavour. The delivery holds no telemetry: every member is a script. No question asks about a process tree or a parent. The questions are the lane's usual static-analysis questions. For each specimen they ask its role, the ATT&CK technique of its behaviour graph, the ordered steps, and the facts it was built around (campaign id, URL or file path, adapter, the three profiles, next language and stage count). For the older PowerShell, JScript, Batch and VBScript families they ask scenario, control-flow and style labels. Delivery. One artifact, evidence.zip, SHA-256 b75763de750f6378553db861950aacb11b1f7d2832c6a8183b351e3

## Concept

Day 18 added one new component to the cumulative Script Analysis corpus: Google Apps Script (.gs). It came as five specimens with 11 questions each, 55 new ids in all. Four are polyglot-google_apps_script-.gs files and one is host-google-docs-sidebar-google-apps-script.gs. Every one of the 1139 ids shared with Day 17 came back with the same text and the same answer format. Layer 1, the opener with no model in it, banked those 1139 ids with the armed solver at 09:00:04.88 by our clock, 4.9 s after the release. It then stopped the lane, because the solver read no plan from any .gs file. The descriptor in these files has a new shape: the tagged comment carries no payload, and both copies of the

## Objective

Reproduce the documented solution for Day 18, Script Analysis: Orphan Process (process-story) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3.1 Unpack
- 3.2 Read a `.gs` specimen
- 3.2 Read a `.gs` specimen (command 2)
- 3.2 Read a `.gs` specimen (command 3)

## Tools

python, strings, file, git

## Phases

### analysis: 3.1 Unpack

It prints 132 entries and lists the five .gs files. The standard zipfile module cannot read these AES entries. pyzipper (in .venv) can.

```bash
cd ~/huntress-ctf
mkdir -p /tmp/sa18 && cp challenges/day-18/script-analysis-day-18-process-story/artifact/evidence.zip /tmp/sa18/
cd /tmp/sa18 && ~/huntress-ctf/.venv/bin/python -I -c "
import pyzipper
z = pyzipper.AESZipFile('evidence.zip'); z.setpassword(b'infected')
print(len(z.namelist()), 'entries'); z.extractall('x')"
ls x/*.gs
```

### analysis: 3.2 Read a `.gs` specimen

Each .gs file opens with the same three parts. Shown here is the downloader of our base (variant-specific values): 1. The comment. It names the descriptor family (HUNTRESS_ANALYSIS_V1) but carries no payload, only the word SPLIT. On Days 8 to 17 the comment itself held -. 2. The tagged copy. A const named HUNTRESS_ANALYSIS_V1_SPLIT_ is an array of string pieces joined with "". Joined, it reads -. The pieces are cut at arbitrary places: the first piece above ends in the middle of a hex byte. 3. T

```js
// HUNTRESS_ANALYSIS_V1:SPLIT
const HUNTRESS_ANALYSIS_V1_SPLIT_22eaee83 = [
    "FRAG-763d337c6c616e6775616765.3d676f6f676c655f61707073.5f7363726",
    "970747c726f6c65.3d646f776e6c6f616465727c.766572646963743d7375737",
    ...
].join("");
function buildAnalysisPlan_22eaee83() {
  const encoded_22eaee83 = [
    "763d337c6c616e6775616765.3d676f6f676c655f61707073.5f736372697074",
    ...
  ].join("");
  return Object.freeze({ descriptor: encoded_22eaee83 });
}
```

**Expected:** Shown here is the downloader of our base (variant-specific values): 1.

### analysis: 3.2 Read a `.gs` specimen (command 2)

Each .gs file opens with the same three parts. Shown here is the downloader of our base (variant-specific values): 1. The comment. It names the descriptor family (HUNTRESS_ANALYSIS_V1) but carries no payload, only the word SPLIT. On Days 8 to 17 the comment itself held -. 2. The tagged copy. A const named HUNTRESS_ANALYSIS_V1_SPLIT_ is an array of string pieces joined with "". Joined, it reads -. The pieces are cut at arbitrary places: the first piece above ends in the middle of a hex byte. 3. T

```python
# decode_gs.py: run from /tmp/sa18 as
#   ~/huntress-ctf/.venv/bin/python -I decode_gs.py x/.gs
import re, sys, base64, binascii
text = open(sys.argv[1], encoding="utf-8").read()
arrays = re.findall(r'(?:const|let|var)\s+(\w+)\s*=\s*\[([^\]]*)\]\s*\.join\(""\)', text)
joined = {name: "".join(re.findall(r'"([^"]*)"', body)) for name, body in arrays}
tagged = next(v for k, v in joined.items() if k.startswith("HUNTRESS_ANALYSIS"))
bare = next(v for k, v in joined.items() if not k.startswith("HUNTRESS_ANALYSIS"))
tag, payload = tagged.split("-", 1)
print("tag:", tag, "| copies agree:", payload == bare)
if tag == "B64":
    plan = base64.b64decode(payload)
elif tag == "HEX":
    plan = binascii.unhexlify(payload)
elif tag == "FRAG":
    plan = binascii.unhexlify(payload.replace(".", ""))
elif tag == "HB64":
    plan = base64.b64decode(binascii.unhexlify(payload))
print(plan.decode())
```

**Expected:** Shown here is the downloader of our base (variant-specific values): 1.

### analysis: 3.2 Read a `.gs` specimen (command 3)

Each .gs file opens with the same three parts. Shown here is the downloader of our base (variant-specific values): 1. The comment. It names the descriptor family (HUNTRESS_ANALYSIS_V1) but carries no payload, only the word SPLIT. On Days 8 to 17 the comment itself held -. 2. The tagged copy. A const named HUNTRESS_ANALYSIS_V1_SPLIT_ is an array of string pieces joined with "". Joined, it reads -. The pieces are cut at arbitrary places: the first piece above ends in the middle of a hex byte. 3. T

Documented artifact:
tag: FRAG | copies agree: True
v=3|language=google_apps_script|role=downloader|verdict=suspicious|attack=T1105|adapter=http_client|
host_profile=standalone|obfuscation_profile=fragmented_hex|stage_profile=cross_language_handoff|
next_language=jscript|stage_count=3|steps=profile_host,decode_configuration,dispatch_language|
campaign_id=GOOGLE_APPS_SCRIPT-f5a5483d|url=https://google_apps_script-f5a5483ddd.example.invalid/stage|
file_path=/tmp/huntress-google_apps_script/.f5a5483ddd7fd918.stage

**Expected:** Shown here is the downloader of our base (variant-specific values): 1.

### exploitation: 4. How the solver does it

Entry point. solvers/script-analysis/analyze.py dispatches each specimen by extension (LANGUAGE). .ps1, .js/.jse, .bat/.cmd and .vbs/.vbe go to their own modules. Any other extension, .gs included, goes to the general path, generic.py, which reads the plan from the file's literals with plan_codec.py and the tagged descriptor with descriptor.py. What the armed solver did with .gs. descriptor.py found the tagged comment, but SPLIT is no payload, so it took no plan: The general path refuses a plan

```bash
cd ~/huntress-ctf
.venv/bin/python -c "
import sys; sys.path.insert(0, 'solvers/script-analysis'); import shapes_gs
print(shapes_gs.synth(open('/tmp/sa18/x/polyglot-google_apps_script-launcher.gs').read()))" > /tmp/sa18/synth.gs
.venv/bin/python solvers/script-analysis/descriptor.py /tmp/sa18/synth.gs
# -> descriptor:hex|identity
#      plan: v=3|language=google_apps_script|role=launcher|...|steps=decode_configuration,return_configuration|...
```

**Expected:** $ .venv/bin/python solvers/script-analysis/descriptor.py /tmp/sa18/x/polyglot-google_apps_script-launcher.gs
/tmp/sa18/x/polyglot-google_apps_script-launcher.gs: NOT WHOLE (a tagged comment whose payload does not decode whole to one plan)

### analysis: 8. Reproduce offline

All of this reads files only and makes no Game Master request. Work on a copy: tools/run.py, even with offline, rewrites files in the attempt folder. tools/preflight.py --replay needs the copy to sit under a day-NN/ folder, or it asks for --solver. The commands below give it both. Results on this machine (the seconds vary by a few hundredths from run to run): 1194 1194 [] [] True 0.334, 1194 1194 [] [] True 0.353, 5970 5970 [] [] True 1.894. The JSON's solver_stderr field holds the [shapes_gs] p

```bash
cd ~/huntress-ctf
W=$(mktemp -d /tmp/sa18.XXXX)/day-18 && mkdir -p "$W"
cp -R challenges/day-18/script-analysis-day-18-process-story "$W/"

# base, Time Trial, Mastery: each should print equals_key true, nothing missing or unsure
for d in "" time_trial mastery; do
  .venv/bin/python tools/preflight.py --replay "$W/script-analysis-day-18-process-story/$d" \
      --solver solvers/script-analysis/analyze.py 2>/dev/null |
    .venv/bin/python -c "import json,sys; d=json.load(sys.stdin); print(d['questions'], d['answered'], d['missing'], d['unsure'], d['equals_key'], d['seconds'])"
done
```

## Lessons Learned

- Timeline (_open/script-analysis.log, _open/timing.jsonl, challenges/_logs/ALERTS.log, file times): What cost time.
- One new descriptor shape cost about a minute, from the stop at 09:00:04.9 to the base closing at 09:01:05.7.
- The agent named the cause five seconds after the stop and had the fix on disk 45 seconds after that.
- The 55 ids were None, not a guess, so the first batch was accepted whole and needed no split.
- The look-ahead (docs/retro/day-18/predictions-script.md) had staged 125 language shapes of the generator's own wrappers, 40 tags in 3 shapes, field-grammar changes, decoys and naming.
- Neither its page nor its staging harness (challenges/_retro/day18-prep/script/) has a .gs language or a descriptor whose payload sits outside the comment in joined arrays, so this shape was not covered.

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-18/script-analysis.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-18/script-analysis.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
