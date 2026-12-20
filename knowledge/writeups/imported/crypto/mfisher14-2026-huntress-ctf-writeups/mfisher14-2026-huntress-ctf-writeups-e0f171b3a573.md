# Dim and Dimmer (Day 4, Script Analysis lane)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6787EDD6A1EC63B7`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-04/script-analysis.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-04/script-analysis.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt, verbatim from attempt.json: These VBScript specimens hide their material behind character codes, reversible transforms, and winding control flow. Unwind every representation on paper, classify each behavior, and find out which stage passes the baton to which. Delivered. One evidence.zip (29,767 bytes; SHA-256 0d0dd7a9...2591 for our variant), AES-encrypted with the password infected. It holds 30 files: The PowerShell, JScript and VBScript files (21 of the 30) carry a comment header such as Huntress Script Triage -- inert static-analysis fixture (wsh_vbscript_windows); the Batch files open with rem HUNTRESS-CODEC:, rem HUNTRESS-MATERIAL: and rem HUNTRESS-EXTENSION: lines instead. All of them are meant to be read, not run. Questions. 231 in all: 15 PowerShell (5 per file) and 72 each for JScript, Batch and VBScript (8 per file). All use trim normalization. 30 are enum, 30 are mitre

## Concept

Thirty inert script specimens in four languages, 231 questions about what each one hides and how its code is shaped. Day 4 added nine VBScript specimens to the PowerShell, JScript and Batch sets of Days 1 to 3. Notes on the table: The day released at 09:00. Our base attempt started at 09:08:04 (attempt.json, started_at 13:08:04Z). The timed solve times are the attempt's started_at plus the offset of the CORRECT row in ladder-log.json; they agree to the second with the modification times of the two ladder-log.json files (09:58:54 and 10:01:52). The base time is from notes.md. The accepting submission is in no log. The retrospective places it between 09:43:22 and 09:43:57; those are the time o

## Objective

Reproduce the documented solution for Dim and Dimmer (Day 4, Script Analysis lane) and recover the flag.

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

All commands below work on a copy of the saved attempt, never on the attempt itself. Start in the repo root. Step 0: extract. The zip uses AES (method 99). The macOS unzip lists the 30 names but skips every file ("need PK compat. v5.1"). pyzipper is in the repo's venv: The extracted folder is identical to the x/ folder already saved in the attempt. The remaining commands in this section are run from inside /tmp/sa-day04/extracted and use the system python3 (standard library only). Every specimen

```bash
rm -rf /tmp/sa-day04      # cp -R into an existing folder would nest the copy
cp -R challenges/day-04/script-analysis-day-04-shell-contrast /tmp/sa-day04
shasum -a 256 /tmp/sa-day04/artifact/evidence.zip    # compare with attempt.json
```

**Expected:** returns it without acting on it.

### exploitation: 3. The solve path by hand (command 2)

All commands below work on a copy of the saved attempt, never on the attempt itself. Start in the repo root. Step 0: extract. The zip uses AES (method 99). The macOS unzip lists the 30 names but skips every file ("need PK compat. v5.1"). pyzipper is in the repo's venv: The extracted folder is identical to the x/ folder already saved in the attempt. The remaining commands in this section are run from inside /tmp/sa-day04/extracted and use the system python3 (standard library only). Every specimen

```bash
.venv/bin/python - <<'EOF'
import pyzipper
with pyzipper.AESZipFile("/tmp/sa-day04/artifact/evidence.zip") as z:
    z.extractall("/tmp/sa-day04/extracted", pwd=b"infected")
    print(len(z.namelist()), "files")
EOF
cd /tmp/sa-day04/extracted
```

**Expected:** returns it without acting on it.

### exploitation: PowerShell (3 files, 15 answers)

Each file is one function. A base64 literal goes through [Convert]::FromBase64String, a $reconstruct scriptblock that returns its input unchanged, and ConvertFrom-Json. So the plan is base64 of JSON: Our variant's resource sample decodes to (variant-specific; one line, wrapped here, wallet shortened): What to look for: Scenario. $nativeTypes names three .NET types. Process, Registry and WebClient with a wallet in the descriptor is resource_hijacking. File, ZipFile and HttpWebRequest with a file

```bash
grep -o "FromBase64String('[^']*')" resource-sample.ps1 | cut -d"'" -f2 | base64 -d
grep -H 'nativeTypes = ' *.ps1
```

