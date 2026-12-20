# Expansion Pack (Day 3, Script Analysis lane)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AD7D826DF90158EC`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-03/script-analysis.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-03/script-analysis.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt, verbatim from attempt.json (challenge name "Expansion Pack"): cmd.exe expands percents, delays expansion, CALLs twice, and bends FOR loops into indirection. Reconstruct every variable exactly as the interpreter would see it — without executing a single line — then follow the staged chain to its final handoff. Delivered. One evidence.zip, AES-encrypted with the password infected. Sizes and hashes are of our variants: Each zip holds the same 21 file names: The PowerShell files open with the comment Huntress Script Triage -- inert composite-analysis fixture (windows_powershell_5_1), eight JScript files with inert static-analysis fixture (wsh_jscript_windows) and local-dispatch.js with isolated safe-behavior fixture. The Batch files have no such header: they open with @echo off and setlocal EnableExtensions EnableDelayedExpansion, followed by three rem HUNTRESS-... comment lines (COD

## Concept

Twenty-one inert script specimens in three languages, 159 questions. Day 3 added nine Batch (cmd.exe) specimens to the PowerShell and JScript sets of Days 1 and 2. Each Batch file hides a small plan cut into four variables, and the questions ask what the plan says, how cmd.exe puts the variable back together, and what steers execution to that point. Times below are US Eastern (EDT); the attempt files store UTC, four hours ahead. Notes on the table, and on what this writeup rests on: The day was solved on another machine. Day 3 was played on its release day from the Homebase VM, and that machine's working files were lost (the deep dive in challenges/_retro/deep-dive-batch-dotnet.json puts it

## Objective

Reproduce the documented solution for Expansion Pack (Day 3, Script Analysis lane) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- 3. The solve path by hand (command 2)
- PowerShell (3 files, 15 answers)
- PowerShell (3 files, 15 answers) (command 2)

## Tools

curl, python, file

## Phases

### exploitation: 3. The solve path by hand

All commands work on a copy of the saved attempt, never on the attempt itself. Step 0: extract. The zip uses AES. The macOS unzip lists the 21 names but skips every file ("need PK compat. v5.1"). pyzipper is in the repo's venv: The extracted folder is identical to the x/ folder already saved inside the attempt's artifact/ folder. The commands below use the system python3 (standard library only). Every specimen has the same idea: a small plan is stored in the file in an encoded or cut-up form, an

```bash
REPO=~/huntress-ctf
W=/tmp/sa-day03
rm -rf "$W"      # cp -R into an existing folder would nest the copy
cp -R "$REPO/challenges/day-03/script-analysis-day-03-batch-expansion" "$W"
shasum -a 256 "$W/artifact/evidence.zip"     # compare with attempt.json
```

**Expected:** returns it without acting on it.

### exploitation: 3. The solve path by hand (command 2)

All commands work on a copy of the saved attempt, never on the attempt itself. Step 0: extract. The zip uses AES. The macOS unzip lists the 21 names but skips every file ("need PK compat. v5.1"). pyzipper is in the repo's venv: The extracted folder is identical to the x/ folder already saved inside the attempt's artifact/ folder. The commands below use the system python3 (standard library only). Every specimen has the same idea: a small plan is stored in the file in an encoded or cut-up form, an

```bash
"$REPO/.venv/bin/python" - <<EOF
import pyzipper
with pyzipper.AESZipFile("$W/artifact/evidence.zip") as z:
    z.extractall("$W/extracted", pwd=b"infected")
    print(len(z.namelist()), "files")
EOF
E="$W/extracted"
```

**Expected:** returns it without acting on it.

### exploitation: PowerShell (3 files, 15 answers)

Each file is one function. A base64 literal goes through [Convert]::FromBase64String, a $reconstruct scriptblock that returns its input unchanged (in all four saved Day 3 sets), and ConvertFrom-Json. So the plan is base64 of JSON: Our variant's collection sample decodes to (variant-specific; one line, wrapped here): Scenario. $nativeTypes names three .NET types. Process, Registry and WebClient with a wallet in the descriptor is resource_hijacking. File, ZipFile and HttpWebRequest with a file lis

```bash
grep -o "FromBase64String('[^']*')" "$E/collection-sample.ps1" | cut -d"'" -f2 | base64 -d
grep -H 'nativeTypes = ' "$E"/*.ps1
```

**Expected:** returns its input unchanged (in all four saved Day 3 sets), and ConvertFrom-Json.

### exploitation: PowerShell (3 files, 15 answers) (command 2)

Each file is one function. A base64 literal goes through [Convert]::FromBase64String, a $reconstruct scriptblock that returns its input unchanged (in all four saved Day 3 sets), and ConvertFrom-Json. So the plan is base64 of JSON: Our variant's collection sample decodes to (variant-specific; one line, wrapped here): Scenario. $nativeTypes names three .NET types. Process, Registry and WebClient with a wallet in the descriptor is resource_hijacking. File, ZipFile and HttpWebRequest with a file lis

