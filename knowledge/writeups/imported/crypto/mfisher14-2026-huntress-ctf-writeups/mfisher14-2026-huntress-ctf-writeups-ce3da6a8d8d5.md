# Day 30 - Script Analysis: "Spill the Beans" (beanshell-jsp-graph)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-22DFF6C3AF0F37B6`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-30/script-analysis.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-30/script-analysis.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (the same for all three modes): "BeanShell source sits inside an inert JSP host container, and it's the last piece of a thirty-language puzzle. Analyze both, then rebuild the complete execution, host, and evidence graph, and find the edge that holds everything together." Delivery. The base gets one evidence.zip (SHA-256 7b6e4557... in attempt.json) with 188 members, all AES-encrypted with the password infected. drift.md lists five members as new, all .bsh and the lane's first ever: The other 183 members carry over from Day 29, and 74 of them changed size with the fresh variant. The base asks 1,802 questions about 187 members. By component: The 55 new ids. Each .bsh file is asked the same field words, -. drift.md reports no new answer-format shape: The Time Trial and the Mastery ask a different contract. See section 5.

## Concept

Lane: script-analysis. Day 30's new component is BeanShell (.bsh): four polyglot BeanShell specimens and one BeanShell source held inside an inert JSP page. The lane is cumulative. The day asks again about every earlier script on a fresh variant and adds 55 new question ids for the five .bsh files, on top of 1,747 ids shared unchanged with Day 29. The armed solver banked the base and the Time Trial with no new code. The Mastery stopped on one C# script (.csx) specimen whose tagged comment a shipped guard mistook for a wrapped one, and the lane's agent closed it with a live fix (day_patch.py). Our times are the Game Master's solved_by.at in each result.json. The first-solve times and gaps com

## Objective

Reproduce the documented solution for Day 30 - Script Analysis: "Spill the Beans" (beanshell-jsp-graph) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. The task
- 3. The solve path by hand
- 3. The solve path by hand (command 2)
- 3. The solve path by hand (command 3)

## Tools

python, file, git

## Phases

### analysis: 2. The task

Prompt (the same for all three modes): "BeanShell source sits inside an inert JSP host container, and it's the last piece of a thirty-language puzzle. Analyze both, then rebuild the complete execution, host, and evidence graph, and find the edge that holds everything together." Delivery. The base gets one evidence.zip (SHA-256 7b6e4557... in attempt.json) with 188 members, all AES-encrypted with the password infected. drift.md lists five members as new, all .bsh and the lane's first ever: The ot

Documented artifact:
host-jsp-beanshell-beanshell.bsh        (a JSP page that holds BeanShell source in a string)
polyglot-beanshell-benign-utility.bsh
polyglot-beanshell-downloader.bsh
polyglot-beanshell-launcher.bsh
polyglot-beanshell-staged-chain.bsh

### exploitation: 3. The solve path by hand

Every .bsh member carries the same thing that Day 8's polyglot PHP and the later polyglot languages carried: a version-3 analysis plan, stored twice. One copy is a tagged comment, // HUNTRESS_ANALYSIS_V1:-. The other is a string literal, String descriptor_ = "";, which a buildPlan_() method only puts into a Map and returns. Nothing has to be run. You decode the payload and read the fields. Step 1: open the archive. The standard zipfile module cannot read AES members, but pyzipper can: (day-30/..

```bash
mkdir -p /tmp/sa30/x && cd /tmp/sa30
~/huntress-ctf/.venv/bin/python -I -c "
import pyzipper
z = pyzipper.AESZipFile('day-30/script-analysis-day-30-beanshell-jsp-graph/artifact/evidence.zip')
z.setpassword(b'infected')
for n in z.namelist():
    if n.endswith('.bsh'): z.extract(n, 'x')"
```

**Expected:** returns.

### exploitation: 3. The solve path by hand (command 2)

Every .bsh member carries the same thing that Day 8's polyglot PHP and the later polyglot languages carried: a version-3 analysis plan, stored twice. One copy is a tagged comment, // HUNTRESS_ANALYSIS_V1:-. The other is a string literal, String descriptor_ = "";, which a buildPlan_() method only puts into a Map and returns. Nothing has to be run. You decode the payload and read the fields. Step 1: open the archive. The standard zipfile module cannot read AES members, but pyzipper can: (day-30/..

