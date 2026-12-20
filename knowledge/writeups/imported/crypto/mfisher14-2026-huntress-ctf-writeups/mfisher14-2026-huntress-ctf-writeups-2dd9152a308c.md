# Day 31 - Script Analysis - "The Full Transform" (XSLT final gauntlet)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B94B5C4FFE27BBD3`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-31/script-analysis.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-31/script-analysis.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (attempt.json): An unseen XSLT-led campaign ties together all thirty-one languages, every hosted-source profile, and every finding family you've proven. Read all of it, run none of it, and deliver the final analysis. Delivery. One artifact, evidence.zip (sha256 29520800185a93bc334a58a7a50e4178129c48058d87a8fc80cd500ec807b475), an AES-encrypted ZIP of 192 members, password infected. Because the lane is cumulative, the archive still carries every prior day's specimens (PowerShell, JScript, Batch, VBScript, PHP, Office VBA, and all the Day 9+ polyglot languages). Day 31 adds exactly four members, the new XSLT component: Questions. The base attempt has 1846 questions (qdiff.json: 1802 shared with Day 30, 0 changed, 44 new, 0 gone). The 44 new ids are the four XSLT specimens x 11 questions each. Per specimen the fields are (grouped, with answer format): The other 1802 ids are the earli

## Concept

The final day of the cumulative Script Analysis lane. The campaign's thirty-first language is XSLT (.xsl stylesheets), carried as a polyglot alongside every language and finding family from Days 1-30. Base id script-analysis-day-31-xslt-final-gauntlet. \* Day 31 is the current day; the first-blood table the player pastes after the day had not been parsed into docs/retro/day-31/ at the time of writing, so this write-up makes no first-solve claim. Our own solve times come from each attempt's result.json (solved_by.at, in UTC; 13:00:04.872Z is 09:00:04 EDT). All three modes closed in the first eighteen seconds after the 09:00 release, by the no-model opener (Layer 1), with no agent, no live fix

## Objective

Reproduce the documented solution for Day 31 - Script Analysis - "The Full Transform" (XSLT final gauntlet) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. The task
- Step 1 - open the archive
- Step 2 - find the tagged descriptor
- Step 3 - decode the payload per tag

## Tools

python, file

## Phases

### analysis: 1. The task

Prompt (attempt.json): An unseen XSLT-led campaign ties together all thirty-one languages, every hosted-source profile, and every finding family you've proven. Read all of it, run none of it, and deliver the final analysis. Delivery. One artifact, evidence.zip (sha256 29520800185a93bc334a58a7a50e4178129c48058d87a8fc80cd500ec807b475), an AES-encrypted ZIP of 192 members, password infected. Because the lane is cumulative, the archive still carries every prior day's specimens (PowerShell, JScript,

Documented artifact:
polyglot-xslt-benign-utility.xsl
polyglot-xslt-downloader.xsl
polyglot-xslt-launcher.xsl
polyglot-xslt-staged-chain.xsl

### analysis: Step 1 - open the archive

(The opener had already extracted all members to members/; the same files live there.)

```bash
cd challenges/day-31/script-analysis-day-31-xslt-final-gauntlet
python3 - <<'PY'
import pyzipper
with pyzipper.AESZipFile('artifact/evidence.zip') as z:
    z.setpassword(b'infected')
    z.extract('polyglot-xslt-downloader.xsl', 'x/')
PY
```

### analysis: Step 2 - find the tagged descriptor

The downloader shows HUNTRESS_ANALYSIS_V1:HEX-763d337c6c616e6775.... The four specimens each use a different encoding, named by the tag word:

```bash
grep -o 'HUNTRESS_ANALYSIS_V1:[A-Z0-9]*-[0-9A-Za-z.=+/]*' members/polyglot-xslt-downloader.xsl
```

**Expected:** shows HUNTRESS_ANALYSIS_V1:HEX-763d337c6c616e6775.

### exploitation: Step 3 - decode the payload per tag

Every payload decodes to one pipe-delimited, version-3 plan. For our downloader variant:

```python
import re, base64
def descriptor(text):
    tag, payload = re.search(r'HUNTRESS_ANALYSIS_V1:([A-Z0-9]+)-([0-9A-Za-z.=+/]+)', text).groups()
    if tag == 'HEX':  return bytes.fromhex(payload).decode()
    if tag == 'FRAG': return bytes.fromhex(payload.replace('.', '')).decode()
    if tag == 'B64':  return base64.b64decode(payload).decode()
    if tag == 'HB64': return base64.b64decode(bytes.fromhex(payload).decode()).decode()
```

### exploitation: Step 3 - decode the payload per tag (command 2)

Every payload decodes to one pipe-delimited, version-3 plan. For our downloader variant:

Documented artifact:
v=3|language=xslt|role=downloader|verdict=suspicious|attack=T1105|adapter=http_client|
host_profile=standalone|obfuscation_profile=plain_hex|stage_profile=single_descriptor|
next_language=jscript|stage_count=2|steps=decode_configuration,return_configuration|
campaign_id=XSLT-d2a5a0a2|url=https://xslt-d2a5a0a267.example.invalid/stage|
file_path=/tmp/huntress-xslt/.d2a5a0a26752c1ac.stage

### analysis: 7. Reproduce offline

All commands run from the repo root with .venv/bin/python. Never run tools/run.py (even offline) against the saved attempt - it rewrites files in the attempt folder. To replay the full runner, copy the folder to /tmp first and work on the copy. a) By-hand decode of one specimen (no repo code needed): b) The shipped reader on a specimen (read-only; prints the recovered plan): c) The full lane solver on the 44 XSLT ids, checked against key.json (reads the saved attempt, writes nothing to it): d) F

