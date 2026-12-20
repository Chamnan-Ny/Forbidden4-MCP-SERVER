# Metadata Forensics, Day 17: "Hear Me Out" (lane: metadata-forensics)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-66F68CA655E74D34`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-17/metadata-forensics.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-17/metadata-forensics.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `registry_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

Metadata Forensics is cumulative. Each day adds one new file type or property. The base (Single Solve) asks only the new item. The timed modes ask the new item again on a fresh variant, together with the Day 1 identity set and the items of Days 4 to 7, 9 and 12 to 16 (one each, except two for Day 7's zip and three for Day 9's PE). Since Day 15 they also ask one cross-file "synthesis" question. The shipped solver is solvers/metadata-forensics/properties_strict.py. It is a strict registry over a stack of reader packs, and it gives a plain answer only when the fact and its answer format have both been judged before. What changed on Day 17. The first three points come from the base's drift.md, w

## Concept

Metadata Forensics is cumulative. Each day adds one new file type or property. The base (Single Solve) asks only the new item. The timed modes ask the new item again on a fresh variant, together with the Day 1 identity set and the items of Days 4 to 7, 9 and 12 to 16 (one each, except two for Day 7's zip and three for Day 9's PE). Since Day 15 they also ask one cross-file "synthesis" question. The shipped solver is solvers/metadata-forensics/properties_strict.py. It is a strict registry over a stack of reader packs, and it gives a plain answer only when the fact and its answer format have both been judged before. What changed on Day 17. The first three points come from the base's drift.md, w

## Objective

Reproduce the documented solution for Metadata Forensics, Day 17: "Hear Me Out" (lane: metadata-forensics) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- 3.1 The new question: the audio codec of a WAV file
- 3.1 The new question: the audio codec of a WAV file (command 2)
- 3.1 The new question: the audio codec of a WAV file (command 3)

## Tools

python, strings, file, exiftool

## Phases

### exploitation: 3. The solve path by hand

Work on a copy, never inside the saved attempt. The commands below were run on such a copy; ffprobe and exiftool are the Homebrew builds on this machine.

```bash
cd ~/huntress-ctf
S=/tmp/md17 && mkdir -p $S/base $S/tt
unzip -q challenges/day-17/metadata-forensics-day-17-hear-me-out/artifact/metadata-day-17-evidence.zip -d $S/base
unzip -q challenges/day-17/metadata-forensics-day-17-hear-me-out/time_trial/artifact/evidence.zip -d $S/tt
```

### analysis: 3.1 The new question: the audio codec of a WAV file

A WAV file is a RIFF container: the bytes RIFF, a 4-byte little-endian size, the form type WAVE, then chunks, each a 4-byte id, a 4-byte little-endian size and the body (padded to an even length). The fmt chunk describes the samples. Its first two bytes are the format tag (1 is integer PCM, 3 is IEEE float). Bytes 14 and 15 of the body are the bits per sample. Reading it: the fmt chunk is 16 bytes (1000 0000). Format tag 0100 = 1 (PCM), channels 0100 = 1, sample rate 803e 0000 = 16,000 Hz, byte

```bash
xxd -l 48 $S/base/audio-001.wav
```

### analysis: 3.1 The new question: the audio codec of a WAV file (command 2)

A WAV file is a RIFF container: the bytes RIFF, a 4-byte little-endian size, the form type WAVE, then chunks, each a 4-byte id, a 4-byte little-endian size and the body (padded to an even length). The fmt chunk describes the samples. Its first two bytes are the format tag (1 is integer PCM, 3 is IEEE float). Bytes 14 and 15 of the body are the bits per sample. Reading it: the fmt chunk is 16 bytes (1000 0000). Format tag 0100 = 1 (PCM), channels 0100 = 1, sample rate 803e 0000 = 16,000 Hz, byte

Documented artifact:
00000000: 5249 4646 9e9c 0000 5741 5645 666d 7420  RIFF....WAVEfmt
00000010: 1000 0000 0100 0100 803e 0000 007d 0000  .........>...}..
00000020: 0200 1000 4c49 5354 3200 0000 494e 464f  ....LIST2...INFO

### analysis: 3.1 The new question: the audio codec of a WAV file (command 3)

A WAV file is a RIFF container: the bytes RIFF, a 4-byte little-endian size, the form type WAVE, then chunks, each a 4-byte id, a 4-byte little-endian size and the body (padded to an even length). The fmt chunk describes the samples. Its first two bytes are the format tag (1 is integer PCM, 3 is IEEE float). Bytes 14 and 15 of the body are the bits per sample. Reading it: the fmt chunk is 16 bytes (1000 0000). Format tag 0100 = 1 (PCM), channels 0100 = 1, sample rate 803e 0000 = 16,000 Hz, byte

```bash
ffprobe -v error -select_streams a:0 -show_entries stream=codec_name,codec_long_name,sample_rate,channels,bits_per_sample -of default=nw=1 $S/base/audio-001.wav
```

### analysis: 3.2 The synthesis question (timed only)

Hash the four named files and sort the names by digest, ascending: On our Time Trial variant this gives managed-001.dll (27c3…), evidence-note.txt (3f2f…), panel-001.png (d170…), audio-001.wav (db94…). The answer is that list as compact JSON, ["managed-001.dll","evidence-note.txt","panel-001.png","audio-001.wav"]. The order is variant-specific: the Mastery sets gave four different orders, because the note's and the PNG's bytes change between variants while the DLL and the WAV stay the same.