Documented artifact:
{"a":"617d8819955b","b":"https://cdn-934fbbe664.example.invalid/92aa7ecf9ec4.bin",
 "c":["update-934fbbe664.dat","Login Data","Cookies"],"d":"stage-617d8819955b.zip",
 "e":"Global\\HuntressLab_d120837ae6b3","f":"Mozilla/5.0 HuntressLab/7.9"}

**Expected:** returns its input unchanged (in all four saved Day 3 sets), and ConvertFrom-Json.

### analysis: JScript (9 files, 72 answers)

Three routines under variant-specific names: decode_* (a byte transform), recover_* (unpacks stored bytes, calls decode, joins characters) and inspect_* (calls recover, evals the text and copies steps, adapter, values, stageCount). The recovered text is a JSON object. Nothing labels how the bytes are stored, so read the two routines and do what they do. In our host-context.js (variant-specific) the material is decimal text split on and the decode routine only copies the array: The other eight fi

```bash
python3 - "$E/host-context.js" <<'EOF'
import re, sys
src = open(sys.argv[1]).read()
packed = re.search(r'packedText = "([^"]+)"', src).group(1)
print("".join(chr(int(n)) for n in packed.split("-")))
EOF
```

### analysis: JScript (9 files, 72 answers) (command 2)

Three routines under variant-specific names: decode_* (a byte transform), recover_* (unpacks stored bytes, calls decode, joins characters) and inspect_* (calls recover, evals the text and copies steps, adapter, values, stageCount). The recovered text is a JSON object. Nothing labels how the bytes are stored, so read the two routines and do what they do. In our host-context.js (variant-specific) the material is decimal text split on and the decode routine only copies the array: The other eight fi

Documented artifact:
{"steps":["decode_configuration","return_configuration"],"adapter":"Scripting.FileSystemObject",
 "values":{"campaign_id":"campaign-fe05c30dee","host_id":"host-fe05c30dee"},"stageCount":2}

### analysis: Batch (9 files, 72 answers), the new piece

What a specimen looks like. Our host-context.cmd, with the long material line cut short (variant-specific): Read it top to bottom: Run with no argument, the script exits at once. --inspect jumps to the part that rebuilds the plan and echoes it; --plan echoes one descriptive line (here set HUNTRESS_HOST=...; in the other files a sentence such as certutil.exe GET then dispatch memory). Only the --inspect path matters. Four set lines hold the plan in clear text, cut at arbitrary places. A block tha

