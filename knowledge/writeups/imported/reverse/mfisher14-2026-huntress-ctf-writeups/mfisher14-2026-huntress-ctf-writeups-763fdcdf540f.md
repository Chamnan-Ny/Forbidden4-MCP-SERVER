# Day 30 Binary: " Campaign Trail" (multi-binary campaign) and " SHA1-Hulud"

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D76EF3654E7E4209`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-30/binary.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-30/binary.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (verbatim): One binary is a clue; a campaign is a story. Reconstruct the loader, library, and config graph across the whole set and map the operation end to end. What is delivered. One evidence.zip (AES, password infected). On our base it was 35,982,918 bytes, with SHA-256 43e450ad…b4b9c1 (variant-specific). The lane is cumulative: the zip holds 45 members, the samples of all 30 days, each named with a dNN-- prefix. Day 30 adds three members, at central-directory positions 43 to 45: 1. d30--sample-loader.n (20,880 bytes on our base) 2. d30--sample-library.n (20,890 bytes) 3. d30--sample-config.n (20,916 bytes) The .n extension had never been delivered to this lane before (drift.md: "N

## Concept

Prompt (verbatim): One binary is a clue; a campaign is a story. Reconstruct the loader, library, and config graph across the whole set and map the operation end to end. What is delivered. One evidence.zip (AES, password infected). On our base it was 35,982,918 bytes, with SHA-256 43e450ad…b4b9c1 (variant-specific). The lane is cumulative: the zip holds 45 members, the samples of all 30 days, each named with a dNN-- prefix. Day 30 adds three members, at central-directory positions 43 to 45: 1. d30--sample-loader.n (20,880 bytes on our base) 2. d30--sample-library.n (20,890 bytes) 3. d30--sample-config.n (20,916 bytes) The .n extension had never been delivered to this lane before (drift.md: "N

## Objective

Reproduce the documented solution for Day 30 Binary: " Campaign Trail" (multi-binary campaign) and " SHA1-Hulud" and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Campaign Trail
- Campaign Trail (command 2)
- 7. Reproduce offline
- 7. Reproduce offline (command 2)

## Tools

python, strings, file

## Phases

### analysis: Campaign Trail

Step 1: pull the d30 members out of the AES zip. macOS unzip cannot read AES zips, so use pyzipper (it is in the repo's .venv): namelist() returns central-directory order. The d30 order is loader, library, config, and that order numbers the three hash questions. Step 2: the hashes. shasum -a 256 over each member's exact bytes. On our base: member 1 (loader) 7df5ce6a…39cae5b, member 2 (library) 635d57ed…6079a8a2, member 3 (config) 462453a2…6cae7a. All three are variant-specific. Step 3: the forma

```python
import pyzipper
z = pyzipper.AESZipFile("evidence.zip"); z.setpassword(b"infected")
for n in z.namelist():
    if n.startswith("d30--"):
        open(n, "wb").write(z.read(n))
```

**Expected:** 00000000: 4e45 4b4f d600 0000 ab00 0000 af24 0000  NEKO.........$..

### analysis: Campaign Trail (command 2)

Step 1: pull the d30 members out of the AES zip. macOS unzip cannot read AES zips, so use pyzipper (it is in the repo's .venv): namelist() returns central-directory order. The d30 order is loader, library, config, and that order numbers the three hash questions. Step 2: the hashes. shasum -a 256 over each member's exact bytes. On our base: member 1 (loader) 7df5ce6a…39cae5b, member 2 (library) 635d57ed…6079a8a2, member 3 (config) 462453a2…6cae7a. All three are variant-specific. Step 3: the forma

Documented artifact:
{"schema": "huntress.binary.campaign_graph.v1", "campaign_id": "DAY30-000",
 "nodes": ["loader.n", "library.n", "config.n"],
 "edges": ["loader.n->library.n", "library.n->config.n"],
 "load_order": ["loader.n", "library.n", "config.n"],
 "config": {"campaign": "BR30-000", "domain": "campaign-000.day30.example.invalid", "ipv4": "{target_ip}",
            "url": "https://campaign-000.day30.example.invalid/stage/BR30-000", "mutex": "Global\\HuntressBR30-000",
            "windows_path": "C:\\ProgramData\\HuntressLab\\day30\\BR30-000.dat",
            "linux_path": "/var/tmp/huntress-lab/day30/BR30-000.dat", "service": "HuntressLab-Day30-000",
            "host_model": "workstation"},
 "this_role": "loader", "network": "none", "effects": "isolated_multi_process_event_graph_only"}

**Expected:** 00000000: 4e45 4b4f d600 0000 ab00 0000 af24 0000  NEKO.........$..

### analysis: 7. Reproduce offline

Work on copies. Never run tools/run.py (even --offline) in place, because it rewrites files inside the saved attempt. tools/preflight.py --replay and everything below make no Game Master request. Each block below was run as written on 2026-10-30. Campaign Trail: decode the HGRF records by hand, then replay the solver. The same --replay on "$TMP/base/time_trial" (about 6 s) and "$TMP/base/mastery" (about 65 s, serial, on a loaded machine) gives equals_key: True with 420/420 and 5,880/5,880 answer

```bash
cd ~/huntress-ctf
PY=.venv/bin/python
SRC=challenges/day-30/binary-reverse-engineering-day-30-multi-binary-campaign
TMP=/tmp/d30-binary-repro
rm -rf "$TMP" && mkdir -p "$TMP/x" "$TMP/scripts"
cp -R "$SRC" "$TMP/base"