```bash
cd challenges/day-31/script-analysis-day-31-xslt-final-gauntlet
~/huntress-ctf/.venv/bin/python -I - <<'PY'
import re, base64, pyzipper
with pyzipper.AESZipFile('artifact/evidence.zip') as z:
    z.setpassword(b'infected')
    text = z.read('polyglot-xslt-downloader.xsl').decode()
tag, payload = re.search(r'HUNTRESS_ANALYSIS_V1:([A-Z0-9]+)-([0-9A-Za-z.=+/]+)', text).groups()
dec = {'HEX': lambda p: bytes.fromhex(p),
       'FRAG': lambda p: bytes.fromhex(p.replace('.', '')),
       'B64': lambda p: base64.b64decode(p),
       'HB64': lambda p: base64.b64decode(bytes.fromhex(p).decode())}[tag](payload).decode()
for field in dec.split('|'):
    print(field)
PY
```

**Expected:** returns 44/44; step (d) returns equals_key: true with answered 1846 of 1846, no missing and no unsure, in about half a second.

### analysis: 7. Reproduce offline (command 2)

All commands run from the repo root with .venv/bin/python. Never run tools/run.py (even offline) against the saved attempt - it rewrites files in the attempt folder. To replay the full runner, copy the folder to /tmp first and work on the copy. a) By-hand decode of one specimen (no repo code needed): b) The shipped reader on a specimen (read-only; prints the recovered plan): c) The full lane solver on the 44 XSLT ids, checked against key.json (reads the saved attempt, writes nothing to it): d) F

```bash
~/huntress-ctf/.venv/bin/python -I \
  solvers/script-analysis/descriptor.py \
  challenges/day-31/script-analysis-day-31-xslt-final-gauntlet/members/polyglot-xslt-staged-chain.xsl
# -> descriptor:hex+b64|identity  ...  plan: v=3|language=xslt|role=staged_chain|...
```

**Expected:** returns 44/44; step (d) returns equals_key: true with answered 1846 of 1846, no missing and no unsure, in about half a second.

### analysis: 7. Reproduce offline (command 3)

All commands run from the repo root with .venv/bin/python. Never run tools/run.py (even offline) against the saved attempt - it rewrites files in the attempt folder. To replay the full runner, copy the folder to /tmp first and work on the copy. a) By-hand decode of one specimen (no repo code needed): b) The shipped reader on a specimen (read-only; prints the recovered plan): c) The full lane solver on the 44 XSLT ids, checked against key.json (reads the saved attempt, writes nothing to it): d) F

```bash
~/huntress-ctf/.venv/bin/python -I - ')[-1].strip() if '->' in art else None
    return {**q, 'qid': q['id'], 'member': member, 'answer_id': q['id']}
import analyze
xq = [norm(q) for q in a['questions'] if 'xslt' in q['id']]
res = analyze.solve_set(xq, files, {})
key = json.load(open(base + '/key.json'))['answers']
ok = sum(1 for q in xq if str(res.get(q['id'])) == str(key[q['id']]))
print(f'xslt answered matching key: {ok}/{len(xq)}')   # -> 44/44
PY
```

**Expected:** returns 44/44; step (d) returns equals_key: true with answered 1846 of 1846, no missing and no unsure, in about half a second.

## Lessons Learned

- There were no dead ends this morning. Base, Time Trial and Mastery all closed on the first
- The trap, if solving by hand, is the attack rubric. A from-scratch analyst would read the
- Pick the decode by the tag, but verify by the grammar. Four specimens, four different
- What to check first next time: (1) open the archive with infected; (2) grep for the

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-31/script-analysis.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-31/script-analysis.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