Documented artifact:
@echo off
setlocal EnableExtensions EnableDelayedExpansion
rem HUNTRESS-CODEC:base64_literal|identity
rem HUNTRESS-MATERIAL:dj0xfHN0ZXBzPWRlY29kZV9jb25maWd1cmF0aW9uLHJldHVy...
rem HUNTRESS-EXTENSION:bat
if /i "%~1"=="--inspect" goto :HUNTRESS_INSPECT
if /i "%~1"=="--plan" goto :HUNTRESS_PLAN
exit /b 0
:HUNTRESS_INSPECT
SeT "fragment0=v=1|steps=decode_configuration,return_config"
SeT "fragment1=uration|adapter=call|stage_count=1|graph=sam"
SeT "fragment2=e_language|next_language=none|campaign_id=ca"
SeT "fragment3=mpaign-b6bedbf92f|host_id=host-b6bedbf92f"
goto :HUNTRESS_SEPARATOR_DONE
(ver >nul) || (rem HUNTRESS separator double pipe)
:HUNTRESS_SEPARATOR_DONE
set "neutral_dead_label=0f5e5826"
ver >nul
if errorlevel 1 exit /b 1
set "recovered_configuration="
for %%G in (0 1 2 3) do call set "recovered_configuration=%%recovered_configuration%%%%fragment%%G%%"
echo(!recovered_configuration!
exit /b 0
:HUNTRESS_UNUSED
goto :HUNTRESS_PLAN
:HUNTRESS_PLAN
echo set HUNTR

**Expected:** shows off a command separator (&, &&, || or |), then one "neutral" statement (set "neutral_.

### analysis: Batch (9 files, 72 answers), the new piece (command 2)

What a specimen looks like. Our host-context.cmd, with the long material line cut short (variant-specific): Read it top to bottom: Run with no argument, the script exits at once. --inspect jumps to the part that rebuilds the plan and echoes it; --plan echoes one descriptive line (here set HUNTRESS_HOST=...; in the other files a sentence such as certutil.exe GET then dispatch memory). Only the --inspect path matters. Four set lines hold the plan in clear text, cut at arbitrary places. A block tha

```bash
python3 - "$E/host-context.cmd" <<'EOF'
import re, sys
src = open(sys.argv[1], newline="").read()
parts = re.findall(r'(?im)^set\s+"?[A-Za-z_]+(\d)=(.*?)"?(?:&\s*rem.*)?\r?$', src)
print("".join(v.replace("^|", "|") for n, v in sorted(parts) if n < "4"))
EOF
```

**Expected:** shows off a command separator (&, &&, || or |), then one "neutral" statement (set "neutral_.

### analysis: Batch (9 files, 72 answers), the new piece (command 3)

What a specimen looks like. Our host-context.cmd, with the long material line cut short (variant-specific): Read it top to bottom: Run with no argument, the script exits at once. --inspect jumps to the part that rebuilds the plan and echoes it; --plan echoes one descriptive line (here set HUNTRESS_HOST=...; in the other files a sentence such as certutil.exe GET then dispatch memory). Only the --inspect path matters. Four set lines hold the plan in clear text, cut at arbitrary places. A block tha

Documented artifact:
v=1|steps=decode_configuration,return_configuration|adapter=call|stage_count=1|graph=same_language|next_language=none|campaign_id=campaign-b6bedbf92f|host_id=host-b6bedbf92f

**Expected:** shows off a command separator (&, &&, || or |), then one "neutral" statement (set "neutral_.

### exploitation: 4. How the solver does it

Everything is static. Nothing is handed to cmd.exe, cscript or PowerShell. The solver that solved Day 3 on 3 October is not recorded; what is described here was built on this machine on 4 October (first commit at 10:29, the Batch analyzer hardened in commits 288d72e and ebbe3aa that afternoon). Files, all under solvers/script-analysis/: How batch.py answers one specimen (analyze): 1. Plan, three ways. recover_plan walks script --inspect in Cmd and takes the echoed line that has the shape of a pl

```bash
"$REPO/.venv/bin/python" "$REPO/solvers/script-analysis/batch.py" "$E"/*.cmd "$E"/*.bat
"$REPO/.venv/bin/python" "$REPO/solvers/script-analysis/bat_synth.py" "$E/local-dispatch.bat"
"$REPO/.venv/bin/python" "$REPO/solvers/script-analysis/jscript.py" "$E"/*.js
"$REPO/.venv/bin/python" "$REPO/solvers/script-analysis/powershell.py" "$E"
```

**Fallback:** if it and the material differ, the difference is printed and the material answers; if the walk fails, the material answers.

### analysis: 8. Reproduce offline

No Game Master call and no token is involved. tools/run.py --offline rewrites answers.json and answers.dry-run.json inside the folder it is given, so give it a copy. Each run prints a mode=... line with answered=159 (or 318) and format_problems=0, and ends with offline replay: no Game Master call was made. Drop --quiet to print every answer. ONLY=batch in front of a command limits it to the 72 Batch answers; the run then reports answered=72 format_problems=87 with a CHECK ... no answer line for

```bash
REPO=~/huntress-ctf
W=/tmp/sa-day03
rm -rf "$W"
cp -R "$REPO/challenges/day-03/script-analysis-day-03-batch-expansion" "$W"
ID=script-analysis-day-03-batch-expansion
SOLVER="$REPO/solvers/script-analysis/analyze.py"

# base: 159 answers
"$REPO/.venv/bin/python" "$REPO/tools/run.py" $ID "$SOLVER" --offline "$W" --quiet

# time trial: 159 answers
"$REPO/.venv/bin/python" "$REPO/tools/run.py" $ID/time_trial "$SOLVER" --offline "$W/time_trial" --quiet

# mastery, both sets: 318 answers
"$REPO/.venv/bin/python" "$REPO/tools/run.py" $ID/mastery "$SOLVER" --offline "$W/mastery" --quiet
```

**Expected:** returns the answers of the a51fec1 snapshot (the Batch analyzer itself was changed twice since), not that the judge accepted these values: Expected output: base 159 of 159, /time_trial 159 of 159, /mastery 318 of 318.

### analysis: 8. Reproduce offline (command 2)

No Game Master call and no token is involved. tools/run.py --offline rewrites answers.json and answers.dry-run.json inside the folder it is given, so give it a copy. Each run prints a mode=... line with answered=159 (or 318) and format_problems=0, and ends with offline replay: no Game Master call was made. Drop --quiet to print every answer. ONLY=batch in front of a command limits it to the 72 Batch answers; the run then reports answered=72 format_problems=87 with a CHECK ... no answer line for

```bash
"$REPO/.venv/bin/python" - "$W" <<'EOF'
import json, sys
root = sys.argv[1]
for sub in ("", "/time_trial", "/mastery"):
    got = json.load(open(root + sub + "/answers.json"))
    gold = json.load(open(root + sub + "/golden.json"))["answers"]
    print(sub or "base", sum(got.get(k) == v for k, v in gold.items()), "of", len(gold))
EOF
```

**Expected:** returns the answers of the a51fec1 snapshot (the Batch analyzer itself was changed twice since), not that the judge accepted these values: Expected output: base 159 of 159, /time_trial 159 of 159, /mastery 318 of 318.

## Lessons Learned

- Freeze the accepted answers when a challenge turns CORRECT, next to the
- Look for the in-file codec label. rem HUNTRESS-CODEC: and
- Use the untimed base for every label it can teach, one answer per
- Start from names already accepted in the lane, not from the code's own
- One variant is not a test set. The for /l wrapper and the v_a naming

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-03/script-analysis.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-03/script-analysis.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
