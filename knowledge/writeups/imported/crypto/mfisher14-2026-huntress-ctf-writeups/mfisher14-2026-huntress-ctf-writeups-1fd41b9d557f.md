# Day 23 — Script Analysis — " Press Start to Decode" (game resource loader)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-69EBE9336C335DB7`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-23/script-analysis.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-23/script-analysis.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (from attempt.json): A GDScript resource loader builds its strings in layers, one power-up at a time. Undo the construction, recover the exact indicators, and correlate its stage relationships with the rest of the corpus to find the level that doesn't belong. Delivery. One evidence.zip (base SHA-256 0e6b2bb25abd2bbf6e42fc8620b9dd8a5dc07118e9d84bd308347679c62d5e55, ~136 KB, verified against the on-disk bytes). It is the lane's usual cumulative archive: 157 short script "specimens" across many host languages (PowerShell, JScript, Batch, VBScript, bash, Python, Perl, Ruby, Lua, Groovy, PHP, AppleScript, AutoIt, MOF, MSBuild/.proj, TypeScript, Node .mjs, Google Apps Script .gs, C# script .csx, NSIS .nsi, …), each a tiny file. Every member is stored AES-encrypted inside the zip with the password infected; the solver and tools/verify.py open them with that password. 1461 questions cover

## Concept

Lane: script-analysis. Base challenge id script-analysis-day-23-game-resource-loader. This is the after-the-fact write-up. The base was solved by Layer 1 (the no-model opener) with the shipped solver in one batch; both timed modes needed a live day_patch.py reader written by the lane agents during the run, which is why they closed 25 and 43 minutes after the release. Every value below was read from the saved attempts under challenges/day-23/script-analysis-day-23-game-resource-loader/, from solvers/script-analysis/, and from docs/retro/day23-slowness-rootcause.md. No Game Master request was made to produce it, and the 32-hex flag strings the judge returned are deliberately omitted. Our CORRE

## Objective

Reproduce the documented solution for Day 23 — Script Analysis — " Press Start to Decode" (game resource loader) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. The solve path by hand
- 2. The solve path by hand (command 2)
- 2. The solve path by hand (command 3)
- 3. How the solver does it

## Tools

python, strings, file

## Phases

### exploitation: 2. The solve path by hand

Every .gd specimen is the lane's classic two-copy descriptor shape. Here is the whole polyglot-gdscript-downloader.gd (short enough to show in full): There are two independent copies of the same payload: 1. a tagged comment # HUNTRESS_ANALYSIS_V1:-, and 2. a string literal const DESCRIPTOR_… = "" (the payload without the - prefix). The names how the payload is encoded. Across the four base specimens all four single-layer tags appear: Decode the downloader payload by hand: produces the plan (a |-

```gdscript
# HUNTRESS_ANALYSIS_V1:HEX-763d337c6c616e67756167653d67647363726970747c726f6c653d646f776e6c6f6164...
extends RefCounted
const DESCRIPTOR_2ED5E55B: String = "763d337c6c616e67756167653d67647363726970747c726f6c653d646f776e6c6f6164..."
func build_plan_2ed5e55b() -> Dictionary:
	return {"descriptor": DESCRIPTOR_2ED5E55B}
```

**Expected:** show in full): There are two independent copies of the same payload: 1.

### exploitation: 2. The solve path by hand (command 2)

Every .gd specimen is the lane's classic two-copy descriptor shape. Here is the whole polyglot-gdscript-downloader.gd (short enough to show in full): There are two independent copies of the same payload: 1. a tagged comment # HUNTRESS_ANALYSIS_V1:-, and 2. a string literal const DESCRIPTOR_… = "" (the payload without the - prefix). The names how the payload is encoded. Across the four base specimens all four single-layer tags appear: Decode the downloader payload by hand: produces the plan (a |-

```bash
python3 -c 'print(bytes.fromhex("763d337c6c616e67756167653d67647363726970747c726f6c653d646f776e6c6f61646572...").decode())'
```

**Expected:** show in full): There are two independent copies of the same payload: 1.

### exploitation: 2. The solve path by hand (command 3)

Every .gd specimen is the lane's classic two-copy descriptor shape. Here is the whole polyglot-gdscript-downloader.gd (short enough to show in full): There are two independent copies of the same payload: 1. a tagged comment # HUNTRESS_ANALYSIS_V1:-, and 2. a string literal const DESCRIPTOR_… = "" (the payload without the - prefix). The names how the payload is encoded. Across the four base specimens all four single-layer tags appear: Decode the downloader payload by hand: produces the plan (a |-

