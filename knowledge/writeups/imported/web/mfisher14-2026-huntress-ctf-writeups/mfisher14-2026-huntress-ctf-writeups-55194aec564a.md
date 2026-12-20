# Package Deal: Day 21, Metadata Forensics

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8C0CBF1F62BE275A`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-21/metadata-forensics.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-21/metadata-forensics.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (all three modes): Mobile packages have been mirrored under friendly filenames. Recover Android package identities, distinguish rebuilds from clones, and expose the borrowed product name. The prompt promises more than the day asked. Only the package identity was asked. No question asked about "rebuilds", "clones" or a "borrowed product name". The manifest also carries an application label (Huntress Evidence 08281778 in our variant), which nothing asked for.

## Concept

Prompt (all three modes): Mobile packages have been mirrored under friendly filenames. Recover Android package identities, distinguish rebuilds from clones, and expose the borrowed product name. The prompt promises more than the day asked. Only the package identity was asked. No question asked about "rebuilds", "clones" or a "borrowed product name". The manifest also carries an application label (Huntress Evidence 08281778 in our variant), which nothing asked for.

## Objective

Reproduce the documented solution for Package Deal: Day 21, Metadata Forensics and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3.1 Today's question: the package name
- 3.1 Today's question: the package name (command 2)
- 3.1 Today's question: the package name (command 3)
- 3.2 The cumulative questions (Time Trial and Mastery)

## Tools

python, strings, file

## Phases

### analysis: 3.1 Today's question: the package name

Step 1: unpack. The evidence zip holds the APK, and the APK is itself a zip. Step 2: recognise binary XML. An Android app declares its package name in the package attribute of the root element of AndroidManifest.xml. Inside a built APK that file is not text. It is compiled "binary XML" (AXML), a sequence of chunks. Each chunk starts with a little-endian u16 type, u16 header size, u32 chunk size: Reading those bytes: 0300 0800 30070000: type 0x0003 (an XML document), an 8-byte header, and 0x730 =

```bash
unzip -q base/artifact/metadata-day-21-evidence.zip -d x/base
unzip -l x/base/mobile-001.apk
     1840  01-01-1980 00:00   AndroidManifest.xml
      912  01-01-1980 00:00   classes.dex
      323  01-01-1980 00:00   META-INF/FIXTURE-.SF
     1367  01-01-1980 00:00   META-INF/FIXTURE-.RSA
      199  01-01-1980 00:00   META-INF/MANIFEST.MF
```

**Expected:** $ ~/huntress-ctf/.venv/bin/python -I scripts/axml_package.py x/base/mobile-001.apk
'com.huntress.arena.p08281778'

### analysis: 3.1 Today's question: the package name (command 2)

Step 1: unpack. The evidence zip holds the APK, and the APK is itself a zip. Step 2: recognise binary XML. An Android app declares its package name in the package attribute of the root element of AndroidManifest.xml. Inside a built APK that file is not text. It is compiled "binary XML" (AXML), a sequence of chunks. Each chunk starts with a little-endian u16 type, u16 header size, u32 chunk size: Reading those bytes: 0300 0800 30070000: type 0x0003 (an XML document), an 8-byte header, and 0x730 =

```bash
unzip -p x/base/mobile-001.apk AndroidManifest.xml | xxd | head -2
00000000: 0300 0800 3007 0000 0100 1c00 1004 0000  ....0...........
00000010: 1e00 0000 0000 0000 0000 0000 9400 0000  ................
```

**Expected:** $ ~/huntress-ctf/.venv/bin/python -I scripts/axml_package.py x/base/mobile-001.apk
'com.huntress.arena.p08281778'

### analysis: 3.1 Today's question: the package name (command 3)

Step 1: unpack. The evidence zip holds the APK, and the APK is itself a zip. Step 2: recognise binary XML. An Android app declares its package name in the package attribute of the root element of AndroidManifest.xml. Inside a built APK that file is not text. It is compiled "binary XML" (AXML), a sequence of chunks. Each chunk starts with a little-endian u16 type, u16 header size, u32 chunk size: Reading those bytes: 0300 0800 30070000: type 0x0003 (an XML document), an 8-byte header, and 0x730 =

```python
# scripts/axml_package.py
import struct, sys, zipfile

b = zipfile.ZipFile(sys.argv[1]).read("AndroidManifest.xml")
assert struct.unpack_from("<H", b, 0)[0] == 0x0003          # RES_XML_TYPE: binary XML
pos, strings = struct.unpack_from("<H", b, 2)[0], []
while pos + 8 <= len(b):
    ctype, hsize, size = struct.unpack_from("<HHI", b, pos)
    if ctype == 0x0001:                                     # string pool
        count, _, flags, sstart, _ = struct.unpack_from("<5I", b, pos + 8)
        assert not flags & 0x100, "UTF-8 pool: not handled in this short version"
        for off in struct.unpack_from(f"<{count}I", b, pos + hsize):
            p = pos + sstart + off
            n = struct.unpack_from("<H", b, p)[0]           # length in UTF-16 units (short form)
            strings.append(b[p + 2:p + 2 + 2 * n].decode("utf-16le"))
    elif ctype == 0x0102:                                   # start element
        _, name, astart, asize, acount = struct.unpack_from("<IIHHH", b, pos + 16)
        for i in range(acount):
            _, aname, raw, _, _, dtype, data = struct.unpack_from("<IIIHBBI", b, pos + 16 + astart + i * asize)
            if strings[name] == "manifest" and strings[aname] == "package":
                print(repr(strings[raw]))
    pos += size
