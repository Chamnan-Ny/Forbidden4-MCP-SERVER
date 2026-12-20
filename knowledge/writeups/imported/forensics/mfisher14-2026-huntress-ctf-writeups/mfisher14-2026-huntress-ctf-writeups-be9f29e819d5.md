# Event Horizon — Day 24, Metadata Forensics

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-194B30A7A473AFC5`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-24/metadata-forensics.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-24/metadata-forensics.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `log_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (same string on all three modes): Windows event logs from several hosts have been duplicated, truncated, and bundled with reports. Count records accurately and find the selectively shortened timeline. What is delivered. Base (Single Solve): one archive, metadata-day-24-evidence.zip, holding exactly one member, events-001.evtx (an ElfFile\0-magic Windows event log). The base asks a single question. Time Trial: one archive, evidence.zip, holding the full cumulative fileset — one specimen per historical component (camera-001.jpg, panel-001.png, document-001.pdf, an inner evidence-drop-001.zip, telemetry-agent-001.exe, managed-001.dll, installer-001.msi, shortcut-001.lnk, document-15-001.docx, message-001.eml, audio-001.wav, video-001.mp4, collector-001.elf, macos-001.bin, mobile-001.apk, application-001.jar, database-001.sqlite, events-001.evtx) plus the three Day-1 "identity" files,

## Concept

Prompt (same string on all three modes): Windows event logs from several hosts have been duplicated, truncated, and bundled with reports. Count records accurately and find the selectively shortened timeline. What is delivered. Base (Single Solve): one archive, metadata-day-24-evidence.zip, holding exactly one member, events-001.evtx (an ElfFile\0-magic Windows event log). The base asks a single question. Time Trial: one archive, evidence.zip, holding the full cumulative fileset — one specimen per historical component (camera-001.jpg, panel-001.png, document-001.pdf, an inner evidence-drop-001.zip, telemetry-agent-001.exe, managed-001.dll, installer-001.msi, shortcut-001.lnk, document-15-001.docx, message-001.eml, audio-001.wav, video-001.mp4, collector-001.elf, macos-001.bin, mobile-001.apk, application-001.jar, database-001.sqlite, events-001.evtx) plus the three Day-1 "identity" files,

## Objective

Reproduce the documented solution for Event Horizon — Day 24, Metadata Forensics and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. The solve path by hand
- 2. The solve path by hand (command 2)
- 2. The solve path by hand (command 3)
- 7. Reproduce offline

## Tools

python, file

## Phases

### exploitation: 2. The solve path by hand

Everything is read from the bytes; no tool output is pasted into an answer. The new component — evtx.record_count. The twist in the prompt ("duplicated, truncated… count records accurately") is a warning that the easy header fields lie. The EVTX file header stores a NumberOfChunks and a next_record_id, and each 64 KiB chunk header stores a first/last record number*. None of those is the count you want when records are duplicated across chunks or a chunk is truncated. Count the actual stored Even

```bash
# extract the one member
python3 -c "import zipfile; zipfile.ZipFile('metadata-day-24-evidence.zip').extractall('x')"
# robust count: walk records inside each chunk's free-space boundary
python3 -  c + free:
            break
        total += 1; i += size
print('records =', total)
PY
```

**Expected:** output is pasted into an answer.

### exploitation: 2. The solve path by hand (command 2)

Everything is read from the bytes; no tool output is pasted into an answer. The new component — evtx.record_count. The twist in the prompt ("duplicated, truncated… count records accurately") is a warning that the easy header fields lie. The EVTX file header stores a NumberOfChunks and a next_record_id, and each 64 KiB chunk header stores a first/last record number*. None of those is the count you want when records are duplicated across chunks or a chunk is truncated. Count the actual stored Even

```bash
unzip -l evidence.zip | grep -E 'roster|evidence-note'
```

**Expected:** output is pasted into an answer.

### exploitation: 2. The solve path by hand (command 3)

