# Before You Go — Day 26, Metadata Forensics

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4739C3451A6BEE33`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-26/metadata-forensics.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-26/metadata-forensics.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `registry_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (all three modes). "Prefetch evidence records what Windows prepared to execute even after filenames changed. Recover executable identities and connect execution traces to the correct hosts." Delivery. Each attempt delivers one ZIP. Base: metadata-day-26-evidence.zip, a single member trace-001.pf (3,896 bytes). Time Trial: evidence.zip, 23 members — one specimen per metadata lane day (a .jpg, .png, .pdf, .zip, .exe, .dll, .msi, .lnk, .docx, .eml, .wav, .mp4, .elf, .bin, .apk, .jar, .sqlite, .evtx, .hiv, .pf) plus a few text/CSV "evidence notes". Mastery: one 6.7 MB …-mastery.zip that is a zip of zips: ten inner archives evidence-01.zip … evidence-10.zip, each the same 23-file evidence bundle for one set. Questions and formats. The base asks exactly one question: d26-prefetch-001-prefetch-executable-name — "Determine prefetch.executable_name for trace-001.pf." — kind: exact_text, "e

## Concept

Prompt (all three modes). "Prefetch evidence records what Windows prepared to execute even after filenames changed. Recover executable identities and connect execution traces to the correct hosts." Delivery. Each attempt delivers one ZIP. Base: metadata-day-26-evidence.zip, a single member trace-001.pf (3,896 bytes). Time Trial: evidence.zip, 23 members — one specimen per metadata lane day (a .jpg, .png, .pdf, .zip, .exe, .dll, .msi, .lnk, .docx, .eml, .wav, .mp4, .elf, .bin, .apk, .jar, .sqlite, .evtx, .hiv, .pf) plus a few text/CSV "evidence notes". Mastery: one 6.7 MB …-mastery.zip that is a zip of zips: ten inner archives evidence-01.zip … evidence-10.zip, each the same 23-file evidence bundle for one set. Questions and formats. The base asks exactly one question: d26-prefetch-001-prefetch-executable-name — "Determine prefetch.executable_name for trace-001.pf." — kind: exact_text, "e

## Objective