```python
# read_tag.py 
import base64, binascii, re, sys
text = open(sys.argv[1], encoding="utf-8", errors="replace").read()
tag, payload = re.search(r'HUNTRESS_ANALYSIS_V1:([A-Z0-9]+)-([^\s"\\]+)', text).groups()
if tag == "HEX":    plan = binascii.unhexlify(payload)
elif tag == "B64":  plan = base64.b64decode(payload)
elif tag == "FRAG": plan = binascii.unhexlify(payload.replace(".", ""))
elif tag == "HB64": plan = base64.b64decode(binascii.unhexlify(payload))
else: sys.exit(f"tag {tag}: use plan_layers.py")
for k, v in (kv.split("=", 1) for kv in plan.decode().split("|")):
    print(f"{k:20} {v}")
```

**Expected:** returns.

### exploitation: 3. The solve path by hand (command 3)

Every .bsh member carries the same thing that Day 8's polyglot PHP and the later polyglot languages carried: a version-3 analysis plan, stored twice. One copy is a tagged comment, // HUNTRESS_ANALYSIS_V1:-. The other is a string literal, String descriptor_ = "";, which a buildPlan_() method only puts into a Map and returns. Nothing has to be run. You decode the payload and read the fields. Step 1: open the archive. The standard zipfile module cannot read AES members, but pyzipper can: (day-30/..

Documented artifact:
v=3|language=beanshell|role=staged_chain|verdict=suspicious|attack=T1059|adapter=operation_graph|
host_profile=jsp_beanshell|obfuscation_profile=fragmented_hex|stage_profile=cross_language_handoff|
next_language=jscript|stage_count=3|steps=profile_host,decode_configuration,dispatch_language|
campaign_id=BEANSHELL-1ad77f74|url=https://beanshell-1ad77f7475.example.invalid/stage|
file_path=/tmp/huntress-beanshell/.1ad77f7475c48141.stage

**Expected:** returns.

### exploitation: 4. How the solver does it

Entry point. solvers/script-analysis/analyze.py exposes solve_set(questions, files, ctx). It routes each specimen by extension. .ps1, .js/.jse, .cmd/.bat and .vbs/.vbe go to their language modules (powershell.py, jscript.py, batch.py, vbscript.py; the LANGUAGE table). Every other extension, .bsh included, goes to the general path, generic.py. The general path for .bsh. generic.read() hands the file to descriptor.py. That module finds the tagged comment and the descriptor_ literal and maps each t

**Expected:** [labels] NOTE script.role/bsh.stated_v3: no verdict for this key; answered 'stated' plain by its
family's prior (row 388): script.role/*.stated_v3 accepted 'stated' on 21 keys (ahk, applescript, ...)

### analysis: What changes between variants

Two attempts, and no deadline on either. The Time Trial and the Mastery were regular attempts: deadline null, run_for_time false, hall_of_fame_eligible false, unique_attempts_remaining 32. This was the player's standing start=regular, on routes whose list rows say run_for_time_supported. One attempt id per mode was used: Time Trial 02e8e802..., Mastery 92f9fe9c.... Each mode's second ladder run was a rejoin of the same open attempt. No retry was posted, and no second variant was dealt. The timed

```bash
f=/tmp/sa30/day-30/script-analysis-day-30-beanshell-jsp-graph/time_trial/members/fada7b.bsh
tag=$(grep -o 'HUNTRESS_ANALYSIS_V1:LYR-[A-Za-z0-9_]*-[^\\" ]*' "$f" | head -1)
~/huntress-ctf/.venv/bin/python \
  ~/huntress-ctf/solvers/script-analysis/plan_layers.py \
  "$(echo "$tag" | cut -d- -f2)" "$(echo "$tag" | cut -d- -f3-)"
```