Documented artifact:
v=3|language=gdscript|role=downloader|verdict=suspicious|attack=T1105|adapter=http_client|
host_profile=standalone|obfuscation_profile=plain_hex|stage_profile=single_descriptor|
next_language=jscript|stage_count=2|steps=decode_configuration,return_configuration|
campaign_id=GDSCRIPT-204646bc|url=https://gdscript-204646bc23.example.invalid/stage|
file_path=/tmp/huntress-gdscript/.204646bc2361f193.stage

**Expected:** show in full): There are two independent copies of the same payload: 1.

### exploitation: 3. How the solver does it

The driver is solvers/script-analysis/analyze.py. It dispatches each member by extension to a language module (powershell.py, jscript.py, batch.py, vbscript.py), and anything without a module — which includes any .gd file — to the general path, generic.py + descriptor.py + plan_codec.py. For the .gd members the general path did exactly what §2 describes. From the base solver.stderr.txt: descriptor.py recognises the HUNTRESS_ANALYSIS_V1:- comment, decodes the payload by the tag (FRAG/HEX/B64/HB64

**Expected:** [generic] polyglot-gdscript-downloader.gd: plan read by its tagged descriptor
[generic]   plan: v=3|language=gdscript|role=downloader|verdict=suspicious|attack=T1105|...
...
equals_key True  missing 0  unsure 0  answered 1461

### analysis: 7. Reproduce offline

All of this replays from the saved attempts with no Game Master request. Copy the attempt to /tmp first — tools/run.py/preflight.py rewrite files inside the attempt folder, so never run them in place. To replay the timed modes with the day's reader in place, copy time_trial/ or mastery/ to /tmp the same way and run preflight.py --replay --solver solvers/script-analysis/analyze.py; solvers/script-analysis/day_patch.py is loaded automatically by analyze.py. (On disk day_patch.py has since been res

```bash
cd ~/huntress-ctf
PY=.venv/bin/python
BASE=challenges/day-23/script-analysis-day-23-game-resource-loader

# 1. Verify the base delivery bytes.
shasum -a 256 "$BASE/artifact/evidence.zip"
#   0e6b2bb25abd2bbf6e42fc8620b9dd8a5dc07118e9d84bd308347679c62d5e55

# 2. Decode a single .gd descriptor by hand (base, single-layer HEX tag).
$PY solvers/script-analysis/descriptor.py "$BASE/members/polyglot-gdscript-downloader.gd"

# 3. List / read the AES members directly (password is "infected").
$PY -I -c 'import pyzipper; z=pyzipper.AESZipFile("'"$BASE"'/artifact/evidence.zip"); z.setpassword(b"infected"); print([n for n in z.namelist() if n.endswith(".gd")])'

# 4. Replay the whole base on a COPY and compare with its key.
DST=/tmp/sa23-base; rm -rf "$DST"; mkdir -p "$DST"
cp -R "$BASE/artifact" "$BASE/attempt.json" "$BASE/key.json" "$DST/"
$PY tools/preflight.py --replay "$DST" --solver solvers/script-analysis/analyze.py
#   -> equals_key True, missing 0, unsure 0, answered 1461

# 5. Decode a timed LYR tag (reverse-order layers) from a saved Time Trial member.
$PY -I -c '
import os,base64
d="'"$BASE"'/time_trial/members"
f=[x for x in os.listdir(d) if x.endswith(".gd")][0]
body=open(os.path.join(d,f)).readline().strip().split(":",1)[1]   # LYR--
labels,payload=body[4:].split("-",1)
s=payload
for lab in reversed(labels.split("_")):
    s = s.replace(".","") if lab=="frag" else s[::-1] if lab=="rev" else bytes.fromhex(s).decode() if lab=="hex" else base64.b64decode(s).decode() if lab=="b64" else base64.b32decode(s).decode()
print(f, "->", s)'
```

## Lessons Learned

- The LYR reverse-order layering was the expensive unknown. The single biggest cost was that the shipped
- The pre-built .gd helper did not help. gdscript_csx_langs.py was committed the night before as "Day-23
- A latent bug that did not bite. notes-helper1.md flags that the owner's _rewrite rejects any plan
- Never-guess held and paid off. The base's role/attack for a brand-new extension could have been a
- What to check first next time. On any Script Analysis timed variant: (1) grep the new members for a

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-23/script-analysis.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-23/script-analysis.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
