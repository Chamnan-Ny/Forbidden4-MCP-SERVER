# Day 22 — Main Character Energy (Metadata Forensics)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D36EBFBC0CA1A963`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-22/metadata-forensics.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-22/metadata-forensics.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (identical across all three modes): Java archives contain libraries, applications, and nested dependencies whose manifests disagree with their launchers. Determine what is runnable and where execution begins. What is delivered. One ZIP named metadata-day-22-evidence.zip (base sha256 begins 8cbaee5d…). The base delivery is deliberately minimal — it holds exactly one member: The JAR itself is an ordinary ZIP and contains four members: The question. The base attempt has a single question/answer id: The timed modes are cumulative: the Time Trial and Mastery re-ask one question per earlier day plus a few "identity" warm-ups and a synthesis question, with the new jar.main_class id as the day's addition. Those are listed in §5; the base is this one id only.

## Concept

Prompt (identical across all three modes): Java archives contain libraries, applications, and nested dependencies whose manifests disagree with their launchers. Determine what is runnable and where execution begins. What is delivered. One ZIP named metadata-day-22-evidence.zip (base sha256 begins 8cbaee5d…). The base delivery is deliberately minimal — it holds exactly one member: The JAR itself is an ordinary ZIP and contains four members: The question. The base attempt has a single question/answer id: The timed modes are cumulative: the Time Trial and Mastery re-ask one question per earlier day plus a few "identity" warm-ups and a synthesis question, with the new jar.main_class id as the day's addition. Those are listed in §5; the base is this one id only.

## Objective

Reproduce the documented solution for Day 22 — Main Character Energy (Metadata Forensics) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. The task
- 2. The solve path, by hand
- 2. The solve path, by hand (command 2)
- 3. How the solver does it

## Tools

python, file

## Phases

### analysis: 1. The task

Prompt (identical across all three modes): Java archives contain libraries, applications, and nested dependencies whose manifests disagree with their launchers. Determine what is runnable and where execution begins. What is delivered. One ZIP named metadata-day-22-evidence.zip (base sha256 begins 8cbaee5d…). The base delivery is deliberately minimal — it holds exactly one member: The JAR itself is an ordinary ZIP and contains four members: The question. The base attempt has a single question/ans

Documented artifact:
META-INF/MANIFEST.MF                  111 bytes
arena/evidence/ArtifactMain.class     370 bytes
evidence/header.bin                     8 bytes
evidence/marker.txt                    13 bytes

**Expected:** application-001.jar      1146 bytes

### exploitation: 2. The solve path, by hand

