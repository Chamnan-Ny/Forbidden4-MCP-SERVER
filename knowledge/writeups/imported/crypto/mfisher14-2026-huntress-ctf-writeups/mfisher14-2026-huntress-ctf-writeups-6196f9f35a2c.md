# Power Play (Day 1, Script Analysis lane)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5A3CB4CBA0A456D4`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-01/script-analysis.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-01/script-analysis.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt, verbatim from attempt.json: Three PowerShell specimens are on the table, and none of them will ever run. That's fine, because you only need to read them. Classify each script's intent, map its primary ATT&CK technique, and pull out the exact indicators sitting in plain sight. Delivered. One evidence.zip (2,465 bytes; SHA-256 07e61f33...d3e5 for our variant), AES-encrypted with the password infected. It holds three files: resource-sample.ps1 (1,038 bytes), collection-sample.ps1 (957) and impact-sample.ps1 (942). Each is 14 lines of ASCII and opens with the comment Huntress Script Triage -- inert composite-analysis fixture (windows_powershell_5_1). They are meant to be read, not run. Questions. 15, five per file, all with trim normalization. Three are enum, three are mitre_attack_id (T#### or T####.###) and nine are exact_text ("exact artifact-derived value only, without quotes or

## Concept

Three inert PowerShell specimens and 15 questions: what each script is for, which ATT&CK technique it stands for, and three indicators hidden in each. This is the first component of a cumulative lane: Days 2, 3 and 4 ask the same 15 questions again, on fresh variants, next to their own new languages. Notes on the table: Day 1 was played on its release day (2026-10-01, the date in started_at) from another machine, the Homebase VM. No file in the Day 1 folders says so: it comes from the brief for this writeup and from the retrospective (challenges/_retro/understand-day4.json), which speaks of "the Days 1-3 Homebase run" and says the VM holding it is now off. None of that machine's Day 1 workin

## Objective

Reproduce the documented solution for Power Play (Day 1, Script Analysis lane) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- 3. The solve path by hand (command 2)
- 3. The solve path by hand (command 3)
- 4. How the solver does it

## Tools

python, strings, file

## Phases

### exploitation: 3. The solve path by hand

All commands work on a copy of the saved attempt, never on the attempt itself. Each block sets the variables it uses, so it can be pasted into a fresh shell. Step 0: extract. The zip uses AES (method 99). The macOS unzip lists the three names and skips each one with "need PK compat. v5.1 (can do v4.5)". pyzipper is in the repo's venv; 7zz x -pinfected gives the same three files. Step 1: read one file. All three have the same shape. This is our resource-sample.ps1 with the base64 literal shortene

```bash
REPO=~/huntress-ctf
W=/tmp/sa-day01
rm -rf $W      # cp -R into an existing folder would nest the copy
cp -R $REPO/challenges/day-01/script-analysis-day-01-native-signals $W
shasum -a 256 $W/artifact/evidence.zip     # compare with "sha256" in attempt.json
```

**Expected:** # Huntress Script Triage -- inert composite-analysis fixture (windows_powershell_5_1)
function artifact_6ad60457ad {
  $encodedMaterial = [Convert]::FromBase64String('eyJhIjoiYTg4YmZkYTcyZGJl...')
  $reconstruct = {
    param([byte[]]$candidateBytes)
    return [byte[]]$candidateBytes
  }
  [byte[]]$plainMaterial = @(& $reconstruct $encodedMaterial)
  $decodedText = [Text.Encoding]::UTF8.GetString($plainMaterial)
  $descriptor = $decodedText | ConvertFrom-Json
  $record = $descriptor
  $nativeTypes = @([Diagnostics.Process],[Microsoft.Win32.Registry],[Net.WebClient])
  [pscustomobject]@{ A = $record.a; B = $record.b; C = $record.c; D = $record.d; Native = $nativeTypes }
}

### exploitation: 3. The solve path by hand (command 2)

All commands work on a copy of the saved attempt, never on the attempt itself. Each block sets the variables it uses, so it can be pasted into a fresh shell. Step 0: extract. The zip uses AES (method 99). The macOS unzip lists the three names and skips each one with "need PK compat. v5.1 (can do v4.5)". pyzipper is in the repo's venv; 7zz x -pinfected gives the same three files. Step 1: read one file. All three have the same shape. This is our resource-sample.ps1 with the base64 literal shortene

```bash
REPO=~/huntress-ctf
W=/tmp/sa-day01
$REPO/.venv/bin/python - "$W" <<'EOF'
import sys, pyzipper
w = sys.argv[1]
with pyzipper.AESZipFile(f"{w}/artifact/evidence.zip") as z:
    z.extractall(f"{w}/extracted", pwd=b"infected")
    print(z.namelist())
EOF
```

