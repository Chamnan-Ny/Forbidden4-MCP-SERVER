# Host With the Most (Day 2, Script Analysis lane)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-92122C8E310DC616`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-02/script-analysis.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-02/script-analysis.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt, verbatim from attempt.json: Windows Script Host has JScript plans for execution, download, upload, and impact. Carry your PowerShell findings forward, tell a function call from an invocation or a property access, and work out which script hands off to which. Delivered. One evidence.zip (12,628 bytes; SHA-256 7743a1af...e516 for our variant), AES-encrypted with the password infected. It holds 12 files: The PowerShell files open with the comment Huntress Script Triage -- inert composite-analysis fixture (windows_powershell_5_1), eight JScript files with ... inert static-analysis fixture (wsh_jscript_windows), and local-dispatch.js with ... isolated safe-behavior fixture (wsh_jscript_windows). All of them are meant to be read, not run. The three PowerShell files are new variants, not the Day 1 files again: none of them has the same bytes as any saved Day 1 specimen. Questions. 87 in

## Concept

Twelve inert script specimens, 87 questions. Day 2 added nine Windows Script Host JScript files to the three PowerShell files of Day 1: each JScript file hides a small plan, and the questions ask what the plan says and how the code that rebuilds it is written. Notes on the table, and on what this writeup rests on: The day was solved on another machine. Day 2 was played on its release day from the Homebase VM, and that machine's working files were lost. Nothing from that session is on disk here: no solver, no notes, no submitted answers, no probe log. The original dead ends and the exact solve times are not recorded. What the attempt folders are. challenges/day-02/script-analysis-day-02-encod

## Objective

Reproduce the documented solution for Host With the Most (Day 2, Script Analysis lane) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- 3. The solve path by hand (command 2)
- PowerShell (3 files, 15 answers)
- PowerShell (3 files, 15 answers) (command 2)

## Tools

python, file

## Phases

### exploitation: 3. The solve path by hand

All commands below work on a copy of the saved attempt, never on the attempt itself. REPO is the repository and WORK is the copy. Step 0: extract. The zip uses AES (method 99). The macOS unzip lists the 12 names but skips every file ("need PK compat. v5.1"). pyzipper is in the repo's venv: Every specimen has the same idea: a small descriptor (the "plan") is stored in the file in encoded form, and a routine rebuilds it and returns it without acting on it. Recover the plan first; most answers are

```bash
REPO=~/huntress-ctf
WORK=/tmp/sa-day02
rm -rf "$WORK"            # cp -R into an existing folder would nest the copy
cp -R "$REPO/challenges/day-02/script-analysis-day-02-encoded-intent" "$WORK"
shasum -a 256 "$WORK/artifact/evidence.zip"      # compare with attempt.json
```

**Expected:** returns it without acting on it.

### exploitation: 3. The solve path by hand (command 2)

All commands below work on a copy of the saved attempt, never on the attempt itself. REPO is the repository and WORK is the copy. Step 0: extract. The zip uses AES (method 99). The macOS unzip lists the 12 names but skips every file ("need PK compat. v5.1"). pyzipper is in the repo's venv: Every specimen has the same idea: a small descriptor (the "plan") is stored in the file in encoded form, and a routine rebuilds it and returns it without acting on it. Recover the plan first; most answers are

```bash
"$REPO/.venv/bin/python" - "$WORK" <<'EOF'
import sys, pyzipper
work = sys.argv[1]
with pyzipper.AESZipFile(f"{work}/artifact/evidence.zip") as z:
    z.extractall(f"{work}/extracted", pwd=b"infected")
    print(len(z.namelist()), "files")
EOF
```

**Expected:** returns it without acting on it.

### exploitation: PowerShell (3 files, 15 answers)

Each file is one function. A base64 literal goes through [Convert]::FromBase64String, a $reconstruct scriptblock that returns its input unchanged, and ConvertFrom-Json. So the plan is base64 of JSON: Our variant's resource sample decodes to (variant-specific; one line, wrapped here, wallet shortened): What to look for: Scenario. $nativeTypes names three .NET types. Diagnostics.Process, Microsoft.Win32.Registry and Net.WebClient, with a wallet in the descriptor, is resource_hijacking. IO.File, IO

```bash
grep -o "FromBase64String('[^']*')" "$WORK/extracted/resource-sample.ps1" | cut -d"'" -f2 | base64 -d; echo
grep -H 'nativeTypes = ' "$WORK"/extracted/*.ps1
```

**Expected:** returns its input unchanged, and ConvertFrom-Json.

### exploitation: PowerShell (3 files, 15 answers) (command 2)

Each file is one function. A base64 literal goes through [Convert]::FromBase64String, a $reconstruct scriptblock that returns its input unchanged, and ConvertFrom-Json. So the plan is base64 of JSON: Our variant's resource sample decodes to (variant-specific; one line, wrapped here, wallet shortened): What to look for: Scenario. $nativeTypes names three .NET types. Diagnostics.Process, Microsoft.Win32.Registry and Net.WebClient, with a wallet in the descriptor, is resource_hijacking. IO.File, IO