Everything you need is in the manifest. The steps: a. Open the outer evidence zip and pull the JAR. b. A JAR is a ZIP — list it and read the manifest. The manifest always lives at META-INF/MANIFEST.MF. The raw bytes use CRLF line endings and end with a blank line (…Main-Class: arena.evidence.ArtifactMain\r\nCreated-By: …\r\n\r\n), which is the normal JAR-manifest shape. c. Read Main-Class off the main section. The value is arena.evidence.ArtifactMain (this value is the same in every set and vari

```bash
mkdir /tmp/d22 && cd /tmp/d22
unzip -o path/to/metadata-day-22-evidence.zip        # -> application-001.jar
```

**Expected:** Manifest-Version: 1.0
Main-Class: arena.evidence.ArtifactMain
Created-By: Huntress Artifact Assembly Line

### exploitation: 2. The solve path, by hand (command 2)

Everything you need is in the manifest. The steps: a. Open the outer evidence zip and pull the JAR. b. A JAR is a ZIP — list it and read the manifest. The manifest always lives at META-INF/MANIFEST.MF. The raw bytes use CRLF line endings and end with a blank line (…Main-Class: arena.evidence.ArtifactMain\r\nCreated-By: …\r\n\r\n), which is the normal JAR-manifest shape. c. Read Main-Class off the main section. The value is arena.evidence.ArtifactMain (this value is the same in every set and vari

```bash
unzip -p application-001.jar META-INF/MANIFEST.MF
```

**Expected:** Manifest-Version: 1.0
Main-Class: arena.evidence.ArtifactMain
Created-By: Huntress Artifact Assembly Line

### exploitation: 3. How the solver does it

The lane solver is solvers/metadata-forensics/properties_strict.py, a strict wrapper over the reader packs. It keys on the *property* in the question (jar.main_class), never on the fixed id, because the id changes with the variant. The read itself is two tiny functions in solvers/metadata-forensics/readers_more.py: _manifest(d) — treats the delivered bytes as a ZIP, pulls META-INF/MANIFEST.MF, normalises CR/CRLF to LF, folds continuation lines (leading space) back onto the previous line, stops a

```python
fam(r"jar_(main_class|created_by|implementation_version|implementation_title|…"
    r"|automatic_module_name|build_jdk|built_by|manifest_version)", "text",
    lazy("jar_main_attribute"))
```

**Expected:** returns {canonical-key: [values]}.

### exploitation: 3. How the solver does it (command 2)

The lane solver is solvers/metadata-forensics/properties_strict.py, a strict wrapper over the reader packs. It keys on the *property* in the question (jar.main_class), never on the fixed id, because the id changes with the variant. The read itself is two tiny functions in solvers/metadata-forensics/readers_more.py: _manifest(d) — treats the delivered bytes as a ZIP, pulls META-INF/MANIFEST.MF, normalises CR/CRLF to LF, folds continuation lines (leading space) back onto the previous line, stops a

Documented artifact:
"shipped": {"d22-jar-001-jar-main-class":
  {"kind": "unsure", "key": "metadata.format/jar.main_class",
   "options": [["raw", "arena.evidence.ArtifactMain"]]}}

**Expected:** returns {canonical-key: [values]}.

### analysis: 7. Reproduce offline

All commands read saved bytes only; none talks to the Game Master. Work on a copy so no tool rewrites the saved attempt.

```bash
cd ~/huntress-ctf
ART=challenges/day-22/metadata-forensics-day-22-main-character-energy

# a) Read the answer straight from the manifest
mkdir -p /tmp/d22 && cd /tmp/d22
cp "$OLDPWD/$ART/artifact/metadata-day-22-evidence.zip" .
unzip -o metadata-day-22-evidence.zip                 # -> application-001.jar
unzip -p application-001.jar META-INF/MANIFEST.MF | grep '^Main-Class:'
# Main-Class: arena.evidence.ArtifactMain
```

### analysis: 7. Reproduce offline (command 2)

All commands read saved bytes only; none talks to the Game Master. Work on a copy so no tool rewrites the saved attempt.

```bash
# b) Reproduce the solver's read on the base (no Game Master call)
cd ~/huntress-ctf
.venv/bin/python -I - <<'PY'
import sys, json, zipfile
sys.path.insert(0, "solvers/metadata-forensics"); sys.path.insert(0, "solvers/common")
import properties_strict as ps
B = "challenges/day-22/metadata-forensics-day-22-main-character-energy"
att = json.load(open(B + "/attempt.json"))
zf  = B + "/artifact/metadata-day-22-evidence.zip"
zb  = open(zf, "rb").read()
z   = zipfile.ZipFile(zf)
files = {"metadata-day-22-evidence.zip": zb}
for n in z.namelist(): files[n] = z.read(n)
q = dict(att["questions"][0]); q["qid"] = q["id"]; q["answer_id"] = q["id"]; q["member"] = "application-001.jar"
ctx = {"set": 0, "delivery_name": "metadata-day-22-evidence.zip", "delivery": zb, "attempt": att}
print(ps.solve_set([q], files, ctx))
# {'d22-jar-001-jar-main-class': 'arena.evidence.ArtifactMain'}
PY
```

### analysis: 7. Reproduce offline (command 3)

All commands read saved bytes only; none talks to the Game Master. Work on a copy so no tool rewrites the saved attempt.

```bash
# c) Replay the whole base/Time Trial/Mastery offline against the saved keys.
#    Copy the attempt out first — tools/run.py and friends rewrite the attempt
#    folder in place, even with --offline.
cd ~/huntress-ctf
rm -rf /tmp/d22-attempt
cp -R "$ART" /tmp/d22-attempt
# From /tmp the lane can't be inferred from the path, so name the solver explicitly.
SOLVER=solvers/metadata-forensics/properties_strict.py
.venv/bin/python tools/preflight.py --replay /tmp/d22-attempt            --solver "$SOLVER"
.venv/bin/python tools/preflight.py --replay /tmp/d22-attempt/time_trial --solver "$SOLVER"
.venv/bin/python tools/preflight.py --replay /tmp/d22-attempt/mastery    --solver "$SOLVER"
# Each prints a JSON report ending in "errors": [] with no "snapshot_diffs":
# a clean replay that reproduces the saved key.json.
```

## Lessons Learned

- Nothing cost time. The whole family closed inside ~11 seconds of the release,
- Why Day 22 was easy and those were hard: the JAR manifest reader was built a
- What to check first next time a JAR/manifest field appears: (1) read

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-22/metadata-forensics.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-22/metadata-forensics.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