**Expected:** # Huntress Script Triage -- inert composite-analysis fixture (windows_powershell_5_1)
function artifact_6ad60457ad {
  $encodedMaterial = [Convert]::FromBase64String('eyJhIjoiYTg4YmZkYTcyZGJl...')
  $reconstruct = {
    param([byte[]]$candidateBytes)
    return [byte[]]$candidateBytes
  }
  [byte[]]$plainMaterial = @(& $reconstruct $encodedMaterial)
  $decodedText = [Text.Encoding]::UTF8.GetString($plainMaterial)
  $descriptor = $decodedText | ConvertFrom-Json
  $record = $descriptor
  $nativeTypes = @([Diagnostics.Process],[Microsoft.Win32.Registry],[Net.WebClient])
  [pscustomobject]@{ A = $record.a; B = $record.b; C = $record.c; D = $record.d; Native = $nativeTypes }
}

### exploitation: 3. The solve path by hand (command 3)

All commands work on a copy of the saved attempt, never on the attempt itself. Each block sets the variables it uses, so it can be pasted into a fresh shell. Step 0: extract. The zip uses AES (method 99). The macOS unzip lists the three names and skips each one with "need PK compat. v5.1 (can do v4.5)". pyzipper is in the repo's venv; 7zz x -pinfected gives the same three files. Step 1: read one file. All three have the same shape. This is our resource-sample.ps1 with the base64 literal shortene

```bash
W=/tmp/sa-day01
grep -H 'nativeTypes = ' $W/extracted/*.ps1
python3 - "$W/extracted" <<'EOF'
import base64, json, re, sys
for name in ("resource", "collection", "impact"):
    src = open(f"{sys.argv[1]}/{name}-sample.ps1").read()
    blob = re.search(r"FromBase64String\('([^']+)'\)", src).group(1)
    for key, value in json.loads(base64.b64decode(blob)).items():
        print(name, key, value)
EOF
```

**Expected:** # Huntress Script Triage -- inert composite-analysis fixture (windows_powershell_5_1)
function artifact_6ad60457ad {
  $encodedMaterial = [Convert]::FromBase64String('eyJhIjoiYTg4YmZkYTcyZGJl...')
  $reconstruct = {
    param([byte[]]$candidateBytes)
    return [byte[]]$candidateBytes
  }
  [byte[]]$plainMaterial = @(& $reconstruct $encodedMaterial)
  $decodedText = [Text.Encoding]::UTF8.GetString($plainMaterial)
  $descriptor = $decodedText | ConvertFrom-Json
  $record = $descriptor
  $nativeTypes = @([Diagnostics.Process],[Microsoft.Win32.Registry],[Net.WebClient])
  [pscustomobject]@{ A = $record.a; B = $record.b; C = $record.c; D = $record.d; Native = $nativeTypes }
}

### exploitation: 4. How the solver does it

Static reading only. Nothing is handed to PowerShell. Two files under solvers/script-analysis/ are involved: Inside powershell.py, a Specimen is built per file: 1. recover_descriptor collects candidate byte strings (encoded_candidates: the argument of FromBase64String, also when it is a variable or a 'a' + 'b' join; number arrays; any long base64 or hex literal) and tries each as JSON (as_descriptor, which also tries UTF-16 and gzip or zlib). If that fails it applies the transforms the script it

```bash
REPO=~/huntress-ctf
W=/tmp/sa-day01
$REPO/.venv/bin/python $REPO/solvers/script-analysis/powershell.py $W/artifact/evidence.zip
```

**Expected:** returns the first list of strings, and file is its first element.

**Fallback:** If that fails it applies the transforms the script itself spells out (declared_transforms: -bxor with a literal or a variable, add or subtract, reverse), alone and in pairs, and last a search over every single-byte XOR or add, forwards and reversed, until the bytes parse as JSON.

### analysis: 5. Time Trial and Mastery

What changes between variants. The function name (artifact_) and the base64 literal, and with the literal every value in the descriptor. Two details vary in form as well as in value: the URL is either https://cdn-.example.invalid/.bin or https://.example.invalid/.dat (both forms occur for each of the three samples across the 60 saved specimens), and the user-agent's version number changes. Question ids (apart from the Mastery's setN. prefix), wording, file names, the 14-line skeleton, the native

