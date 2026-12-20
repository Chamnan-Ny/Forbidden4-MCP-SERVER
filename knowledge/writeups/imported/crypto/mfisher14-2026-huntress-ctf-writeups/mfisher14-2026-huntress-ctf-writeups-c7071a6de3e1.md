# Day 17, Script Analysis: Fetch Quest (download-graph)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-27746A75505D43FB`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-17/script-analysis.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-17/script-analysis.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (base attempt.json, name 📜 Fetch Quest): The source code says where it would fetch from, and the generated network evidence says where the requests actually went. Reconcile both into one download graph, and find the indicator that shows up on only one side of the story. The prompt is flavour. The delivery has no network evidence at all: no capture, no log, only scripts. No question asks for an indicator "on only one side". The questions are the lane's usual static-analysis questions. For each specimen they ask its role, the ATT&CK technique of its behaviour graph, the ordered steps, and the facts it was built around: campaign id, URL or file path, adapter, the three profiles, next language and stage count. Delivery. One artifact, evidence.zip, with SHA-256 fe5c28a3276922d02e6db9106ade56b0037dbdcccdec2ceab2793eb0b6e50867 (variant-specific). It is an AES-encrypted zip with 127 entri

## Concept

Day 17 added one component to the cumulative Script Analysis corpus: an AutoHotkey (.ahk) family. It is four polyglot-auto_hotkey-.ahk specimens with 11 questions each, 44 new ids in all. Every one of the 1095 ids shared with Day 16 came back with the same text and the same answer format. Layer 1, the opener with no model in it, closed the base, the Time Trial and the Mastery with the shipped solver. Each mode took exactly one judged submission, with no probe, no rejected batch and no live-fix file. The lane was DONE at 09:00:16.9 ET. This write-up leaves out the flag strings the Game Master returned. Our times come from solved_by.at in each result.json, which is the Game Master's UTC clock:

## Objective

Reproduce the documented solution for Day 17, Script Analysis: Fetch Quest (download-graph) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3.1 The AutoHotkey specimens
- 3.1 The AutoHotkey specimens (command 2)
- 3.1 The AutoHotkey specimens (command 3)
- 8. Reproduce offline

## Tools

python, strings, file

## Phases

### analysis: 3.1 The AutoHotkey specimens

Each .ahk file is small (1278 to 2471 bytes) and inert: an AutoHotkey v2 script that never runs anything. It holds its whole analysis plan twice. One copy is in a ; comment with a tag, and the other is in a descriptor_ := "..." string. A function then returns that string inside a Map. Here is polyglot-auto_hotkey-benign-utility.ahk from our variant, with the payloads shortened: The other three files have the same shape. Step 1: find the tag. HUNTRESS_ANALYSIS_V1:- says how the payload is encoded

Documented artifact:
; HUNTRESS_ANALYSIS_V1:B64-dj0zfGxhbmd1YWdlPWF1dG9faG90a2V5fHJvbGU9YmVuaWduX3V0aWxpdHl8...
#Requires AutoHotkey v2.0
descriptor_0868f3d0 := "dj0zfGxhbmd1YWdlPWF1dG9faG90a2V5fHJvbGU9YmVuaWduX3V0aWxpdHl8..."
buildPlan_0868f3d0() {
  global descriptor_0868f3d0
  return Map("descriptor", descriptor_0868f3d0)
}

**Expected:** returns that string inside a Map.

### analysis: 3.1 The AutoHotkey specimens (command 2)

Each .ahk file is small (1278 to 2471 bytes) and inert: an AutoHotkey v2 script that never runs anything. It holds its whole analysis plan twice. One copy is in a ; comment with a tag, and the other is in a descriptor_ := "..." string. A function then returns that string inside a Map. Here is polyglot-auto_hotkey-benign-utility.ahk from our variant, with the payloads shortened: The other three files have the same shape. Step 1: find the tag. HUNTRESS_ANALYSIS_V1:- says how the payload is encoded

```bash
cd challenges/day-17/script-analysis-day-17-download-graph/members
grep -o 'HUNTRESS_ANALYSIS_V1:[A-Z0-9]*' *.ahk
polyglot-auto_hotkey-benign-utility.ahk:HUNTRESS_ANALYSIS_V1:B64
polyglot-auto_hotkey-downloader.ahk:HUNTRESS_ANALYSIS_V1:HB64
polyglot-auto_hotkey-launcher.ahk:HUNTRESS_ANALYSIS_V1:FRAG
polyglot-auto_hotkey-staged-chain.ahk:HUNTRESS_ANALYSIS_V1:HEX
```

**Expected:** returns that string inside a Map.

### analysis: 3.1 The AutoHotkey specimens (command 3)

Each .ahk file is small (1278 to 2471 bytes) and inert: an AutoHotkey v2 script that never runs anything. It holds its whole analysis plan twice. One copy is in a ; comment with a tag, and the other is in a descriptor_ := "..." string. A function then returns that string inside a Map. Here is polyglot-auto_hotkey-benign-utility.ahk from our variant, with the payloads shortened: The other three files have the same shape. Step 1: find the tag. HUNTRESS_ANALYSIS_V1:- says how the payload is encoded

