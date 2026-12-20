# All the World's a Stager (Day 9, Script Analysis lane)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-ED69C83D08B641EA`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-09/script-analysis.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-09/script-analysis.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt, the same for all three modes: Every stager claims to know who came before it and who comes next. Build the relationship graph from final-byte evidence alone, and expose the stage whose claimed family tree is impossible. No question asks for "the impossible one" as an answer of its own. The questions that touch relationships are the plan fields stage-profile, next-language, stage-count and steps of each descriptor specimen, and each is answered with what that specimen's own plan says (section 3). What is delivered. The base and the Time Trial each deliver one evidence.zip (base 82,338 bytes, SHA-256 770311a8…7a3a15db; Time Trial 82,625 bytes, 2e21b4df…0b3627a5; both variant-specific). The zip itself is not encrypted, but every member is AES-256 encrypted with the password infected. It holds 83 members: the 82 specimens the questions name, plus invoke-python-stage.ps1, which no

## Concept

Eighty-two inert script specimens in ten file types, 695 questions. Day 9 added six specimens that carry their whole analysis plan in a tagged descriptor (HUNTRESS_ANALYSIS_V1:-, the form Day 8 introduced): four Lua files, one Lua "host" file for OpenResty, and one Windows Script Component (.sct scriptlet) holding JScript. It also added two more "advanced Bash syntax" fixtures. The shipped solver read all of it with no new file. Two answers of one Lua file went out as unsure, were probed once each on the untimed base, and were accepted. All three modes were closed 33 seconds after the release. Notes on the table: Our times are the Game Master's stamps in each result.json (solved_by.at: 13:00

## Objective

Reproduce the documented solution for All the World's a Stager (Day 9, Script Analysis lane) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- 3. The solve path by hand (command 2)
- 3. The solve path by hand (command 3)
- 4. How the solver does it

## Tools

python, strings, file, git

## Phases

### exploitation: 3. The solve path by hand