```bash
W=/tmp/sa-day01
7zz x -o$W/mastery/outer $W/mastery/artifact/*.zip
7zz x -pinfected -o$W/mastery/set1 $W/mastery/outer/evidence-01.zip
7zz x -pinfected -o$W/mastery/set2 $W/mastery/outer/evidence-02.zip
```

### analysis: 8. Reproduce offline

No Game Master call and no token is involved. tools/run.py --offline rewrites answers.json and answers.dry-run.json inside the folder it is given, so give it a copy. Each run prints a mode=... line with answered=15 (or 30) and format_problems=0, a timing: line, and ends with offline replay: no Game Master call was made. Drop --quiet to print every answer. Compare the replay with the frozen snapshots. This shows only that the solver still answers what it answered at commit ; the snapshots are not

```bash
REPO=~/huntress-ctf
W=/tmp/sa-day01
ID=script-analysis-day-01-native-signals
SOLVER=$REPO/solvers/script-analysis/analyze.py
rm -rf $W
cp -R $REPO/challenges/day-01/$ID $W

# base: 15 answers
$REPO/.venv/bin/python $REPO/tools/run.py $ID            $SOLVER --offline $W            --quiet
# time trial: 15 answers
$REPO/.venv/bin/python $REPO/tools/run.py $ID/time_trial $SOLVER --offline $W/time_trial --quiet
# mastery, both sets: 30 answers
$REPO/.venv/bin/python $REPO/tools/run.py $ID/mastery    $SOLVER --offline $W/mastery    --quiet
```

**Expected:** shows only that the solver still answers what it answered at commit ; the snapshots are not judged keys.

### analysis: 8. Reproduce offline (command 2)

No Game Master call and no token is involved. tools/run.py --offline rewrites answers.json and answers.dry-run.json inside the folder it is given, so give it a copy. Each run prints a mode=... line with answered=15 (or 30) and format_problems=0, a timing: line, and ends with offline replay: no Game Master call was made. Drop --quiet to print every answer. Compare the replay with the frozen snapshots. This shows only that the solver still answers what it answered at commit ; the snapshots are not

```bash
REPO=~/huntress-ctf
W=/tmp/sa-day01
$REPO/.venv/bin/python - "$W" <<'EOF'
import json, sys
root = sys.argv[1]
for mode in ("", "time_trial/", "mastery/"):
    got = json.load(open(f"{root}/{mode}answers.json"))
    snap = json.load(open(f"{root}/{mode}golden.json"))["answers"]
    print(mode or "base/", sum(got.get(k) == v for k, v in snap.items()), "of", len(snap))
EOF
```

**Expected:** shows only that the solver still answers what it answered at commit ; the snapshots are not judged keys.

### analysis: 8. Reproduce offline (command 3)

No Game Master call and no token is involved. tools/run.py --offline rewrites answers.json and answers.dry-run.json inside the folder it is given, so give it a copy. Each run prints a mode=... line with answered=15 (or 30) and format_problems=0, a timing: line, and ends with offline replay: no Game Master call was made. Drop --quiet to print every answer. Compare the replay with the frozen snapshots. This shows only that the solver still answers what it answered at commit ; the snapshots are not

```bash
REPO=~/huntress-ctf
W4=/tmp/sa-day04-ps
ID4=script-analysis-day-04-shell-contrast
SOLVER=$REPO/solvers/script-analysis/analyze.py
rm -rf $W4
cp -R $REPO/challenges/day-04/$ID4 $W4
ONLY=powershell $REPO/.venv/bin/python $REPO/tools/run.py $ID4/time_trial $SOLVER --offline $W4/time_trial --quiet
ONLY=powershell $REPO/.venv/bin/python $REPO/tools/run.py $ID4/mastery    $SOLVER --offline $W4/mastery    --quiet
$REPO/.venv/bin/python - "$W4" <<'EOF'
import json, re, sys
root = sys.argv[1]
for mode in ("time_trial", "mastery"):
    key = json.load(open(f"{root}/{mode}/key.json"))["answers"]
    got = json.load(open(f"{root}/{mode}/answers.json"))
    ps = {k: v for k, v in key.items() if re.match(r"(set\d+\.)?(resource|collection|impact)-", k)}
    print(mode, sum(got.get(k) == v for k, v in ps.items()), "of", len(ps))
EOF
```

**Expected:** shows only that the solver still answers what it answered at commit ; the snapshots are not judged keys.

## Lessons Learned

- Read $reconstruct. It has been the identity in every saved specimen; the
- Read the descriptor, not the object the function returns: the mutex and the
- Hold the three technique answers apart from the other twelve when

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-01/script-analysis.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-01/script-analysis.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
