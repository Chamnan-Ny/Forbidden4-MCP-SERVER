# Ghost in the Spectrogram — Full Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-018EACAA082683B0`
> Repository: DHRUV-MULANI/zero-trace-ctf-writeups
> Original path: Ghost_in_the_Spectrogram/WRITEUP.md
> Source: https://github.com/DHRUV-MULANI/zero-trace-ctf-writeups/blob/1d1ac62c4855690109197871d1eea9d5e4b35b71/Ghost_in_the_Spectrogram/WRITEUP.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

1. evidence.img.gz decompresses to an ext4 image (volume EVIDENCE). 2. debugfs lsdel shows one deleted inode (15) — a deleted stereo WAV (voice.wav). 3. The WAV's right channel is pure LSB stego; the left channel is decoy audio. 4. Right-channel sample & 1 yields: GHST + uint32 BE = 0x40 + a 64-byte OpenSSL blob (Salted). 5. The left-channel spectrogram (11–21 s, 4.4–6.7 kHz) contains drawn text that is rotated 180°. 6. Segmenting the glyphs and OCR'ing the 180°-rotated image reads: ECHO-7-LANTERN. 7. 0x40 = 64 is the exact length of the OpenSSL blob — the other ~57 KB after it is decoy. 8. openssl enc -d -aes-256-cbc -pbkdf2 -md sha256 -pass pass:ECHO-7-LANTERN → flag.

## Concept

Reproduce the documented solution for Ghost in the Spectrogram — Full Writeup and recover the flag.

## Objective

Reproduce the documented solution for Ghost in the Spectrogram — Full Writeup and recover the flag.

## Prerequisites

- Everything was done on Linux with a mix of shell and Python. That constraint mattered later: all signal processing was hand-rolled with numpy + numpy.fft, and all images were rendered with matplotlib / PIL. Working directory:

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 11/11 snippets parsed; none executed.

## Indicators

- 1. Environment & tooling
- 2.1 The artifact
- 2.1 The artifact (command 2)
- 2.2 Identify the image

## Tools

python, file, binwalk, openssl

## Phases

### analysis: 1. Environment & tooling

Everything was done on Linux with a mix of shell and Python. That constraint mattered later: all signal processing was hand-rolled with numpy + numpy.fft, and all images were rendered with matplotlib / PIL. Working directory:

**Expected:** Available: file, gzip, debugfs (e2fsprogs), binwalk, 7z,
           python3 + numpy / matplotlib / PIL / wave,
           ffmpeg, tesseract, faster-whisper, vosk, openssl
NOT available: scipy, opencv (cv2), sox
...
/home/boss/Works/ctf/Zero_trace/Ghost_in_the_Spectrogram

### analysis: 2.1 The artifact

It was a gzip, so decompress it (keeping the original):

```bash
ls -l
# evidence.img.gz
```

### analysis: 2.1 The artifact (command 2)

It was a gzip, so decompress it (keeping the original):

```bash
gunzip -k evidence.img.gz
# -> evidence.img (8,388,608 bytes = exactly 8 MiB)
```

### analysis: 2.2 Identify the image

So it is not a disk image with partitions — it is a bare ext4 filesystem that can be mounted or read directly with debugfs. Key filesystem parameters:

```bash
file evidence.img
```

**Expected:** evidence.img: Linux rev 1.0 ext4 filesystem data,
UUID=4ce854e7-3ce8-4b85-8544-d2f4cb4ac0cf, volume name "EVIDENCE"
(extents) (64bit) (large files) (huge files)
...
Volume name: EVIDENCE
Block size:  1024
Block count: 8192   (8 MiB)
Inode count: 2048

### analysis: 3.1 Root directory contents

This revealed the normal run-of-the-mill files (including a couple of obvious decoys, see §3.6) and, importantly, no obvious "flag" file.

```bash
debugfs -R "ls -l /" evidence.img
```

**Expected:** revealed the normal run-of-the-mill files (including a couple of obvious decoys, see §3.

### analysis: 3.2 The only deleted inode

There is exactly one deleted file. That is the whole point of the challenge: the "ghost" is the deleted recording.

```bash
debugfs -R "lsdel" evidence.img
```

**Expected:** Inode  Owner  Mode    Size      Blocks   Time deleted
    15   1000 100644 1850844   1808/  1808 Tue Oct 20 09:24:59 2026
1 deleted inodes found.

### analysis: 3.3 Inode metadata

The extents were still intact — the blocks had not been reused — so a raw dump would recover the full file.

```bash
debugfs -R "stat " evidence.img
```

**Expected:** Inode: 15   Type: regular    Mode:  0644
Size: 1850844
Blockcount: 3616
EXTENTS:
(0-1807):1652-3459

### exploitation: 3.4 Recover the deleted file

The original name was recovered separately from the directory entry / string search as voice.wav.

```bash
debugfs -R "dump  deleted_file" evidence.img
```

### exploitation: 3.5 Identify the recovered file

Python confirms the geometry: So: 462,700 frames, stereo, 22,050 Hz, 16-bit PCM, ~20.98 s. Note: 462700 frames is 462700 bits = 57,837.5 bytes if you extract 1 LSB per frame — this odd number becomes important in §5 and §6.

```bash
file deleted_file
```

**Expected:** RIFF (little-endian) data, WAVE audio, Microsoft PCM,
16 bit, stereo 22050 Hz

### exploitation: 3.5 Identify the recovered file (command 2)

Python confirms the geometry: So: 462,700 frames, stereo, 22,050 Hz, 16-bit PCM, ~20.98 s. Note: 462700 frames is 462700 bits = 57,837.5 bytes if you extract 1 LSB per frame — this odd number becomes important in §5 and §6.

```python
import wave
w = wave.open('deleted_file','rb')
print(w.getnframes(), w.getframerate(), w.getnchannels(), w.getsampwidth())
# 462700 22050 2 2
print(w.getnframes()/w.getframerate())   # 20.984 s
```

**Expected:** RIFF (little-endian) data, WAVE audio, Microsoft PCM,
16 bit, stereo 22050 Hz

### analysis: 3.6 Decoy files (recorded for completeness)

Two files were plainly decoys: notes.txt → Meeting moved. Nothing to see here. .old_backup → base64: <REDACTED_FLAG>

```bash
echo 'Q1RGe24xYzNfdHJ5X3RoMXNfMXNfNF9kM2MweX0K' | base64 -d
#
```

### analysis: 4.1 Split the channels

The WAV is stereo, so the two channels were exported separately for inspection: (Equivalently, numpy.frombuffer(...).reshape(-1,2) and take [:,0] / [:,1].)

```bash
ffmpeg -i deleted_file -map_channel 0.0.0 left.wav  -ar 16000 left16k.wav
ffmpeg -i deleted_file -map_channel 0.0.1 right.wav -ar 16000 right16k.wav
```

## Lessons Learned

- A length field is data, not decoration.
- If a format gives you a size, use it before you feed a parser the whole buffer.
- Validate with the *first* block, not the padding.
- CBC padding tells you “key maybe right”; the first block tells you “key definitely right”.
- Never accept exit-code 0 as proof when the cipher has no padding.
- Spectrogram text is often transformed.

## Source

- Repository: `DHRUV-MULANI/zero-trace-ctf-writeups`
- Path: `Ghost_in_the_Spectrogram/WRITEUP.md`
- Commit: `1d1ac62c4855690109197871d1eea9d5e4b35b71`
- URL: https://github.com/DHRUV-MULANI/zero-trace-ctf-writeups/blob/1d1ac62c4855690109197871d1eea9d5e4b35b71/Ghost_in_the_Spectrogram/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