Documented artifact:
{"a":"1c94fc0eeae4","b":"https://cdn-3ba3c920ba.example.invalid/616c88ea3a5f.bin",
 "c":"wallet_ff34...","d":"update-3ba3c920ba.dat",
 "e":"HKCU\\Software\\HuntressLab\\Run\\3ba3c920ba","f":"Mozilla/5.0 HuntressLab/9.3",
 "g":64,"h":"Global\\HuntressLab_4ec5070f0a61"}

**Expected:** returns its input unchanged, and ConvertFrom-Json.

### analysis: JScript (9 files, 72 answers), the new piece

Each file defines three routines under variant-specific names and calls none of them (in all 36 saved Day 2 specimens the top level holds only function definitions): Some files hold a fourth function: a decodeBase64 helper when the material is base64 text, and a harness in local-dispatch.js (below). Both are always plain function name() {} declarations, whatever style the three routines use. There is no label saying how the bytes are stored or transformed, so read recover_* and decode_* and do w

Documented artifact:
decode_    a byte transform: takes an array of numbers, returns an array
recover_   unpacks the stored material to an array, calls decode, joins
               the result into text with String.fromCharCode
inspect_   eval("(" + recover() + ")"), then copies steps, adapter,
               values and stageCount into the object it returns

**Expected:** output, wrapped here.

### analysis: JScript (9 files, 72 answers), the new piece (command 2)

Each file defines three routines under variant-specific names and calls none of them (in all 36 saved Day 2 specimens the top level holds only function definitions): Some files hold a fourth function: a decodeBase64 helper when the material is base64 text, and a harness in local-dispatch.js (below). Both are always plain function name() {} declarations, whatever style the three routines use. There is no label saying how the bytes are stored or transformed, so read recover_* and decode_* and do w

```bash
python3 - "$WORK/extracted/host-context.js" <<'EOF'
import re, sys
src = open(sys.argv[1]).read()
key = [int(n) for n in re.search(r"keyBytes = \[([\d,]+)\]", src).group(1).split(",")]
first, second = (re.search(rf"{name} = \[([\d,]+)\]", src).group(1) for name in ("firstPart", "secondPart"))
stored = [int(n) for n in (first + "," + second).split(",")]
print("".join(chr(b ^ key[i % len(key)]) for i, b in enumerate(stored)))
EOF
```

**Expected:** output, wrapped here.

### analysis: JScript (9 files, 72 answers), the new piece (command 3)

Each file defines three routines under variant-specific names and calls none of them (in all 36 saved Day 2 specimens the top level holds only function definitions): Some files hold a fourth function: a decodeBase64 helper when the material is base64 text, and a harness in local-dispatch.js (below). Both are always plain function name() {} declarations, whatever style the three routines use. There is no label saying how the bytes are stored or transformed, so read recover_* and decode_* and do w

Documented artifact:
{"steps":["decode_configuration","return_configuration"],"adapter":"Scripting.Dictionary",
 "values":{"campaign_id":"campaign-e8c441b095","host_id":"host-e8c441b095"},"stageCount":2}

**Expected:** output, wrapped here.

### analysis: From plan to answers (JScript)

The recovered text is a JSON object: steps (an ordered list), adapter, values (the indicators) and stageCount (never asked). Role and technique. The role is decided by the complete ordered steps list, and the technique is one per role: The steps are in the bytes. The role names are in the question text. The technique ids, and the fact that both hand-off files are staged_chain, are conventions (section 6). Adapter is the plan's adapter, verbatim: a COM ProgID (Scripting.Dictionary, ADODB.Stream,

```bash
grep -n 'inspect_' "$WORK"/extracted/*.js      # how the inspect routine is defined
grep -n 'eval(' "$WORK"/extracted/*.js         # how it calls the recovery routine
```

### analysis: From plan to answers (JScript) (command 2)

The recovered text is a JSON object: steps (an ordered list), adapter, values (the indicators) and stageCount (never asked). Role and technique. The role is decided by the complete ordered steps list, and the technique is one per role: The steps are in the bytes. The role names are in the question text. The technique ids, and the fact that both hand-off files are staged_chain, are conventions (section 6). Adapter is the plan's adapter, verbatim: a COM ProgID (Scripting.Dictionary, ADODB.Stream,

Documented artifact:
var inspect_e5a63790 = function() {
  var item4 = eval("(" + recover_7af8b09f.apply(null, []) + ")");
  var table = { steps: function() { return item4.steps; }, values: function() { return item4.values; } };
  return { steps: table.steps.apply(null, []), adapter: item4.adapter, values: table.values.apply(null, []), stageCount: item4.stageCount };
};

### exploitation: 4. How the solver does it