**Expected:** shows up as an ordinary polyglot member (736ea1.

### analysis: How the timed modes were played

The times below are Eastern. Time Trial: start 09:00:08.124, CORRECT 09:00:21.584 (13.5 s, one attempt). 1. Gate OK in 0.14 s, by gate reuse of the base's answers. 2. First ladder run. The batch of 1,888 confident answers was accepted, with 10 remaining. The 10 were the five -file-path ids and the five -path-leaf ids, both unsure. 3. script.file_path/bsh.one_copy was probed with as_read and accepted. The other four file paths followed as one batch, accepted, leaving 5 remaining. 4. The five path

Documented artifact:
// HUNTRESS_ANALYSIS_V1:LYR-b64_frag_b64-ZGowemZHeGhi...      <- whole payload, one line
#nullable enable
using System.Collections.Generic;
string descriptor_376f8187 = "ZGowemZHeGhi...";                <- the same payload, byte for byte

**Expected:** returned our open attempt (02e8e802); no retry was posted").

### analysis: 8. Reproduce offline

Never run a tool inside the saved attempt: tools/run.py, even with --offline, rewrites files there. Work on a copy. preflight.py --replay needs the copy under a day-NN// path (or --solver PATH): Each prints a JSON report and exits 0 when nothing is missing, unsure or different from key.json. A copy outside a day-NN// path is refused ("is not under day-NN//: name the solver with --solver PATH"). On 2026-10-30, with the current tree (which includes the untracked day_patch.py and the day's ledger r

```bash
cd ~/huntress-ctf
mkdir -p /tmp/sa30/day-30
cp -R challenges/day-30/script-analysis-day-30-beanshell-jsp-graph /tmp/sa30/day-30/
B=/tmp/sa30/day-30/script-analysis-day-30-beanshell-jsp-graph
.venv/bin/python tools/preflight.py --replay "$B"              # base
.venv/bin/python tools/preflight.py --replay "$B/time_trial"   # Time Trial
.venv/bin/python tools/preflight.py --replay "$B/mastery"      # Mastery (serial, 18-80 s by load)
```

**Fallback:** when nothing is missing, unsure or different from key.

### analysis: 8. Reproduce offline (command 2)

Never run a tool inside the saved attempt: tools/run.py, even with --offline, rewrites files there. Work on a copy. preflight.py --replay needs the copy under a day-NN// path (or --solver PATH): Each prints a JSON report and exits 0 when nothing is missing, unsure or different from key.json. A copy outside a day-NN// path is refused ("is not under day-NN//: name the solver with --solver PATH"). On 2026-10-30, with the current tree (which includes the untracked day_patch.py and the day's ledger r

```python
# csx5.py : solve set 5's 3990b6.csx alone with that tree's analyze.py
import json, sys
root = sys.argv[1]
sys.path[:0] = [root + "/solvers/script-analysis", root + "/solvers/common"]
import analyze
B = "/tmp/sa30/day-30/script-analysis-day-30-beanshell-jsp-graph/"
qs = [dict(q, qid=q["id"], text=q["question"], artifact="evidence.zip -> 3990b6.csx")
      for q in json.load(open(B + "time_trial/attempt.json"))["questions"] if "-3990b6-" in q["id"]]
data = open(B + "mastery/members/3990b6~5.csx", "rb").read()
for k, v in analyze.solve_set(qs, {"3990b6.csx": data}, {}).items():
    print(k.split("3990b6-")[1], v)
```

**Fallback:** when nothing is missing, unsure or different from key.

### analysis: 8. Reproduce offline (command 3)

Never run a tool inside the saved attempt: tools/run.py, even with --offline, rewrites files there. Work on a copy. preflight.py --replay needs the copy under a day-NN// path (or --solver PATH): Each prints a JSON report and exits 0 when nothing is missing, unsure or different from key.json. A copy outside a day-NN// path is refused ("is not under day-NN//: name the solver with --solver PATH"). On 2026-10-30, with the current tree (which includes the untracked day_patch.py and the day's ledger r

```bash
mkdir /tmp/sa30-tree && cp -R ~/huntress-ctf/solvers /tmp/sa30-tree/
rm /tmp/sa30-tree/solvers/script-analysis/day_patch.py
cd /tmp   # save csx5.py outside the copied attempt, e.g. /tmp/sa30-scripts/csx5.py
~/huntress-ctf/.venv/bin/python /tmp/sa30-scripts/csx5.py /tmp/sa30-tree
~/huntress-ctf/.venv/bin/python /tmp/sa30-scripts/csx5.py ~/huntress-ctf
```

**Fallback:** when nothing is missing, unsure or different from key.

## Lessons Learned

- Mastery stop: +4:36.9 behind the first solve. One .csx file among the 14 x 188 Mastery members, with a
- Gate time on the resume: 58.7 s. The fix was promoted at 09:03:20, the resume's gate started
- Time Trial: +13.6 s. Nine probe requests were spent before the derived leaves could be sent:
- The url-leaf candidate (stage) came from reading the field word path-leaf alone. The
- The real dependency was a judge decision (one_copy = as_read) that unlocked a derivation the
- With script.file_path/bsh.one_copy now in the ledger and the working-tree seed, the Time Trial
- Helpers arrived late. They launched 72-74 s after they fell due, after the owner had already
- What to check first next time:

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-30/script-analysis.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-30/script-analysis.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