```bash
cd $S/tt && shasum -a 256 evidence-note.txt panel-001.png managed-001.dll audio-001.wav | sort | awk '{print $2}'
```

### analysis: 3.3 The cumulative items (timed only)

Nothing new here. Each was judged on an earlier day, and earlier write-ups explain them. Commands that reproduce our Time Trial key (every value variant-specific): The conventions to remember: pe.coff_machine_u16_hex is written padded to four digits (0x014c, while hex() prints 0x14c). The entry RVA is padded to eight (0x00065bd0). The OOXML external targets are sorted ascending, not kept in file order (the rels file lists /evidence/d87c… before /control; the key has /control first). msi.product_

```bash
cd $S/tt
wc -c  bom false)
exiftool -s -ImageSize camera-001.jpg panel-001.png   # 577x1054, 990x296 (WIDTHxHEIGHT)
head -c 8 document-001.pdf                 # %PDF-1.4 -> 1.4
unzip -Z1 evidence-drop-001.zip            # member names in central-directory order; count 2
exiftool -s -LocalBasePath shortcut-001.lnk   # C:\Windows\System32\cmd.exe
grep -i '^message-id' message-001.eml      # , angle brackets kept
unzip -p document-15-001.docx word/_rels/document.xml.rels | tr '>' '\n' | grep External
~/huntress-ctf/.venv/bin/python -I -c "
import pefile,dnfile
pe=pefile.PE('telemetry-agent-001.exe'); print(hex(pe.FILE_HEADER.Machine), '0x%08x'%pe.OPTIONAL_HEADER.AddressOfEntryPoint)
print(dnfile.dnPE('managed-001.dll').net.mdtables.Module.rows[0].Mvid)"
```

### analysis: 8. Reproduce offline

Never run a tool inside challenges/. Copy the attempt first. These replays use the working tree's day_patch.py and the labels ledger, which now holds the accepted ffprobe_codec_name. That is why the base replays plain, with nothing unsure. On a tree without the patch, the base question is None again, as it was at 09:00:02. The armed export the opener ran () has the empty template as its day_patch.py, and a copy of solvers/ without the patch replays the base as 1 0 False, with the audio id missin

```bash
cd ~/huntress-ctf
S=/tmp/md17-replay && rm -rf $S && mkdir -p $S
cp -R challenges/day-17/metadata-forensics-day-17-hear-me-out $S/attempt

# Replay each mode against its key (no Game Master request). With the copy outside challenges/,
# the solver must be named.
for d in attempt attempt/time_trial attempt/mastery; do
  .venv/bin/python tools/preflight.py --replay $S/$d --solver solvers/metadata-forensics/properties_strict.py 2>/dev/null \
    | python3 -c "import json,sys; r=json.load(sys.stdin); print(r['questions'], r['answered'], r['equals_key'], r['unsure'], r['seconds'])"
done
# expected: 1 1 True [] ~0.03 / 22 22 True [] ~0.05 / 110 110 True [] ~0.11-0.12

# The facts the solver reads from the WAV (the same page the STOP printed):
mkdir -p $S/x && unzip -q $S/attempt/artifact/metadata-day-17-evidence.zip -d $S/x
.venv/bin/python solvers/metadata-forensics/properties_strict.py $S/x/audio-001.wav
```

### analysis: 8. Reproduce offline (command 2)

Never run a tool inside challenges/. Copy the attempt first. These replays use the working tree's day_patch.py and the labels ledger, which now holds the accepted ffprobe_codec_name. That is why the base replays plain, with nothing unsure. On a tree without the patch, the base question is None again, as it was at 09:00:02. The armed export the opener ran () has the empty template as its day_patch.py, and a copy of solvers/ without the patch replays the base as 1 0 False, with the audio id missin

```bash
T=/tmp/md17-nopatch && mkdir -p $T
rsync -a --exclude 'metadata-forensics/day_patch.py' --exclude '__pycache__' solvers $T/
.venv/bin/python tools/preflight.py --replay $S/attempt --solver $T/solvers/metadata-forensics/properties_strict.py 2>/dev/null \
  | python3 -c "import json,sys; r=json.load(sys.stdin); print(r['questions'], r['answered'], r['equals_key'], r['missing'])"
# 1 0 False ['d17-audio-001-media-primary-audio-codec-name']
```

## Lessons Learned

- The only loss was the STOP on the base.
- Timeline from _open/timing.jsonl, status.jsonl and ALERTS.log: That is about 31.5 s from the STOP to the resume's verify.py.
- The files split it roughly as: 10 s to the agent's CAUSE line, 15 s more until the patch file was last written, and about 6 s from then to the resume (the agent's own transcript is not on disk, so what it did inside each stretch is not known).
- Day 16 needed no agent, and its base was CORRECT at 09:00:04.
- The Day 17 look-ahead (docs/retro/day-17/predictions-metadata.md) bet on more mail: .eml threading headers, Outlook .msg, mbox counts.
- It staged 20 candidates, none of them audio, and the words wav, audio and media appear nowhere on the page.

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-17/metadata-forensics.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-17/metadata-forensics.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
