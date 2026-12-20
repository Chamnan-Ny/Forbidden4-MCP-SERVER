# The Shortcut Home (Day 14, Metadata Forensics)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E25F02C84D94AB3D`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-14/metadata-forensics.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-14/metadata-forensics.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

All times are Eastern (UTC-4) on 2026-10-14. "Ours solved" is solved_by.at in each mode's result.json, the server's own stamp. Times of our tools are this Mac's clock, from challenges/day-14/_open/timing.jsonl, status.jsonl and metadata-forensics.log. The Game Master's name for all three is The Shortcut Home, with a magnifying-glass emoji in front. All three results are CORRECT as returned. The points column is the event's stated value per mode; confirm it in CourseStack. No first-solve time is on disk. No day-retro workflow was run for Day 14. The one review page, docs/retro/day-14/review-notes.md, says so and records the board at 09:02 (15 of 15 solved), but it has no per-challenge times for other teams. In one paragraph: the day delivered a Windows shell link (.lnk), a file type this lane had never seen, and asked one property of it, lnk.target_path_windows. The shipped solver already

## Concept

All times are Eastern (UTC-4) on 2026-10-14. "Ours solved" is solved_by.at in each mode's result.json, the server's own stamp. Times of our tools are this Mac's clock, from challenges/day-14/_open/timing.jsonl, status.jsonl and metadata-forensics.log. The Game Master's name for all three is The Shortcut Home, with a magnifying-glass emoji in front. All three results are CORRECT as returned. The points column is the event's stated value per mode; confirm it in CourseStack. No first-solve time is on disk. No day-retro workflow was run for Day 14. The one review page, docs/retro/day-14/review-notes.md, says so and records the board at 09:02 (15 of 15 solved), but it has no per-challenge times for other teams. In one paragraph: the day delivered a Windows shell link (.lnk), a file type this lane had never seen, and asked one property of it, lnk.target_path_windows. The shipped solver already

## Objective

Reproduce the documented solution for The Shortcut Home (Day 14, Metadata Forensics) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- 3. The solve path by hand (command 2)
- 3. The solve path by hand (command 3)
- 4. How the solver does it

## Tools

python, strings, file, git

## Phases

### exploitation: 3. The solve path by hand