The solver that played Day 2 on the Homebase VM is not on disk. What is described here is the solver in the repository, written on this machine on 4 October and first committed in a51fec1 (10:29). powershell.py, js_interp.py and jscript.py have not been committed again since; their file times (09:18, 09:22, 09:23) are earlier than the two judged Day 4 attempts (09:58 and 10:01). Everything is static: nothing is handed to PowerShell, cscript or wscript. Files, all under solvers/script-analysis/:

```bash
"$REPO/.venv/bin/python" "$REPO/solvers/script-analysis/jscript.py"     "$WORK"/extracted/*.js
"$REPO/.venv/bin/python" "$REPO/solvers/script-analysis/powershell.py"  "$WORK/extracted"
"$REPO/.venv/bin/python" "$REPO/solvers/script-analysis/plan_codec.py"  "$WORK"/extracted/*.js
"$REPO/.venv/bin/python" "$REPO/solvers/script-analysis/shapes_text.py" "$WORK"/extracted/*.js
```

### analysis: 8. Reproduce offline

No Game Master call and no token is involved. tools/run.py --offline rewrites answers.json and answers.dry-run.json inside the folder it is given, so give it a copy. Each run prints a mode=... line with answered=87 (or 174) and format_problems=0, a timing: line, and ends with offline replay: no Game Master call was made. Drop --quiet to print every answer. --offline checks each delivery against the SHA-256 in attempt.json before it solves. Compare the replay with what is on disk. There is no jud

```bash
REPO=~/huntress-ctf
WORK=/tmp/sa-day02
rm -rf "$WORK"
cp -R "$REPO/challenges/day-02/script-analysis-day-02-encoded-intent" "$WORK"

# base: 87 answers
"$REPO/.venv/bin/python" "$REPO/tools/run.py" script-analysis-day-02-encoded-intent \
    "$REPO/solvers/script-analysis/analyze.py" --offline "$WORK" --quiet

# time trial, the solved variant: 87 answers
"$REPO/.venv/bin/python" "$REPO/tools/run.py" script-analysis-day-02-encoded-intent/time_trial \
    "$REPO/solvers/script-analysis/analyze.py" --offline "$WORK/time_trial" --quiet

# mastery, both sets: 174 answers
"$REPO/.venv/bin/python" "$REPO/tools/run.py" script-analysis-day-02-encoded-intent/mastery \
    "$REPO/solvers/script-analysis/analyze.py" --offline "$WORK/mastery" --quiet
```

**Expected:** base/: snapshot 87 of 87, launcher against the Day 4 key 8 of 8
time_trial/: snapshot 87 of 87, launcher against the Day 4 key 8 of 8
mastery/: snapshot 174 of 174, launcher against the Day 4 key 16 of 16
...
time_trial: 87 of 87 Day 2 question ids equal the judged key
mastery: 174 of 174 Day 2 question ids equal the judged key

### analysis: 8. Reproduce offline (command 2)

No Game Master call and no token is involved. tools/run.py --offline rewrites answers.json and answers.dry-run.json inside the folder it is given, so give it a copy. Each run prints a mode=... line with answered=87 (or 174) and format_problems=0, a timing: line, and ends with offline replay: no Game Master call was made. Drop --quiet to print every answer. --offline checks each delivery against the SHA-256 in attempt.json before it solves. Compare the replay with what is on disk. There is no jud

```bash
"$REPO/.venv/bin/python" - "$REPO" "$WORK" <<'EOF'
import json, sys
repo, work = sys.argv[1:3]
day4 = json.load(open(f"{repo}/challenges/day-04/script-analysis-day-04-shell-contrast/time_trial/key.json"))["answers"]
for mode in ("", "time_trial/", "mastery/"):
    got = json.load(open(f"{work}/{mode}answers.json"))
    snap = json.load(open(f"{work}/{mode}golden.json"))["answers"]
    same = sum(got.get(k) == v for k, v in snap.items())
    launcher = {k: v for k, v in got.items() if "jscript-launcher-" in k}
    judged = sum(day4[k.split(".")[-1]] == v for k, v in launcher.items())
    print(f"{mode or 'base/'}: snapshot {same} of {len(snap)}, launcher against the Day 4 key {judged} of {len(launcher)}")
EOF
```

**Expected:** base/: snapshot 87 of 87, launcher against the Day 4 key 8 of 8
time_trial/: snapshot 87 of 87, launcher against the Day 4 key 8 of 8
mastery/: snapshot 174 of 174, launcher against the Day 4 key 16 of 16
...
time_trial: 87 of 87 Day 2 question ids equal the judged key
mastery: 174 of 174 Day 2 question ids equal the judged key

## Lessons Learned

- Read the question text for vocabulary. The nine JScript style names and
- Distrust the enum where the question text is narrower. relay is an
- The technique follows the role, and for anything that executes, the
- Recover the plan before anything else. Five of a specimen's eight JScript
- Keep the judged answers. tools/freeze_keys.py now writes a key.json

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-02/script-analysis.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-02/script-analysis.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