The 615 older ids are solved as on Days 1 to 8 (see writeups/day-0N/script-analysis.md). This section covers the Day 9 additions. Every value shown is from our base variant unless a table says it held in all seven saved variants (the base, the Time Trial and the five Mastery sets). Step 1: open the delivery. The members are AES-encrypted, so the stock unzip cannot read them. 7-Zip can (7zz is Homebrew's 7-Zip, at /opt/homebrew/bin/7zz on this Mac): The base attempt folder also holds the same 83

```bash
mkdir /tmp/sa9-x && cd /tmp/sa9-x
7zz x -pinfected -y /path/to/copy/artifact/evidence.zip
ls | wc -l        # 83
```

**Expected:** shown is from our base variant unless a table says it held in all seven saved variants (the base, the Time Trial and the five Mastery sets).

### exploitation: 3. The solve path by hand (command 2)

The 615 older ids are solved as on Days 1 to 8 (see writeups/day-0N/script-analysis.md). This section covers the Day 9 additions. Every value shown is from our base variant unless a table says it held in all seven saved variants (the base, the Time Trial and the five Mastery sets). Step 1: open the delivery. The members are AES-encrypted, so the stock unzip cannot read them. 7-Zip can (7zz is Homebrew's 7-Zip, at /opt/homebrew/bin/7zz on this Mac): The base attempt folder also holds the same 83

Documented artifact:
-- HUNTRESS_ANALYSIS_V1:B64-dj0zfGxhbmd1YWdlPWx1YXxyb2xl...
local descriptor_54edcde4 = "dj0zfGxhbmd1YWdlPWx1YXxyb2xl..."
local function build_plan_54edcde4()
  return { descriptor = descriptor_54edcde4 }
end
return { build_plan = build_plan_54edcde4 }

**Expected:** shown is from our base variant unless a table says it held in all seven saved variants (the base, the Time Trial and the five Mastery sets).

### exploitation: 3. The solve path by hand (command 3)

The 615 older ids are solved as on Days 1 to 8 (see writeups/day-0N/script-analysis.md). This section covers the Day 9 additions. Every value shown is from our base variant unless a table says it held in all seven saved variants (the base, the Time Trial and the five Mastery sets). Step 1: open the delivery. The members are AES-encrypted, so the stock unzip cannot read them. 7-Zip can (7zz is Homebrew's 7-Zip, at /opt/homebrew/bin/7zz on this Mac): The base attempt folder also holds the same 83

```bash
grep -o 'HUNTRESS_ANALYSIS_V[0-9]*:[A-Z0-9]*-' *.lua host-sct-scriptlet-jscript.js
```

**Expected:** shown is from our base variant unless a table says it held in all seven saved variants (the base, the Time Trial and the five Mastery sets).

### exploitation: 4. How the solver does it

Entry point: solvers/script-analysis/analyze.py, solve_set(questions, files, ctx). It groups the questions by specimen and routes each one. No file was added or changed for Day 9: the newest file in solvers/script-analysis/ is from 2026-10-08 21:33. Layer 1 ran from the armed export /; its commit differs from the repo's HEAD (0e25a0b) only in docs/improvements.md, and its solvers/script-analysis/ equals the repo's folder apart from the agents' scratch_*.py and *_dev.py work files. .lua has no la

Documented artifact:
??{"k":"script.role/lua.stated_v3","o":[["stated","staged_chain"]]}
??{"k":"script.attack/lua.stated_v3","o":[["stated","T1059"]]}

### analysis: 8. Reproduce offline

Never run a tool in place on a saved attempt. Copy it first. The commands below copy the attempt (without the two fuzz folders) and the lane's ledger into a scratch folder and point the tools at that folder with HUNTRESS_CHALLENGES, so the replay reads nothing from and writes nothing to the repo's challenges/. preflight.py --replay makes no Game Master request; a checksum of every file in the copied attempt and ledger was the same before and after all the commands of this section, and git status

```bash
REPO=~/huntress-ctf
PY=$REPO/.venv/bin/python
ID=script-analysis-day-09-stager-relationships
W=$(mktemp -d /tmp/sa9.XXXXXX)
mkdir -p "$W/day-09" "$W/_ledger"
rsync -a --exclude 'fuzz-complex*' "$REPO/challenges/day-09/$ID" "$W/day-09/"
cp "$REPO/challenges/_ledger/script.jsonl" "$W/_ledger/"
A="$W/day-09/$ID"
export HUNTRESS_CHALLENGES="$W" PYTHONDONTWRITEBYTECODE=1

# The base, the Time Trial and the Mastery, each compared with its key.json
for d in "$A" "$A/time_trial" "$A/mastery"; do
  $PY $REPO/tools/preflight.py --replay "$d" --solver $REPO/solvers/script-analysis/analyze.py \
    | grep -E '"(questions|answered|missing|unsure|equals_key|diffs|seconds)"'
done
```

**Expected:** showed "missing": [], "unsure": [], "equals_key": true and "diffs": {}, with answered 695, 695 and 3475, in 0.

### analysis: 8. Reproduce offline (command 2)

Never run a tool in place on a saved attempt. Copy it first. The commands below copy the attempt (without the two fuzz folders) and the lane's ledger into a scratch folder and point the tools at that folder with HUNTRESS_CHALLENGES, so the replay reads nothing from and writes nothing to the repo's challenges/. preflight.py --replay makes no Game Master request; a checksum of every file in the copied attempt and ledger was the same before and after all the commands of this section, and git status

```bash
mkdir -p "$W/before/_ledger"
grep -v '"t":"2026-10-09' "$W/_ledger/script.jsonl" > "$W/before/_ledger/script.jsonl"
HUNTRESS_CHALLENGES="$W/before" $PY $REPO/tools/preflight.py --replay "$A" \
  --solver $REPO/solvers/script-analysis/analyze.py | grep -E '"(answered|got)"'
```

**Expected:** showed "missing": [], "unsure": [], "equals_key": true and "diffs": {}, with answered 695, 695 and 3475, in 0.

### analysis: 8. Reproduce offline (command 3)

Never run a tool in place on a saved attempt. Copy it first. The commands below copy the attempt (without the two fuzz folders) and the lane's ledger into a scratch folder and point the tools at that folder with HUNTRESS_CHALLENGES, so the replay reads nothing from and writes nothing to the repo's challenges/. preflight.py --replay makes no Game Master request; a checksum of every file in the copied attempt and ledger was the same before and after all the commands of this section, and git status

```bash
for c in "$W/before" "$W"; do
  HUNTRESS_CHALLENGES="$c" $PY -c "import sys; sys.path.insert(0, '/tools'); import preflight, lanes; print(preflight.lane_hash('script-analysis', lanes.solver_path('script-analysis'))[:12])"
done
# 32e3acd682f2   the hash of 08:45, before the two probes
# 4585a730f0be   the hash the Time Trial gate stored with its fresh regression (13:00:25Z)
```

**Expected:** showed "missing": [], "unsure": [], "equals_key": true and "diffs": {}, with answered 695, 695 and 3475, in 0.

## Lessons Learned

- One unjudged extension cost two probes and, through them, about 11
- Why only one specimen was unsure. Five of the six new specimens were
- The prompt's puzzle was not a question. "Expose the stage whose claimed
- The gate's Mastery projection used Day 8's shape (a 22 s window); the
- The owner's notes.md lists six new specimens. There were eight: the two
- The complex racer's fuzz left no findings. The attempt folder holds
- What to check first next time: (1) the OPEN lines of the first

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-09/script-analysis.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-09/script-analysis.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