Everything is read from the bytes; no tool output is pasted into an answer. The new component — evtx.record_count. The twist in the prompt ("duplicated, truncated… count records accurately") is a warning that the easy header fields lie. The EVTX file header stores a NumberOfChunks and a next_record_id, and each 64 KiB chunk header stores a first/last record number*. None of those is the count you want when records are duplicated across chunks or a chunk is truncated. Count the actual stored Even

```bash
# the audio file is only in the cumulative deliveries (Time Trial / Mastery), not the base
python3 -c "import zipfile; zipfile.ZipFile('evidence.zip').extractall('tt')"   # a Time Trial delivery
xxd -l4 tt/audio-001.wav                                            # real magic: fLaC here, not RIFF
ffprobe -v error -show_entries stream=codec_name -of default=nw=1 tt/audio-001.wav   # -> codec_name=flac
```

**Expected:** output is pasted into an answer.

### analysis: 7. Reproduce offline

These replay the saved solve on a copy, make no Game Master request, and do not touch the saved attempt (tools/preflight.py --replay and --offline would rewrite files in place if pointed at the real folder, so work on the copy). Use the repo's venv. Expected (observed) results: base answered 1/1, Time Trial 29/29, Mastery 232/232, each with equals_key=true, missing=0, unsure=0, repeats_rejected=[]. To reproduce the evtx.record_count and the audio-codec deception directly from the bytes:

```bash
cd ~/huntress-ctf

# 1) copy the attempt tree to /tmp, preserving the day-24/ layout preflight expects
rm -rf /tmp/d24rep && mkdir -p /tmp/d24rep/day-24
cp -R challenges/day-24/metadata-forensics-day-24-event-horizon /tmp/d24rep/day-24/

# 2) replay the base, Time Trial and Mastery against the shipped solver + day_patch.py
.venv/bin/python tools/preflight.py --replay /tmp/d24rep/day-24/metadata-forensics-day-24-event-horizon
.venv/bin/python tools/preflight.py --replay /tmp/d24rep/day-24/metadata-forensics-day-24-event-horizon/time_trial
.venv/bin/python tools/preflight.py --replay /tmp/d24rep/day-24/metadata-forensics-day-24-event-horizon/mastery
```

### analysis: 7. Reproduce offline (command 2)

These replay the saved solve on a copy, make no Game Master request, and do not touch the saved attempt (tools/preflight.py --replay and --offline would rewrite files in place if pointed at the real folder, so work on the copy). Use the repo's venv. Expected (observed) results: base answered 1/1, Time Trial 29/29, Mastery 232/232, each with equals_key=true, missing=0, unsure=0, repeats_rejected=[]. To reproduce the evtx.record_count and the audio-codec deception directly from the bytes:

```bash
# evtx record count (base) — 3 for this variant
python3 -c "import zipfile; zipfile.ZipFile('challenges/day-24/metadata-forensics-day-24-event-horizon/artifact/metadata-day-24-evidence.zip').extractall('/tmp/d24ev')"
# python-evtx's Evtx must be used as a context manager (the one-liner without `with` raises TypeError)
.venv/bin/python -c "import Evtx.Evtx as e
with e.Evtx('/tmp/d24ev/events-001.evtx') as log:
    print(sum(1 for _ in log.records()))"

# audio containers per Mastery set (extension is .wav, bytes are not)
.venv/bin/python - <<'PY'
import zipfile, io
z = zipfile.ZipFile('challenges/day-24/metadata-forensics-day-24-event-horizon/mastery/artifact/metadata-forensics-day-24-event-horizon-mastery.zip')
for i in range(1, 9):
    w = zipfile.ZipFile(io.BytesIO(z.read(f'evidence-0{i}.zip'))).read('audio-001.wav')
    print(f'set{i}', w[:4], 'ftyp' if w[4:8]==b'ftyp' else '')
PY
```

## Lessons Learned

- What cost time: the hex-suffixed identity filenames. They are not a *forensic* difficulty at all
- What was wrong at first: the first override only resolved roster, so the Mastery still missed
- What to check first next time. On this cumulative lane, the base is only the day's new component,

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-24/metadata-forensics.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-24/metadata-forensics.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