A Windows shortcut follows Microsoft's MS-SHLLINK format. A shortcut can record its target in up to three places: 1. the LinkTargetIDList: a chain of shell items (root folder, drive, folder, folder, file). Explorer uses these to walk the shell namespace; 2. the LinkInfo structure: the target as a path string, LocalBasePath plus CommonPathSuffix, with the volume's drive type, serial number and label; 3. StringData: optional strings (description, relative path, working directory, arguments, icon l

```bash
mkdir -p /tmp/mf14/x && cd /tmp/mf14/x
unzip -o -q /artifact/metadata-day-14-evidence.zip
xxd shortcut-001.lnk | head -5
```

**Expected:** 00000160: 0048 554e 5452 4553 5300 433a 5c57 696e  .HUNTRESS.C:\Win
00000170: 646f 7773 5c53 7973 7465 6d33 325c 636d  dows\System32\cm
00000180: 642e 6578 6500 0037 0048 0075 006e 0074  d.exe..7.H.u.n.t

### exploitation: 3. The solve path by hand (command 2)

A Windows shortcut follows Microsoft's MS-SHLLINK format. A shortcut can record its target in up to three places: 1. the LinkTargetIDList: a chain of shell items (root folder, drive, folder, folder, file). Explorer uses these to walk the shell namespace; 2. the LinkInfo structure: the target as a path string, LocalBasePath plus CommonPathSuffix, with the volume's drive type, serial number and label; 3. StringData: optional strings (description, relative path, working directory, arguments, icon l

```python
# lnk_target.py 
import struct, sys

d = open(sys.argv[1], "rb").read()
assert d[:4] == b"L\0\0\0" and d[4:20] == bytes.fromhex("0114020000000000c000000000000046")
flags = struct.unpack_from("<I", d, 20)[0]
print("LinkFlags", hex(flags))
i = 76                                   # end of the 76-byte ShellLinkHeader
if flags & 0x01:                         # HasLinkTargetIDList: skip it (2-byte size + items)
    i += 2 + struct.unpack_from("<H", d, i)[0]
if flags & 0x02:                         # HasLinkInfo
    size, hdr, info_flags, vol_off, base_off, net_off, suffix_off = struct.unpack_from("<7I", d, i)
    info = d[i:i + size]
    base = info[base_off:info.index(b"\0", base_off)].decode("latin-1")
    suffix = info[suffix_off:info.index(b"\0", suffix_off)].decode("latin-1")
    print("LinkInfoFlags", info_flags, "LocalBasePath", repr(base), "CommonPathSuffix", repr(suffix))
    print("target =", base + suffix)
    i += size
for bit, name in ((0x4, "NAME"), (0x8, "RELATIVE_PATH"), (0x10, "WORKING_DIR"), (0x20, "ARGUMENTS"), (0x40, "ICON_LOCATION")):
    if flags & bit:                      # StringData: count of UTF-16 characters, then the text
        n = struct.unpack_from("<H", d, i)[0]
        print(name, repr(d[i + 2:i + 2 + 2 * n].decode("utf-16-le")))
        i += 2 + 2 * n
```

**Expected:** 00000160: 0048 554e 5452 4553 5300 433a 5c57 696e  .HUNTRESS.C:\Win
00000170: 646f 7773 5c53 7973 7465 6d33 325c 636d  dows\System32\cm
00000180: 642e 6578 6500 0037 0048 0075 006e 0074  d.exe..7.H.u.n.t

### exploitation: 3. The solve path by hand (command 3)

A Windows shortcut follows Microsoft's MS-SHLLINK format. A shortcut can record its target in up to three places: 1. the LinkTargetIDList: a chain of shell items (root folder, drive, folder, folder, file). Explorer uses these to walk the shell namespace; 2. the LinkInfo structure: the target as a path string, LocalBasePath plus CommonPathSuffix, with the volume's drive type, serial number and label; 3. StringData: optional strings (description, relative path, working directory, arguments, icon l

```bash
~/huntress-ctf/.venv/bin/python -I lnk_target.py /tmp/mf14/x/shortcut-001.lnk
```

**Expected:** 00000160: 0048 554e 5452 4553 5300 433a 5c57 696e  .HUNTRESS.C:\Win
00000170: 646f 7773 5c53 7973 7465 6d33 325c 636d  dows\System32\cm
00000180: 642e 6578 6500 0037 0048 0075 006e 0074  d.exe..7.H.u.n.t

### exploitation: 4. How the solver does it

The lane solver is solvers/metadata-forensics/properties_strict.py. For each question it: 1. reads the property from the answer id's item pattern (d14-lnk-001-), here lnk.target_path_windows; this is done in resolve(q); 2. finds the file the question names (target_file), here the shortcut inside the zip; 3. looks the property up in its table of registered readers (lookup). Failing that, it tries a synonym (synonym), then the nearest reader (guess). A registered reader's value is formatted by its

```python
NEW = {
    "lnk.target_path_windows": (M.lookup("lnk.target_path").fn, "text"),
}
```

**Expected:** returned plain only for a name the judge has accepted, otherwise as labels.

### analysis: 8. Reproduce offline

Make no Game Master request, and work on a copy. preflight.py --replay needs the copy to sit under a folder named day-NN, or the solver named with --solver: Each prints JSON with "equals_key": true, "unsure": [], "missing": [] and "seconds" about 0.03. solver_stderr contains NO SYNONYM … followed by NOTE …: answered by day_patch.py. This depends on two things in the working tree: solvers/metadata-forensics/day_patch.py must hold the NEW line above (git diff shows it). Once the file is reset to t

```bash
R=~/huntress-ctf
W=/tmp/mf14-replay
rm -rf $W && mkdir -p $W/day-14
cp -R $R/challenges/day-14/metadata-forensics-day-14-shortcut-home $W/day-14/
cd $R
for d in "" /time_trial /mastery; do
  .venv/bin/python tools/preflight.py --replay "$W/day-14/metadata-forensics-day-14-shortcut-home$d" \
      --solver solvers/metadata-forensics/properties_strict.py
done
```

**Expected:** shows it).

### analysis: 8. Reproduce offline (command 2)

Make no Game Master request, and work on a copy. preflight.py --replay needs the copy to sit under a folder named day-NN, or the solver named with --solver: Each prints JSON with "equals_key": true, "unsure": [], "missing": [] and "seconds" about 0.03. solver_stderr contains NO SYNONYM … followed by NOTE …: answered by day_patch.py. This depends on two things in the working tree: solvers/metadata-forensics/day_patch.py must hold the NEW line above (git diff shows it). Once the file is reset to t

```bash
T=/tmp/mf14-tree
rm -rf $T && mkdir -p $T/challenges && cp -R $R/solvers $T/ && cp -R $R/challenges/_ledger $T/challenges/
# 1. the template in place of the patch: "equals_key": false, "missing": ["d14-lnk-001-…"]
cp $T/solvers/metadata-forensics/day_patch_template.py $T/solvers/metadata-forensics/day_patch.py
.venv/bin/python tools/preflight.py --replay $W/day-14/metadata-forensics-day-14-shortcut-home \
    --solver $T/solvers/metadata-forensics/properties_strict.py
# 2. the patch, but no ledger row for the key: "equals_key": false, "unsure": ["d14-lnk-001-…"]
cp $R/solvers/metadata-forensics/day_patch.py $T/solvers/metadata-forensics/day_patch.py
grep -v 'lnk.target_path_windows' $R/challenges/_ledger/metadata.jsonl > $T/challenges/_ledger/metadata.jsonl
.venv/bin/python tools/preflight.py --replay $W/day-14/metadata-forensics-day-14-shortcut-home \
    --solver $T/solvers/metadata-forensics/properties_strict.py
```

**Expected:** shows it).

### analysis: 8. Reproduce offline (command 3)

Make no Game Master request, and work on a copy. preflight.py --replay needs the copy to sit under a folder named day-NN, or the solver named with --solver: Each prints JSON with "equals_key": true, "unsure": [], "missing": [] and "seconds" about 0.03. solver_stderr contains NO SYNONYM … followed by NOTE …: answered by day_patch.py. This depends on two things in the working tree: solvers/metadata-forensics/day_patch.py must hold the NEW line above (git diff shows it). Once the file is reset to t

```bash
.venv/bin/python solvers/metadata-forensics/properties_strict.py \
    $W/day-14/metadata-forensics-day-14-shortcut-home/artifact/metadata-day-14-evidence.zip
.venv/bin/python solvers/metadata-forensics/properties_strict.py \
    --coverage $W/day-14/metadata-forensics-day-14-shortcut-home/attempt.json
```

**Expected:** shows it).

## Lessons Learned

- The qualifier word cost the opener its answer.
- The reader was there, and the facts page printed the right value (lnk.target_path = C:\Windows\System32\cmd.exe) in the same facts page, 13 lines above the NO SYNONYM line.
- The Day 14 look-ahead (docs/retro/day-14/predictions-metadata.md) had staged shortcuts and found that a name with the structure's word in front (lnk.link_info_local_base_path) was None while lnk.local_base_path cost one probe.
- The build added such structure words as aliases, but a qualifier word at the end (_windows) was not foreseen.
- The review notes propose reading a trailing qualifier (windows, unix, posix, …) off to the base reader, the way the Day 14 build reads off a trailing guid.
- STOP at 09:00:02.11; the standby agent's alert at 09:00:05 (CAUSE new property lnk target path windows has no reader but lnk target p

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-14/metadata-forensics.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-14/metadata-forensics.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