# 1. extract the three d30 members (AES zip, password infected)
$PY -I -c '
import sys, pyzipper
z = pyzipper.AESZipFile(sys.argv[1]); z.setpassword(b"infected")
for n in z.namelist():
    if n.startswith("d30--"):
        open(sys.argv[2] + "/" + n, "wb").write(z.read(n)); print(n)
' "$TMP/base/artifact/evidence.zip" "$TMP/x"

# 2. hashes in central-directory order, and the NEKO magic
shasum -a 256 "$TMP"/x/d30--sample-loader.n "$TMP"/x/d30--sample-library.n "$TMP"/x/d30--sample-config.n
head -c 16 "$TMP/x/d30--sample-config.n" | xxd

# 3. the HGRF records, the agreement check and the config values
cat > "$TMP/scripts/hgrf.py" = 0:          # scan backward from the end
        key = data[i + 5]                                   # byte 5: one-byte XOR key
        ln, crc = struct.unpack_from(" record at 20173/20182/20209, version 1, key 0xf1; graphs equal: True
#    (Python prints the mutex repr as 'Global\\HuntressBR30-000'; the value has ONE backslash)

# 4. replay the full base through the lane solver and compare with key.json
$PY -I tools/preflight.py --replay "$TMP/base" --solver solvers/binary/evidence.py \
  | $PY -I -c "import sys,json; d=json.load(sys.stdin); print('equals_key:', d['equals_key'], 'unsure:', len(d['unsure']), 'missing:', len(d['missing']))"
# -> equals_key: True unsure: 0 missing: 0
```

**Expected:** shows only the two proof lines.

### analysis: 7. Reproduce offline (command 2)

Work on copies. Never run tools/run.py (even --offline) in place, because it rewrites files inside the saved attempt. tools/preflight.py --replay and everything below make no Game Master request. Each block below was run as written on 2026-10-30. Campaign Trail: decode the HGRF records by hand, then replay the solver. The same --replay on "$TMP/base/time_trial" (about 6 s) and "$TMP/base/mastery" (about 65 s, serial, on a loaded machine) gives equals_key: True with 420/420 and 5,880/5,880 answer

```bash
rm -rf /tmp/d30-hulud
cp -R ~/huntress-ctf/challenges/day-30/binary-reverse-engineering-day-30-sha1-hulud /tmp/d30-hulud
cd /tmp/d30-hulud
~/huntress-ctf/.venv/bin/python helper2/solve_all.py \
  "$(~/huntress-ctf/.venv/bin/python -I -c 'import json;print(json.load(open("answers_helper2.json"))["flag"])')" \
run.log 2>&1
grep -E '^COMPARE 9|^SUCCESS_BYTE' run.log
# -> COMPARE 9 mismatch 00 models [True, True, True] mixer True
#    SUCCESS_BYTE 01        (about 26 s)
```

**Expected:** shows only the two proof lines.

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-30/binary.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-30/binary.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
