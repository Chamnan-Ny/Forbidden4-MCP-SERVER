# Reflection Maze: Day 19, Mobile Android

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BAA2AE8528E8BA59`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-19/mobile-android.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-19/mobile-android.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (the same in all three modes): Reconstruct reflective dispatch across generated equivalent call graphs. Question. Every task has one question. Its id is answer in the base and the Time Trial, and set1.answer to set5.answer in the Mastery. The text is a template. Our base variant's case and package were: For case MOB-19-98E3A78C44 in package com.huntress.mobile.d19.v98e3a78c44d6: Reconstruct reflective dispatch across generated equivalent call graphs. Submit only the exact backend answer code returned for this case. The case id and the package suffix are specific to each variant. The answer format is the lane's usual one: kind: pattern, syntax ANS- followed by exactly 16 uppercase hexadecimal characters; no spaces or explanatory text, normalization exact. Each of the five Mastery questions uses the same Day 19 sentence, although their case ids come from earlier days (MOB-03-…, MOB-

## Concept

Prompt (the same in all three modes): Reconstruct reflective dispatch across generated equivalent call graphs. Question. Every task has one question. Its id is answer in the base and the Time Trial, and set1.answer to set5.answer in the Mastery. The text is a template. Our base variant's case and package were: For case MOB-19-98E3A78C44 in package com.huntress.mobile.d19.v98e3a78c44d6: Reconstruct reflective dispatch across generated equivalent call graphs. Submit only the exact backend answer code returned for this case. The case id and the package suffix are specific to each variant. The answer format is the lane's usual one: kind: pattern, syntax ANS- followed by exactly 16 uppercase hexadecimal characters; no spaces or explanatory text, normalization exact. Each of the five Mastery questions uses the same Day 19 sentence, although their case ids come from earlier days (MOB-03-…, MOB-

## Objective

Reproduce the documented solution for Reflection Maze: Day 19, Mobile Android and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. The task
- 2. The solve path by hand
- 2. The solve path by hand (command 2)
- 2. The solve path by hand (command 3)

## Tools

python, strings, file

## Phases

### analysis: 1. The task

Prompt (the same in all three modes): Reconstruct reflective dispatch across generated equivalent call graphs. Question. Every task has one question. Its id is answer in the base and the Time Trial, and set1.answer to set5.answer in the Mastery. The text is a template. Our base variant's case and package were: For case MOB-19-98E3A78C44 in package com.huntress.mobile.d19.v98e3a78c44d6: Reconstruct reflective dispatch across generated equivalent call graphs. Submit only the exact backend answer c

```text
AndroidManifest.xml            3488
assets/huntress_puzzle.json      98
classes.dex                    2596
META-INF/FIXTURE-.SF            422
META-INF/FIXTURE-.RSA          1367
META-INF/MANIFEST.MF            298
```

**Expected:** returned for this case.

### exploitation: 2. The solve path by hand

Step 1: read the puzzle document. On this lane it is always the first place to look. The code shown is our base variant's. The schema is the usual huntress.mobile.puzzle.v1. The codec value, reflection, had not appeared in the lane on Days 1 to 18. The data field already matches the answer pattern exactly: ANS- and 16 uppercase hex digits, with nothing around them. Step 2: decide whether data is the answer or only something that looks like it. This step is the real work, and it is why the solver

```bash
unzip -p reflection_maze.apk assets/huntress_puzzle.json
```

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":19,"codec":"reflection","data":"ANS-DFCDF6E9F6ABE632"}

### exploitation: 2. The solve path by hand (command 2)

Step 1: read the puzzle document. On this lane it is always the first place to look. The code shown is our base variant's. The schema is the usual huntress.mobile.puzzle.v1. The codec value, reflection, had not appeared in the lane on Days 1 to 18. The data field already matches the answer pattern exactly: ANS- and 16 uppercase hex digits, with nothing around them. Step 2: decide whether data is the answer or only something that looks like it. This step is the real work, and it is why the solver

```bash
unzip -p reflection_maze.apk | LC_ALL=C grep -ao 'ANS-[0-9A-F]\{16\}' | sort -u
```

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":19,"codec":"reflection","data":"ANS-DFCDF6E9F6ABE632"}

### exploitation: 2. The solve path by hand (command 3)

Step 1: read the puzzle document. On this lane it is always the first place to look. The code shown is our base variant's. The schema is the usual huntress.mobile.puzzle.v1. The codec value, reflection, had not appeared in the lane on Days 1 to 18. The data field already matches the answer pattern exactly: ANS- and 16 uppercase hex digits, with nothing around them. Step 2: decide whether data is the answer or only something that looks like it. This step is the real work, and it is why the solver

```bash
unzip -p reflection_maze.apk classes.dex | strings -n 4
```

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":19,"codec":"reflection","data":"ANS-DFCDF6E9F6ABE632"}

### exploitation: 3. How the solver does it

The files. The lane's solver is solvers/mobile-android/codec_search.py, which exposes solve_set(questions, files, ctx). For this challenge it uses: codec_search._solve, solve_members and solve_doc, which parse every member, find the puzzle document and read it by its codec name; codec_more.py, whose OWN table maps a codec name to a reader that is applied under that name only; labels.pick, from solvers/common/labels.py, which turns a reading the judge has not yet accepted into an unsure answer; t

Documented artifact:
NOTE mobile set 0: {"answer": null, "confidence": "low",
  "route": "1 answer-shaped string(s) in data under codec 'reflection', which was not applied",
  "candidate": "ANS-DFCDF6E9F6ABE632", ...}

**Expected:** returning it, because the real code may be in another member.

### exploitation: 3. How the solver does it (command 2)

The files. The lane's solver is solvers/mobile-android/codec_search.py, which exposes solve_set(questions, files, ctx). For this challenge it uses: codec_search._solve, solve_members and solve_doc, which parse every member, find the puzzle document and read it by its codec name; codec_more.py, whose OWN table maps a codec name to a reader that is applied under that name only; labels.pick, from solvers/common/labels.py, which turns a reading the judge has not yet accepted into an unsure answer; t

```python
def reflection(C, d, p, clock):
    return [(bytes(d), "plain")]
