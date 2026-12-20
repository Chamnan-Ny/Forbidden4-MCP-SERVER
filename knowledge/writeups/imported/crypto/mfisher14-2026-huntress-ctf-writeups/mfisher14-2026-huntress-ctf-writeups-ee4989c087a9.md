# Hatch Careful (Day 5, Script Analysis lane)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D3AD5F2AEC13A693`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-05/script-analysis.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-05/script-analysis.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt, verbatim from attempt.json: Nine Python behaviors come wrapped in fourteen disguises: bytecode, wheels, zipapps, frozen executables, and armored runtimes. Peel each carrier back to its intent without letting anything hatch, and identify the package that tells a different story than its payload. Delivered. One evidence.zip (49,127 bytes; SHA-256 0ad1ebe9...69a599 for our base variant), AES-256 encrypted with the password infected. It holds 45 text files: 4 .ps1, 9 .js, 9 .bat/.cmd, 9 .vbs and 14 .py. Three of the PowerShell files and the 27 JScript, Batch and VBScript files are the earlier days' components on a fresh variant (15 + 3 x 72 = 231 questions). The fourth PowerShell file, invoke-python-stage.ps1, is new and has no question of its own. The new questions. Each of the 14 Python files gets the same nine questions. Ids are python--, where the specimen name has two or three w

## Concept

Forty-four inert script specimens in five languages, 357 questions. Day 5 added fourteen Python specimens (126 questions) to the PowerShell, JScript, Batch and VBScript sets of Days 1 to 4. Every Python specimen stores one encoded plan, and all nine of its answers come from that plan: seven are copied from it, and the role and technique are the judge's names for its step list. Nothing has to be run to read it. Notes on the table: The day released at 09:00; the opener saw the list at 09:00:02 (challenges/day-05/_open/status.jsonl, the listed row). The solve times are the at stamps of the CORRECT rows in each attempt's verdicts.jsonl (09:07:33.8, 09:10:30.9 and 09:10:33.6, cut to the second).

## Objective

Reproduce the documented solution for Hatch Careful (Day 5, Script Analysis lane) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- 3. The solve path by hand (command 2)
- 3. The solve path by hand (command 3)
- 7. Dead ends and lessons

## Tools

python, strings, file

## Phases

### exploitation: 3. The solve path by hand

All commands in this file are run from the repository root. They read the saved deliveries and write only under /tmp/sa5. Step 1: unpack. The system unzip skips every member ("need PK compat. v5.1"), and Python's zipfile cannot read AES either ("That compression method is not supported"); 7-Zip can (7zz is Homebrew's name for it), and so can pyzipper from the repo's .venv. Step 2: read one specimen. Every Python file has the same skeleton, with an eight-hex suffix on each name that differs per f

```bash
A=challenges/day-05/script-analysis-day-05-python-carrier-lab
7zz x -pinfected -o/tmp/sa5/x $A/artifact/evidence.zip
ls /tmp/sa5/x | wc -l             # 45
ls /tmp/sa5/x/*.py | wc -l        # 14

# the same without 7-Zip
.venv/bin/python -c "
import pyzipper
z = pyzipper.AESZipFile('$A/artifact/evidence.zip'); z.setpassword(b'infected'); z.extractall('/tmp/sa5/px')"

# the timed variants, for steps 3 to 5 on more than one set (the Mastery's outer zip has no password)
7zz x -pinfected -o/tmp/sa5/tt $A/time_trial/artifact/evidence.zip
7zz x -o/tmp/sa5/m $A/mastery/artifact/script-analysis-day-05-python-carrier-lab-mastery.zip
7zz x -pinfected -o/tmp/sa5/m1 /tmp/sa5/m/evidence-01.zip
7zz x -pinfected -o/tmp/sa5/m2 /tmp/sa5/m/evidence-02.zip
```

**Expected:** The result is one line of text, the plan.

### exploitation: 3. The solve path by hand (command 2)

All commands in this file are run from the repository root. They read the saved deliveries and write only under /tmp/sa5. Step 1: unpack. The system unzip skips every member ("need PK compat. v5.1"), and Python's zipfile cannot read AES either ("That compression method is not supported"); 7-Zip can (7zz is Homebrew's name for it), and so can pyzipper from the repo's .venv. Step 2: read one specimen. Every Python file has the same skeleton, with an eight-hex suffix on each name that differs per f

```python
MATERIAL_bd6d6600 = "57,104,63,60,61,..."            # the encoded plan
CODEC_bd6d6600 = "decimal_csv|reverse_then_xor|0b"   # representation|transform|key
def load_bd6d6600():     return bytes(int(item) for item in MATERIAL_bd6d6600.split(","))
def decode_bd6d6600(b):  return bytes(value ^ 11 for value in reversed(b))
def recover_bd6d6600():  ...  # decode(load()) inside a wrapper: for, while, a state loop, try, or none
def inspect_bd6d6600():  ...  # returns recover()'s text
def surface_bd6d6600():  return ("plain_functions", "transform_only", "raw_source", "direct_python_exe")
def obfuscation_bd6d6600(): return "transform_only"
def plan_bd6d6600():     ...  # splits the plan into fields; nothing calls it
if os.environ.get("HUNTRESS_INSPECT_ONLY") == "1":
    print(inspect_bd6d6600())
```

**Expected:** The result is one line of text, the plan.

### exploitation: 3. The solve path by hand (command 3)