Reproduce the documented solution for Before You Go — Day 26, Metadata Forensics and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The new field: `prefetch.executable_name
- The new field: `prefetch.executable_name` (command 2)
- The cumulative battery (identity + 22 inherited fields + synthesis)
- 7. Reproduce offline

## Tools

python, strings, file

## Phases

### analysis: The new field: `prefetch.executable_name`

A Windows Prefetch file records the file an application loaded on launch, so it survives even after the binary on disk is renamed — which is exactly the prompt's point. Two concrete steps: (1) Is it compressed? Look at the first bytes. MAM\x04 is Microsoft's compressed-prefetch wrapper: byte 3 = 0x04 means Xpress Huffman, and the little-endian u32 at offset 4 is the decompressed size (here 0x3c34 = 15,412). Everything after the 8-byte header is the compressed stream. (Not every variant is compre

```bash
unzip -p metadata-day-26-evidence.zip trace-001.pf | xxd | head -1
00000000: 4d41 4d04 343c 0000 94a9 a6ca b7aa ab9b  MAM.4<..........
```

### analysis: The new field: `prefetch.executable_name` (command 2)

A Windows Prefetch file records the file an application loaded on launch, so it survives even after the binary on disk is renamed — which is exactly the prompt's point. Two concrete steps: (1) Is it compressed? Look at the first bytes. MAM\x04 is Microsoft's compressed-prefetch wrapper: byte 3 = 0x04 means Xpress Huffman, and the little-endian u32 at offset 4 is the decompressed size (here 0x3c34 = 15,412). Everything after the 8-byte header is the compressed stream. (Not every variant is compre

```python
import zipfile, struct, sys
sys.path.insert(0, "solvers/toolkits"); import windows as w
d   = zipfile.ZipFile("metadata-day-26-evidence.zip").read("trace-001.pf")
out = w.lzxpress_huffman(d[8:], struct.unpack_from(" 15412 bytes, starts SCCA
assert out[4:8] == b"SCCA" and struct.unpack_from(" CMD.EXE  (this variant)
```

### analysis: The cumulative battery (identity + 22 inherited fields + synthesis)

These are last-pull-replays-cold properties; the solver already had judge-accepted conventions for every one of them from its own day. By hand: Identity. Hash/size/BOM of a named member. The member name is in the question (Inspect \evidence-note-5f7e53.txt\); read those exact bytes and run md5sum/sha1sum/ sha256sum, wc -c, or check the first three bytes for EF BB BF (UTF-8 BOM → true). The "first evidence note filename" is the delivered .txt whose stem matches the id. Inherited fields. Open each

```python
import zipfile, hashlib, json
z = zipfile.ZipFile("evidence.zip")
files = ["evidence-note-5f7e53.txt","document-001.pdf","document-15-001.docx",
         "macos-001.bin","trace-001.pf"]
print(json.dumps(sorted(files, key=lambda f: hashlib.sha256(z.read(f)).hexdigest()),
                 separators=(",", ":")))
# -> ["document-15-001.docx","trace-001.pf","evidence-note-5f7e53.txt","document-001.pdf","macos-001.bin"]
```

### analysis: 7. Reproduce offline

Work on a copy — tools/run.py/verify.py rewrite files inside an attempt folder, and preflight.py --replay is read-only but should still be pointed at a copy. Read the new field straight from the base bytes by hand: Confirm the Mastery's zip-of-zips layout and that every timed variant is uncompressed SCCA:

```bash
cd ~/huntress-ctf

# 1) Copy the saved attempt tree.
cp -r challenges/day-26/metadata-forensics-day-26-before-you-go /tmp/d26-meta

# 2) Replay each mode against its saved key (no Game Master calls). equals_key: true each time.
.venv/bin/python tools/preflight.py --replay /tmp/d26-meta \
    --solver solvers/metadata-forensics/properties_strict.py              # base: 1/1, 0.009 s
.venv/bin/python tools/preflight.py --replay /tmp/d26-meta/time_trial \
    --solver solvers/metadata-forensics/properties_strict.py              # TT:  31/31, 0.11 s
.venv/bin/python tools/preflight.py --replay /tmp/d26-meta/mastery \
    --solver solvers/metadata-forensics/properties_strict.py              # Mastery: 310/310, 0.525 s
```

### analysis: 7. Reproduce offline (command 2)

Work on a copy — tools/run.py/verify.py rewrite files inside an attempt folder, and preflight.py --replay is read-only but should still be pointed at a copy. Read the new field straight from the base bytes by hand: Confirm the Mastery's zip-of-zips layout and that every timed variant is uncompressed SCCA:

```bash
.venv/bin/python -I -c '
import zipfile, struct, sys
sys.path.insert(0, "solvers/toolkits"); import windows as w
d = zipfile.ZipFile("/tmp/d26-meta/artifact/metadata-day-26-evidence.zip").read("trace-001.pf")
out = w.lzxpress_huffman(d[8:], struct.unpack_from(" version 30 exe CMD.EXE
```

### analysis: 7. Reproduce offline (command 3)

Work on a copy — tools/run.py/verify.py rewrite files inside an attempt folder, and preflight.py --replay is read-only but should still be pointed at a copy. Read the new field straight from the base bytes by hand: Confirm the Mastery's zip-of-zips layout and that every timed variant is uncompressed SCCA:

```bash
.venv/bin/python -I -c '
import zipfile, io
z = zipfile.ZipFile("/tmp/d26-meta/mastery/artifact/metadata-forensics-day-26-before-you-go-mastery.zip")
for n in z.namelist():                       # evidence-01.zip ... evidence-10.zip
    pf = zipfile.ZipFile(io.BytesIO(z.read(n))).read("trace-001.pf")
    print(n, "MAM" if pf[:3]==b"MAM" else "plain-SCCA", len(pf))
'
```

## Lessons Learned

- Nothing cost us time on this lane. The lane was DONE ~12 s after release with no agent and
- The trap we didn't fall into: case-normalizing the executable name. The question format is
- Check the MAM magic first. The base file is compressed and the timed ones are not. A
- The base is a single new field; the battery lives in the timed modes. On these late days the
- Next time, first move: decompress MAM, confirm SCCA + version, read offset 16 as

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-26/metadata-forensics.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-26/metadata-forensics.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
