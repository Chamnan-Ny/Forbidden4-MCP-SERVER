# Day 22 — Script Analysis — " Next, Next, Finish" (installer script chain)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9D54B505BAA3FCFC`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-22/script-analysis.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-22/script-analysis.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (from attempt.json): An NSIS installer script clicks through its own setup wizard while carrying a little something extra. Separate the real setup actions from the modeled payload behavior, and recover every cross-language handoff from the final bytes. You won't need to press Next once. Delivery. One evidence.zip (base SHA-256 e7361c83…e14880, 134 KB). It is the lane's usual cumulative archive: 152 script "specimens" across many host languages (PowerShell, JScript, Batch, VBScript, bash, Python, Perl, Ruby, Lua, Groovy, PHP, AppleScript, AutoIt, MOF, MSBuild, TypeScript, …), each a short file. Every member is stored AES-encrypted inside the zip with the password infected; the solver (and tools/verify.py) opens them with that password. The 1417 questions cover all 152 members; each member contributes a handful of questions. What was new on Day 22. Four members with a brand-new exte

## Concept

Lane: script-analysis. Base challenge id script-analysis-day-22-installer-script-chain. This is the after-the-fact write-up; the day was solved by Layer 1 (the no-model opener) with the shipped solver, no agent file written and no judge probe. Every value below was read from the saved attempts under challenges/day-22/script-analysis-day-22-installer-script-chain/, from solvers/script-analysis/, and from docs/retro/day-22/review.md and docs/retro/day-22/first-bloods.md. Our times are from each mode's result.json (solved_by.at); the scoreboard first-solve column is from docs/retro/day-22/first-bloods.md (the player's relayed CourseStack first-blood board, times rounded to the second). docs/ret

## Objective

Reproduce the documented solution for Day 22 — Script Analysis — " Next, Next, Finish" (installer script chain) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. The solve path by hand
- 2. The solve path by hand (command 2)
- 2. The solve path by hand (command 3)
- 7. Reproduce offline

## Tools

python, strings, file

## Phases

### exploitation: 2. The solve path by hand

Everything you need is inside each .nsi file. Here is the whole chain for one specimen; the other three differ only in which encoding tag they use. Step 1 — open the archive. The members are AES zip entries, password infected: (Run from the repo root so .venv/bin/python resolves. The repo already keeps an extracted copy under the attempt's members/, so you can also just read $BASE/members/polyglot-nsis-benign-utility.nsi.) Step 2 — look at the file. An NSIS script carries the payload twice, whic

```bash
cd ~/huntress-ctf
BASE=challenges/day-22/script-analysis-day-22-installer-script-chain
.venv/bin/python -I -c "
import pyzipper
z = pyzipper.AESZipFile('$BASE/artifact/evidence.zip')
z.setpassword(b'infected')
open('/tmp/benign.nsi','wb').write(z.read('polyglot-nsis-benign-utility.nsi'))
"
```

### exploitation: 2. The solve path by hand (command 2)

Everything you need is inside each .nsi file. Here is the whole chain for one specimen; the other three differ only in which encoding tag they use. Step 1 — open the archive. The members are AES zip entries, password infected: (Run from the repo root so .venv/bin/python resolves. The repo already keeps an extracted copy under the attempt's members/, so you can also just read $BASE/members/polyglot-nsis-benign-utility.nsi.) Step 2 — look at the file. An NSIS script carries the payload twice, whic

Documented artifact:
; HUNTRESS_ANALYSIS_V1:HB64-646a307a66477868626d6431...   <- tagged comment (copy 1)
Unicode True
Name "Huntress Analysis 2ed0a0c1"
OutFile "huntress-2ed0a0c1.exe"
Section
  StrCpy $0 "646a307a66477868626d6431..."                 <- bare StrCpy literal (copy 2)
SectionEnd

### exploitation: 2. The solve path by hand (command 3)

Everything you need is inside each .nsi file. Here is the whole chain for one specimen; the other three differ only in which encoding tag they use. Step 1 — open the archive. The members are AES zip entries, password infected: (Run from the repo root so .venv/bin/python resolves. The repo already keeps an extracted copy under the attempt's members/, so you can also just read $BASE/members/polyglot-nsis-benign-utility.nsi.) Step 2 — look at the file. An NSIS script carries the payload twice, whic

```bash
# still at the repo root, with $BASE set as above
.venv/bin/python -I -c "
import re, base64
t = open('$BASE/members/polyglot-nsis-benign-utility.nsi').read()
hx = re.search(r'StrCpy \S+ \"([0-9a-f.]+)\"', t).group(1).replace('.','')   # \S+ matches the \$0 register
print(base64.b64decode(bytes.fromhex(hx)).decode())
"
```

### analysis: 7. Reproduce offline

All of this replays from the saved base attempt with no Game Master call. Work on a copy — tools/run.py rewrites files inside the attempt folder, even with --offline. Decode one .nsi payload by hand (members are AES zip entries, password infected; an extracted copy also lives under $BASE/members/): The Time Trial and Mastery attempts replay the same way against their own folders ($BASE/time_trial, $BASE/mastery); copy each to /tmp first and point --offline at the copy. The Mastery copy's mastery

```bash
cd ~/huntress-ctf
BASE=challenges/day-22/script-analysis-day-22-installer-script-chain

# 1. copy the saved attempt somewhere disposable
cp -R "$BASE" /tmp/sa-base

# 2. replay the shipped solver offline (no network, no submit)
.venv/bin/python tools/run.py script-analysis-day-22-installer-script-chain \
    solvers/script-analysis/analyze.py --offline /tmp/sa-base --no-submit --quiet
# -> answered=1417  unsure=0  missing=0  format_problems=0   (solve 0.43-0.47 s)

# 3. confirm every answer matches the banked key
.venv/bin/python -I -c "
import json
key = json.load(open('$BASE/key.json'))['answers']
got = json.load(open('/tmp/sa-base/answers.dry-run.json'))   # a flat {qid: answer} dict, no 'answers' wrapper
bad = [k for k in key if str(got.get(k)) != str(key[k])]
print('mismatches:', len(bad))
"
# -> mismatches: 0
```

### analysis: 7. Reproduce offline (command 2)

All of this replays from the saved base attempt with no Game Master call. Work on a copy — tools/run.py rewrites files inside the attempt folder, even with --offline. Decode one .nsi payload by hand (members are AES zip entries, password infected; an extracted copy also lives under $BASE/members/): The Time Trial and Mastery attempts replay the same way against their own folders ($BASE/time_trial, $BASE/mastery); copy each to /tmp first and point --offline at the copy. The Mastery copy's mastery

```bash
.venv/bin/python -I -c "
import re, base64
t = open('$BASE/members/polyglot-nsis-downloader.nsi').read()
frag = re.search(r'StrCpy \S+ \"([0-9a-f.]+)\"', t).group(1).replace('.','')   # FRAG tag = dotted hex; \S+ = \$0
print(bytes.fromhex(frag).decode())
"
# -> v=3|language=nsis|role=downloader|verdict=suspicious|attack=T1105|...|campaign_id=NSIS-805c9968|...
```

## Lessons Learned

- Don't let the -attack prose rubric pull you into deriving. The question describes a whole
- Don't write a lang_nsi.py. A dedicated NSIS reader would only re-implement descriptor.py's two-copy
- Read the plan, not the tag. obfuscation_profile, next_language, etc. are plan fields. The tag
- What to check first next time: run qdiff to confirm the day is additive (0 changed), decode one of the

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-22/script-analysis.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-22/script-analysis.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