All commands in this file are run from the repository root. They read the saved deliveries and write only under /tmp/sa5. Step 1: unpack. The system unzip skips every member ("need PK compat. v5.1"), and Python's zipfile cannot read AES either ("That compression method is not supported"); 7-Zip can (7zz is Homebrew's name for it), and so can pyzipper from the repo's .venv. Step 2: read one specimen. Every Python file has the same skeleton, with an eight-hex suffix on each name that differs per f

```bash
grep -n -A2 "CODEC_\|def load_\|def decode_" /tmp/sa5/x/pyc38-recovered.py
```

**Expected:** The result is one line of text, the plan.

### analysis: 7. Dead ends and lessons

Timeline of the base (seven and a half minutes; the two timed modes then took six seconds): Why the shipped solvers answered no Python question. The first cause alone was enough; the other three would each have left answers open behind it (notes.md, notes-plan.md; each is visible in the code): 1. The only key=value crib in plan_codec.CRIBS was v=1|steps=. The Python plan is v=2, so no plan was recovered from any of the 14 files (notes.md; any replay today prints NO PLAN RECOVERED for each .py fi

```bash
.venv/bin/python -c "
import sys; sys.path.insert(0, 'solvers/script-analysis')
import plan_codec
text = open('/tmp/sa5/tt/py2exe-console-recovered.py').read()
print(plan_codec.recover(text, 'py'))                    # None: no v=2 crib any more
plan, how, transform = plan_codec.recover(text, None, [b'v=2|steps='])
print(how, transform, len(plan)); print(plan[-40:])"
# base64 xor_b1 148        (the whole plan has 271 characters)
# =closure_cells|carrier=py2exe_console|wi
```

### analysis: 8. Reproduce offline

No command below makes a request. Work on a copy: tools/run.py rewrites files in an attempt folder unless --no-save is given. All six steps were run on a copy for this write-up, and the copy's files had the same hashes afterwards. Step 2 printed "equals_key": true for all three attempts, with "missing": [] and "unsure": [] (0.16 to 0.18 s, 0.18 s and 0.41 to 0.43 s of solver time). In steps 3 to 5 the runner also prints the generic triage on stderr, a few lines per Python file starting [generic]

```bash
cd ~/huntress-ctf
mkdir -p /tmp/sa5/day-05
cp -R challenges/day-05/script-analysis-day-05-python-carrier-lab /tmp/sa5/day-05/
C=/tmp/sa5/day-05/script-analysis-day-05-python-carrier-lab

# 1. The deliveries are the ones the Game Master named (compare with "sha256" in each attempt.json)
shasum -a 256 $C/artifact/evidence.zip $C/time_trial/artifact/evidence.zip $C/mastery/artifact/*.zip

# 2. Replay each attempt against its key.json: expect "equals_key": true, no "missing", no "unsure"
.venv/bin/python tools/preflight.py --replay $C              # 357 answers
.venv/bin/python tools/preflight.py --replay $C/time_trial   # 357 answers
.venv/bin/python tools/preflight.py --replay $C/mastery      # 714 answers

# 3. The same through the runner, writing nothing; the last line reads
#    RUN result=offline remaining=- unsure=0 missing=0 infra=false
.venv/bin/python tools/run.py script-analysis-day-05-python-carrier-lab \
    solvers/script-analysis/analyze.py --offline $C --no-save --quiet
.venv/bin/python tools/run.py script-analysis-day-05-python-carrier-lab/mastery \
    solvers/script-analysis/analyze.py --offline $C/mastery --no-save --quiet

# 4. What the solver had at release: hide the day's file and 126 answers go missing
#    (answered=231, RUN ... unsure=0 missing=126)
HUNTRESS_TESTING=1 HUNTRESS_HIDE=shapes_py .venv/bin/python tools/run.py \
    script-analysis-day-05-python-carrier-lab solvers/script-analysis/analyze.py \
    --offline $C --no-save --quiet

# 5. What the solver knew before the judge named anything: an empty ledger folder and
#    the Python names of the seed masked. 14 answers come back unsure (GUESS lines with
#    their options, then RUN ... unsure=14 missing=0)
mkdir -p /tmp/sa5/no-ledger
HUNTRESS_CHALLENGES=/tmp/sa5/no-ledger HUNTRESS_TESTING=1 HUNTRESS_LEDGER_MASK='script.*/py*' \
    .venv/bin/python tools/run.py script-analysis-day-05-python-carrier-lab \
    solvers/script-analysis/analyze.py --offline $C --no-save --quiet

# 6. The plan of each Python specimen, as the solver reads it (how, transform, surface tuple, plan)
.venv/bin/python solvers/script-analysis/shapes_py.py $C/members/*.py
.venv/bin/python solvers/script-analysis/shapes_py.py $C/time_trial/members/*.py
.venv/bin/python solvers/script-analysis/shapes_py.py $C/mastery/members/*.py   # "~2" files are set 2
```

**Expected:** returns the four new roles, their techniques and the two launcher techniques as plain answers because the accepted names are in solvers/script-analysis/conventions.

## Lessons Learned

- A new component's ids may have more parts than --.
- Look at the plan's version before anything else. A new version means new
- Parse the specimen's own language where a parser is at hand. ast turned
- A new step list is a fact; its role and technique names are options for
- A hook that makes an earlier path read more also lets that path override the
- HUNTRESS_HIDE does not reach tools/preflight.py --replay: the replay

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-05/script-analysis.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-05/script-analysis.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