```

**Expected:** returning it, because the real code may be in another member.

### analysis: 7. Reproduce offline

Never run a tool inside the saved attempt: tools/run.py, even with --offline, rewrites files there. Copy the attempt first. These commands make no Game Master request. They were run from the repository root, and replay left the copy unchanged. Each replay prints "answered" equal to its question count (1, 1 and 5), "missing": [], "unsure": [] and "equals_key": true against the attempt's key.json. Set 5 and the base and Time Trial use the route reflection:plain. Each replay took about 0.21 s of wa

```bash
rm -rf /tmp/mob19 && mkdir -p /tmp/mob19
cp -R challenges/day-19/mobile-android-day-19-reflection-maze /tmp/mob19/base

# Replay the base, the Time Trial and the Mastery with the current solver
for d in base base/time_trial base/mastery; do
  .venv/bin/python tools/preflight.py --replay /tmp/mob19/$d \
    --solver solvers/mobile-android/codec_search.py
done
```

### analysis: 7. Reproduce offline (command 2)

Never run a tool inside the saved attempt: tools/run.py, even with --offline, rewrites files there. Copy the attempt first. These commands make no Game Master request. They were run from the repository root, and replay left the copy unchanged. Each replay prints "answered" equal to its question count (1, 1 and 5), "missing": [], "unsure": [] and "equals_key": true against the attempt's key.json. Set 5 and the base and Time Trial use the route reflection:plain. Each replay took about 0.21 s of wa

```bash
rm -rf /tmp/mob19armed && mkdir -p /tmp/mob19armed
cp -R challenges/day-19/mobile-android-day-19-reflection-maze /tmp/mob19armed/base
E=
.venv/bin/python $E/tools/preflight.py --replay /tmp/mob19armed/base \
  --solver $E/solvers/mobile-android/codec_search.py
```

### analysis: 7. Reproduce offline (command 3)

Never run a tool inside the saved attempt: tools/run.py, even with --offline, rewrites files there. Copy the attempt first. These commands make no Game Master request. They were run from the repository root, and replay left the copy unchanged. Each replay prints "answered" equal to its question count (1, 1 and 5), "missing": [], "unsure": [] and "equals_key": true against the attempt's key.json. Set 5 and the base and Time Trial use the route reflection:plain. Each replay took about 0.21 s of wa

```python
import base64, json, sys, zipfile
p = json.loads(zipfile.ZipFile(sys.argv[1]).read("assets/huntress_puzzle.json"))
c = p["codec"]
if c == "reflection":                      # Day 19: the code stands in data as it is
    out = p["data"]
elif c == "base64":
    out = base64.b64decode(p["data"]).decode()
elif c == "split":                         # parts[i] goes to position order[i]
    slots = [None] * len(p["parts"])
    for part, pos in zip(p["parts"], p["order"]):
        slots[pos] = part
    out = "".join(slots)
elif c == "xor":                           # base64, then XOR every byte with the one-byte key
    out = bytes(b ^ p["key"] for b in base64.b64decode(p["data"])).decode()
else:
    out = "unknown codec %r" % c
print(p.get("day"), c, out)
```

## Lessons Learned

- The new codec name was the only obstacle, and it was not new in kind. On Day 15, the native codec put the
- The look-ahead staged "reflection", but not this shape. The Day 19 predictions
- The narrative is decoration. The prompt, the ReflectionMaze class, the loopback evidence URL and the
- Row 367 does not yet close this shape on its own. Row 367 was built after the day (commit ;
- Check next time, in this order:

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-19/mobile-android.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-19/mobile-android.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