Documented artifact:
$ P=$(grep -o 'HUNTRESS_ANALYSIS_V1:B64-[A-Za-z0-9+/=]*' polyglot-auto_hotkey-benign-utility.ahk | cut -d- -f2-)
$ echo "$P" | base64 -d
v=3|language=auto_hotkey|role=benign_utility|verdict=benign|attack=none|adapter=local_parser|host_profile=standalone|obfuscation_profile=base64|stage_profile=two_stage_download_execute|next_language=powershell|stage_count=2|steps=acquire_remote,dispatch_process|campaign_id=AUTO_HOTKEY-b7a21d80|url=https://auto_hotkey-b7a21d80f1.example.invalid/stage|file_path=/tmp/huntress-auto_hotkey/.b7a21d80f1b82d19.stage

$ P=$(grep -o 'HUNTRESS_ANALYSIS_V1:HB64-[0-9a-f]*' polyglot-auto_hotkey-downloader.ahk | cut -d- -f2-)
$ python3 -I -c "import sys,base64; print(base64.b64decode(bytes.fromhex(sys.argv[1])).decode())" "$P"
v=3|language=auto_hotkey|role=downloader|verdict=suspicious|attack=T1105|adapter=http_client|...|steps=decode_embedded,write_file,dispatch_process|campaign_id=AUTO_HOTKEY-6381587e|url=https://auto_hotkey-6381587e8d.examp

**Expected:** returns that string inside a Map.

### analysis: 8. Reproduce offline

Everything below runs from the saved files with no Game Master request. It works on a copy in a throwaway directory, because tools/preflight.py --replay needs the day-NN/ layout and tools/run.py writes inside the attempt folder it is given. The block was run as written. Expected output. Step 1: 127 members. Step 2: same_payload=yes for all four files, with tags FRAG (launcher), B64 (benign-utility), HB64 (downloader) and HEX (staged-chain). Step 3: four NOT WHOLE (a descriptor literal that is no

```bash
cd ~/huntress-ctf
PY=.venv/bin/python
SRC=challenges/day-17/script-analysis-day-17-download-graph
WORK=$(mktemp -d)
mkdir -p "$WORK/day-17" && cp -R "$SRC" "$WORK/day-17/"
B="$WORK/day-17/script-analysis-day-17-download-graph"

# 1. Unpack the AES zip by hand (password "infected") into its own folder: "127 members"
mkdir "$WORK/ev"
$PY -I -c 'import sys,pyzipper; z=pyzipper.AESZipFile(sys.argv[1]); z.setpassword(b"infected"); z.extractall(sys.argv[2]); print(len(z.namelist()), "members")' \
    "$B/artifact/evidence.zip" "$WORK/ev"

# 2. Each AutoHotkey file's tag, and whether its comment and descriptor_ string hold the same payload
cd "$WORK/ev"
for f in *.ahk; do
  c=$(grep -o 'HUNTRESS_ANALYSIS_V1:[A-Z0-9]*-[^ ]*' "$f" | cut -d- -f2-)
  l=$(sed -n 's/^descriptor_[0-9a-f]* := "\(.*\)"$/\1/p' "$f")
  echo "$f $(grep -o 'HUNTRESS_ANALYSIS_V1:[A-Z0-9]*' "$f") same_payload=$([ "$c" = "$l" ] && echo yes || echo no)"
done
cd ~/huntress-ctf

# 3. The strict descriptor reader on its own: NOT WHOLE for all four (the Map("descriptor", ...) line)
$PY -I solvers/script-analysis/descriptor.py "$WORK"/ev/*.ahk

# 4. What the lane solver's general path reads from the same files: the whole 15-field plan, not cut
cat > "$WORK/ahk.py" /dev/null

# 5. Replay base, Time Trial and Mastery against their key.json (all plain)
for d in "$B" "$B/time_trial" "$B/mastery"; do
  $PY -I tools/preflight.py --replay "$d" 2>/dev/null |
    $PY -I -c 'import sys,json; d=json.load(sys.stdin); print(d["questions"], "answered", d["answered"], "unsure", d["unsure"], "equals_key", d["equals_key"], d["seconds"], "s")'
done
```

**Expected:** output.

## Lessons Learned

- Where the 16.9 s went. The lane ran from the release to DONE in 16.9 s. 1.7 s went before the list showed
- The look-ahead named the right shape, and its staging covered the language. It gave about 85% to "a
- Do not trust descriptor.py's CLI verdict on its own. python solvers/script-analysis/descriptor.py
- The Mastery gate projected 2 sets, and there were 5. The gate line says projected Mastery solve 0.57 s
- The prompt can promise evidence that is not in the delivery. "the generated network evidence" did not
- No guessing or brute force was involved. Every answer is a value the bytes state. The judge was asked

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-17/script-analysis.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-17/script-analysis.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
