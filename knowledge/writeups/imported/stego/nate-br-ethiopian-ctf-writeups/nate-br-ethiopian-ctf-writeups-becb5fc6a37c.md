# Sound Waves — Audio Stego

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F36B3FC60F8B2A61`
> Repository: Nate-br/ethiopian-ctf-writeups
> Original path: BunaByte/stego/Sound Waves — Audio Stego.md
> Source: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/stego/Sound%20Waves%20—%20Audio%20Stego.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `audio_steganography`
**Platform:** —
**Difficulty:** 

## Description

A WAV audio file with a hint that data was "tacked onto the end of a dead signal." The flag sits in the file's slack space — after the legitimate audio data chunk, where audio players never look.

## Concept

A WAV audio file with a hint that data was "tacked onto the end of a dead signal." The flag sits in the file's slack space — after the legitimate audio data chunk, where audio players never look.

## Objective

Reproduce the documented solution for Sound Waves — Audio Stego and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reconnaissance
- Solution
- Solution (command 2)

## Tools

python, strings, file

## Phases

### recon: Reconnaissance

1. Extract and identify the file The file is a standard WAV audio file, 264,703 bytes. 2. Understand the WAV file structure WAV files have a chunked format: RIFF header (12 bytes) fmt chunk (audio format info) data chunk (actual audio samples) The hint "tacked onto the end of a dead signal" suggests data is appended AFTER the audio data chunk.

```bash
unzip secret_audio_kiZ63V7.zip
Files: secret_audio.wav

file secret_audio.wav
secret_audio.wav: RIFF (little-endian) data, WAVE audio,
Microsoft PCM, 16 bit, mono 44100 Hz
```

### exploitation: Solution

1. Parse the WAV structure and check for extra bytes Output: 2. Extract the flag 59 extra bytes were found after the WAV data chunk, containing:

```python
with open('secret_audio.wav', 'rb') as f:
    data = f.read()
data_pos = data.find(b'data')
chunk_size = int.from_bytes(data[data_pos+4:data_pos+8], 'little')
data_end = data_pos + 8 + chunk_size
print(f'File size: {len(data)}')
print(f'WAV data ends at: {data_end}')
print(f'Extra bytes: {len(data) - data_end}')
extra = data[data_end:]
print(f'Content: {extra}')
```

**Expected:** --- HIDDEN MESSAGE ---
[REDACTED]
--- END ---

### exploitation: Solution (command 2)

1. Parse the WAV structure and check for extra bytes Output: 2. Extract the flag 59 extra bytes were found after the WAV data chunk, containing:

```bash
File size: 264703
WAV data ends at: 264644
Extra bytes: 59
Content: b'\n\n--- HIDDEN MESSAGE ---\[REDACTED]\n--- END ---\n\n'
```

**Expected:** --- HIDDEN MESSAGE ---
[REDACTED]
--- END ---

## Lessons Learned

- File format analysis — understanding WAV file structure (RIFF header, chunks, data chunk with explicit size) is the key to finding appended data.
- Appended data detection — check for data beyond the declared file structure.
- Hint interpretation — "tacked onto the end" directly described where the flag was hidden.
- Simple extraction — sometimes steganography is just appending data after the legitimate file content, relying on parsers to ignore extra bytes.
- Tools — Python binary reading, hex editors, or even the strings command can reveal appended data.

## Source

- Repository: `Nate-br/ethiopian-ctf-writeups`
- Path: `BunaByte/stego/Sound Waves — Audio Stego.md`
- Commit: `d4d7fb1eb4726f6088db6b8db57db8802e6d1712`
- URL: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/stego/Sound%20Waves%20—%20Audio%20Stego.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