**Expected:** returns its input unchanged, and ConvertFrom-Json.

### exploitation: PowerShell (3 files, 15 answers) (command 2)

Each file is one function. A base64 literal goes through [Convert]::FromBase64String, a $reconstruct scriptblock that returns its input unchanged, and ConvertFrom-Json. So the plan is base64 of JSON: Our variant's resource sample decodes to (variant-specific; one line, wrapped here, wallet shortened): What to look for: Scenario. $nativeTypes names three .NET types. Process, Registry and WebClient with a wallet in the descriptor is resource_hijacking. File, ZipFile and HttpWebRequest with a file

Documented artifact:
{"a":"fc6683ae7a77","b":"https://d41c83c4bf.example.invalid/c3de654f5891.dat",
 "c":"wallet_673f...","d":"update-d41c83c4bf.dat",
 "e":"HKCU\\Software\\HuntressLab\\Run\\d41c83c4bf","f":"Mozilla/5.0 HuntressLab/2.8",
 "g":64,"h":"Global\\HuntressLab_b76531495d5f"}

**Expected:** returns its input unchanged, and ConvertFrom-Json.

### analysis: JScript (9 files, 72 answers)

Three routines under variant-specific names: decode_* (a byte transform), recover_* (unpacks stored bytes, calls decode, joins characters) and inspect_* (calls recover, evals the text, copies steps, adapter, values, stageCount). The recovered text is a JSON object. There is no label saying how the bytes are stored, so read recover_* and decode_* and do what they do. In our host-context.js (variant-specific) the material is %xx text, decode reverses the array and XORs each byte with 144: (One lin

```bash
python3 - <<'EOF'
import re
src = open("host-context.js").read()
packed = re.search(r'packedText = "([^"]+)"', src).group(1)
stored = [int(packed[i + 1:i + 3], 16) for i in range(0, len(packed), 3)]
print("".join(chr(b ^ 144) for b in reversed(stored)))
EOF
```

**Expected:** output, wrapped here.

### analysis: JScript (9 files, 72 answers) (command 2)

Three routines under variant-specific names: decode_* (a byte transform), recover_* (unpacks stored bytes, calls decode, joins characters) and inspect_* (calls recover, evals the text, copies steps, adapter, values, stageCount). The recovered text is a JSON object. There is no label saying how the bytes are stored, so read recover_* and decode_* and do what they do. In our host-context.js (variant-specific) the material is %xx text, decode reverses the array and XORs each byte with 144: (One lin

Documented artifact:
{"steps":["decode_configuration","return_configuration"],"adapter":"Scripting.FileSystemObject",
 "values":{"campaign_id":"campaign-4283d6a8d6","host_id":"host-4283d6a8d6"},"stageCount":2}

**Expected:** output, wrapped here.

### analysis: Batch (9 files, 72 answers)

The plan is in clear text, cut into four fragments: Read the four set lines and join them in order (some files write the pipes as ^|; drop the carets). The same plan is also stored encoded in two comment lines, rem HUNTRESS-CODEC:| and rem HUNTRESS-MATERIAL:, which gives a cross-check. For our host-context.cmd the codec is split_fragments|reverse. Despite its name, split_fragments material is ordinary base64 (the retrospective's survey of the Batch codecs), and reverse means the text was reverse

Documented artifact:
set "fragment0=v=1|steps=decode_configuration,return_conf"& rem HUNTRESS quote compound
set "fragment1=iguration|adapter=set|stage_count=1|graph="& rem HUNTRESS quote compound
set "fragment2=diamond|next_language=none|campaign_id=cam"& rem HUNTRESS quote compound
set "fragment3=paign-0e4a317d63|host_id=host-0e4a317d63"& rem HUNTRESS quote compound
...
for %%G in (0 1 2 3) do call set "recovered_configuration=%%recovered_configuration%%%%fragment%%G%%"
echo(!recovered_configuration!

### analysis: Batch (9 files, 72 answers) (command 2)

The plan is in clear text, cut into four fragments: Read the four set lines and join them in order (some files write the pipes as ^|; drop the carets). The same plan is also stored encoded in two comment lines, rem HUNTRESS-CODEC:| and rem HUNTRESS-MATERIAL:, which gives a cross-check. For our host-context.cmd the codec is split_fragments|reverse. Despite its name, split_fragments material is ordinary base64 (the retrospective's survey of the Batch codecs), and reverse means the text was reverse

```bash
grep HUNTRESS-MATERIAL host-context.cmd | cut -d: -f2 | tr -d '\r' | base64 -d | rev
```

### analysis: Batch (9 files, 72 answers) (command 3)

The plan is in clear text, cut into four fragments: Read the four set lines and join them in order (some files write the pipes as ^|; drop the carets). The same plan is also stored encoded in two comment lines, rem HUNTRESS-CODEC:| and rem HUNTRESS-MATERIAL:, which gives a cross-check. For our host-context.cmd the codec is split_fragments|reverse. Despite its name, split_fragments material is ordinary base64 (the retrospective's survey of the Batch codecs), and reverse means the text was reverse

Documented artifact:
v=1|steps=decode_configuration,return_configuration|adapter=set|stage_count=1|graph=diamond|next_language=none|campaign_id=campaign-0e4a317d63|host_id=host-0e4a317d63

### analysis: VBScript (9 files, 72 answers), the new piece

The Codec_ constant is representation|transform|key. Its first two fields are the answers to the representation and transform questions as written. The key (hex, comma separated) is not part of either answer. To recover the plan, decode the material as the label says. For our host-context.vbs (variant-specific): decimal bytes split on |, and the Decode_ routine computes (b + 10) Mod 256: Note the naming trap: subtract_modulo_256 describes how the material was made, so the decoder adds the key. T

Documented artifact:
Const Material_59388a23 = "108|51|39|114|105|106|..."
Const Codec_59388a23 = "decimal_pipe|subtract_modulo_256|0a"
Function Load_59388a23()      ' material text -> byte array
Function Decode_59388a23(...) ' byte transform
Function Recover_59388a23()   ' Load, then Decode inside one wrapper, then a Chr() join
Function Inspect_59388a23()   ' returns Recover's text

**Fallback:** If that turned out not to count), so the answer is select_case: The v_d41a = LCase(UCase("Host")) line is the specimen's one "neutral" statement and means nothing.

### analysis: VBScript (9 files, 72 answers), the new piece (command 2)

The Codec_ constant is representation|transform|key. Its first two fields are the answers to the representation and transform questions as written. The key (hex, comma separated) is not part of either answer. To recover the plan, decode the material as the label says. For our host-context.vbs (variant-specific): decimal bytes split on |, and the Decode_ routine computes (b + 10) Mod 256: Note the naming trap: subtract_modulo_256 describes how the material was made, so the decoder adds the key. T

```bash
python3 - <<'EOF'
import re
src = open("host-context.vbs").read()
material = re.search(r'Const Material_\w+ = "([^"]+)"', src).group(1)
print("".join(chr((int(n) + 10) % 256) for n in material.split("|")))
EOF
```

**Fallback:** If that turned out not to count), so the answer is select_case: The v_d41a = LCase(UCase("Host")) line is the specimen's one "neutral" statement and means nothing.

### analysis: VBScript (9 files, 72 answers), the new piece (command 3)

The Codec_ constant is representation|transform|key. Its first two fields are the answers to the representation and transform questions as written. The key (hex, comma separated) is not part of either answer. To recover the plan, decode the material as the label says. For our host-context.vbs (variant-specific): decimal bytes split on |, and the Decode_ routine computes (b + 10) Mod 256: Note the naming trap: subtract_modulo_256 describes how the material was made, so the decoder adds the key. T

Documented artifact:
v=1|steps=decode_configuration,return_configuration|adapter=Scripting.FileSystemObject|stage_count=1|campaign_id=campaign-cc0fc339ef|host_id=host-cc0fc339ef

**Fallback:** If that turned out not to count), so the answer is select_case: The v_d41a = LCase(UCase("Host")) line is the specimen's one "neutral" statement and means nothing.

## Lessons Learned

- Look for an in-file codec label. Batch (rem HUNTRESS-CODEC:) and
- One variant is not a test set. Before a scored timed run, pull more
- A specimen that fails must still answer. Give every module a text-level
- Never put an unconfirmed name in the big group. Hold it back, and probe
- Read the question text for vocabulary, then try names already accepted in
- Use the untimed base for every label it can teach, per answer, and write

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-04/script-analysis.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-04/script-analysis.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