```

**Expected:** $ ~/huntress-ctf/.venv/bin/python -I scripts/axml_package.py x/base/mobile-001.apk
'com.huntress.arena.p08281778'

### analysis: 3.2 The cumulative questions (Time Trial and Mastery)

These are earlier days' components, and the shipped solver answered all of them plain. First unpack the timed deliveries. The Mastery zip holds five inner zips, one per set: By hand, the identity set is plain shell work. The values below are from the Time Trial (variant-specific) and match its key.json: The synthesis answer is that list as compact JSON: ["message-001.eml","managed-001.dll","panel-001.png","evidence-note.txt","mobile-001.apk"]. roster-filename names no file in its text. The solve

```bash
unzip -q base/time_trial/artifact/evidence.zip -d x/tt
unzip -q base/mastery/artifact/metadata-forensics-day-21-package-deal-mastery.zip -d x/m
for i in 1 2 3 4 5; do unzip -q x/m/evidence-0$i.zip -d x/m/s$i; done
```

### analysis: 3.2 The cumulative questions (Time Trial and Mastery) (command 2)

These are earlier days' components, and the shipped solver answered all of them plain. First unpack the timed deliveries. The Mastery zip holds five inner zips, one per set: By hand, the identity set is plain shell work. The values below are from the Time Trial (variant-specific) and match its key.json: The synthesis answer is that list as compact JSON: ["message-001.eml","managed-001.dll","panel-001.png","evidence-note.txt","mobile-001.apk"]. roster-filename names no file in its text. The solve

```bash
cd x/tt
stat -f %z roster.csv                       # roster-size-bytes
29
md5 -q evidence-note.txt                    # evidence-note-md5
8fbb3388b06bc7dc512be1157c490d4f
xxd -l 16 -p evidence-note.txt              # evidence-note-magic-prefix-hex-16
43617365203437334544353038454435
head -c 3 evidence-note.txt | xxd           # no EF BB BF, so text-utf8-bom-present = false
00000000: 4361 73                                  Cas
shasum -a 256 evidence-note.txt panel-001.png managed-001.dll message-001.eml mobile-001.apk \
    | sort | awk '{print $2}'                 # the synthesis: ascending SHA-256 order
message-001.eml
managed-001.dll
panel-001.png
evidence-note.txt
mobile-001.apk
```

### analysis: 8. Reproduce offline

These commands were tested. They make no Game Master request and write nothing in the repository apart from Python's bytecode caches; everything else they write is under /tmp. The first three lines put a fresh copy of the saved attempt (base, with time_trial/ and mastery/ inside it) under /tmp. Remove an older copy first: if $C/base already exists, cp -R nests the new copy inside it. Each replay prints JSON. On this tree all three report "equals_key": true, "missing": [] and "unsure": [], with 1

```bash
cd ~/huntress-ctf
C=/tmp/md21-replay; rm -rf $C; mkdir -p $C
cp -R challenges/day-21/metadata-forensics-day-21-package-deal $C/base

# replay each mode with the lane solver (it loads solvers/metadata-forensics/day_patch.py)
for d in base base/time_trial base/mastery; do
  .venv/bin/python tools/preflight.py --replay $C/$d \
      --solver solvers/metadata-forensics/properties_strict.py
done
```

### analysis: 8. Reproduce offline (command 2)

These commands were tested. They make no Game Master request and write nothing in the repository apart from Python's bytecode caches; everything else they write is under /tmp. The first three lines put a fresh copy of the saved attempt (base, with time_trial/ and mastery/ inside it) under /tmp. Remove an older copy first: if $C/base already exists, cp -R nests the new copy inside it. Each replay prints JSON. On this tree all three report "equals_key": true, "missing": [] and "unsure": [], with 1

Documented artifact:
L=/tmp/md21-ledger; rm -rf $L; mkdir -p $L/_ledger
head -28 challenges/_ledger/metadata.jsonl > $L/_ledger/metadata.jsonl
HUNTRESS_CHALLENGES=$L .venv/bin/python tools/preflight.py --replay $C/base \
    --solver solvers/metadata-forensics/properties_strict.py

### analysis: 8. Reproduce offline (command 3)

These commands were tested. They make no Game Master request and write nothing in the repository apart from Python's bytecode caches; everything else they write is under /tmp. The first three lines put a fresh copy of the saved attempt (base, with time_trial/ and mastery/ inside it) under /tmp. Remove an older copy first: if $C/base already exists, cp -R nests the new copy inside it. Each replay prints JSON. On this tree all three report "equals_key": true, "missing": [] and "unsure": [], with 1

Documented artifact:
mkdir -p $C/x/base $C/scripts
unzip -q $C/base/artifact/metadata-day-21-evidence.zip -d $C/x/base
# save the script of section 3.1 as $C/scripts/axml_package.py, then:
cd $C && ~/huntress-ctf/.venv/bin/python -I scripts/axml_package.py x/base/mobile-001.apk
# 'com.huntress.arena.p08281778'   (variant-specific)

## Lessons Learned

- The enumerator had no reader for this kind of answer. Its three candidates were the
- The model tier found the right fact, "manifest package attribute utf16", but its value
- The day review marks candidate-picks, fix-packet and proposer-enum as problem for this

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-21/metadata-forensics.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-21/metadata-forensics.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
