# Day 21 Binary: " Shared Custody" (shared library boundaries), Binary Reverse Engineering lane

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D2145FBC6C93104B`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-21/binary.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-21/binary.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (attempt.json): "No binary is an island — this one leans on shared libraries for everything. Trace the exports, the imports, and the loader's handshake, and mind the boundaries." Delivery. One AES-encrypted evidence.zip (password infected, 33,477,071 bytes; our base copy's sha256 is 2ecbedd8...3102b, variant-specific). The lane is cumulative: it holds the samples of every day from d01 to d21 (two members each for d03, d15, d16 and d21, one for every other day), 25 members in all. Day 21 adds two members, both new to the lane: .cmxs is the extension of an OCaml native plugin, and it was a new extension for this lane (the QDIFF line: exts_new=cmxs). The bytes support that reading. The plugin's dynamic symbols include caml_plugin_header, camlPlugin_000, camlPlugin_000entry and caml_shared_startup*. The loader imports dlopen, dlsym and dlclose, carries about 1,700 caml* dynamic symbol

## Concept

Prompt (attempt.json): "No binary is an island — this one leans on shared libraries for everything. Trace the exports, the imports, and the loader's handshake, and mind the boundaries." Delivery. One AES-encrypted evidence.zip (password infected, 33,477,071 bytes; our base copy's sha256 is 2ecbedd8...3102b, variant-specific). The lane is cumulative: it holds the samples of every day from d01 to d21 (two members each for d03, d15, d16 and d21, one for every other day), 25 members in all. Day 21 adds two members, both new to the lane: .cmxs is the extension of an OCaml native plugin, and it was a new extension for this lane (the QDIFF line: exts_new=cmxs). The bytes support that reading. The plugin's dynamic symbols include caml_plugin_header, camlPlugin_000, camlPlugin_000entry and caml_shared_startup*. The loader imports dlopen, dlsym and dlclose, carries about 1,700 caml* dynamic symbol

## Objective

Reproduce the documented solution for Day 21 Binary: " Shared Custody" (shared library boundaries), Binary Reverse Engineering lane and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- 3. The solve path by hand (command 2)
- 3. The solve path by hand (command 3)
- 8. Reproduce offline

## Tools

python, strings, file

## Phases

### exploitation: 3. The solve path by hand

Work on a copy, never inside the saved attempt. Step 1: extract the d21 members and keep the zip's order. Python's zipfile and pyzipper list members in central-directory order, which is the order the sha256 questions use. It prints d21--variant-000-loader.elf, then d21--variant-000-plugin.cmxs. In the central directory the loader comes first, so it is member 1 and the plugin is member 2. Step 2: the two digests. shasum -a 256 hand/d21--* gives a5fd9145... for the loader (d21_artifact_sha256_1) a

```bash
mkdir -p /tmp/d21hand && cd /tmp/d21hand
~/huntress-ctf/.venv/bin/python -I -c "
import pyzipper
z = pyzipper.AESZipFile('~/huntress-ctf/challenges/day-21/binary-reverse-engineering-day-21-shared-library-boundaries/artifact/evidence.zip')
z.setpassword(b'infected')
for i in z.infolist():
    if i.filename.startswith('d21--'):
        print(i.filename); z.extract(i, 'hand')
"
```

### exploitation: 3. The solve path by hand (command 2)

Work on a copy, never inside the saved attempt. Step 1: extract the d21 members and keep the zip's order. Python's zipfile and pyzipper list members in central-directory order, which is the order the sha256 questions use. It prints d21--variant-000-loader.elf, then d21--variant-000-plugin.cmxs. In the central directory the loader comes first, so it is member 1 and the plugin is member 2. Step 2: the two digests. shasum -a 256 hand/d21--* gives a5fd9145... for the loader (d21_artifact_sha256_1) a

```bash
od -An -tu2 -j18 -N2 hand/d21--variant-000-loader.elf     # 62
od -An -tu2 -j18 -N2 hand/d21--variant-000-plugin.cmxs    # 62
```

### exploitation: 3. The solve path by hand (command 3)

Work on a copy, never inside the saved attempt. Step 1: extract the d21 members and keep the zip's order. Python's zipfile and pyzipper list members in central-directory order, which is the order the sha256 questions use. It prints d21--variant-000-loader.elf, then d21--variant-000-plugin.cmxs. In the central directory the loader comes first, so it is member 1 and the plugin is member 2. Step 2: the two digests. shasum -a 256 hand/d21--* gives a5fd9145... for the loader (d21_artifact_sha256_1) a

```bash
LC_ALL=C grep -obUa HCFG hand/*.cmxs hand/*.elf        # hand/d21--variant-000-plugin.cmxs:4364:HCFG
xxd -s 4364 -l 12 hand/d21--variant-000-plugin.cmxs
# 0000110c: 4843 4647 0161 7001 cdb6 288a            HCFG.ap...(.
```

### analysis: 8. Reproduce offline

Copy the attempt so the path still ends in day-21/ (the replay finds the lane's solver from that), then replay each mode against its key.json. --replay sends no request. Output (fields: questions, answered, missing, unsure, equals_key, seconds): 252 252 [] [] True 1.096 for the base, the same shape for the Time Trial, and 1260 1260 [] [] True 4.946 for the Mastery; the seconds vary from run to run (a later run: 1.138, 1.132 and 5.367). The full JSON's solver_stderr field holds the triage lines q

```bash
cd ~/huntress-ctf
mkdir -p /tmp/replay21/day-21
cp -R challenges/day-21/binary-reverse-engineering-day-21-shared-library-boundaries /tmp/replay21/day-21/
B=/tmp/replay21/day-21/binary-reverse-engineering-day-21-shared-library-boundaries
for d in "$B" "$B/time_trial" "$B/mastery"; do
  .venv/bin/python tools/preflight.py --replay "$d" |
    python3 -c "import sys,json; j=json.load(sys.stdin); print(j['questions'], j['answered'], j['missing'], j['unsure'], j['equals_key'], j['seconds'])"
done
```

**Expected:** Output (fields: questions, answered, missing, unsure, equals_key, seconds): 252 252 [] [] True 1.

## Lessons Learned

- Four probes on the base (about 5.8 s on this Mac's clock from the bank batch to the last probe's
- The Time Trial gate cost 37.26 s. That is most of the 38.9 s between the base's CORRECT (09:00:12.655) and the
- The look-ahead aimed elsewhere. docs/retro/day-21/predictions-binary.md gave its highest estimates to a
- A false entry in the review. docs/retro/day-21/review.md lists day_patch.py and fields_d21.py as
- Still to do after the day. The lane notes say solvers/binary/mk_judged_syntax.py --write is due before the
- Check first next time. Read the QDIFF line (new=12 ... exts_new=cmxs), then the [generic dNN] and FORM

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-21/binary.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-21/binary.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
