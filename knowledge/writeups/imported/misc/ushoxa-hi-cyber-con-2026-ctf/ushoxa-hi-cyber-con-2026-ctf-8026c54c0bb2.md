# Dead Air

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F0B1BDF4C2066CE1`
> Repository: ushoxa/HI-Cyber-Con-2026-CTF
> Original path: Miscellaneous/Dead Air/Dead Air.md
> Source: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Miscellaneous/Dead%20Air/Dead%20Air.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** HI Cyber Con 2026 CTF
**Difficulty:** 

## Description

The supplied dead-air.zip had SHA-256 dfe73eb9bb3fc8e02e4f5fa5dddbd6689791d9eb49f7d042941d3e31df55637f. It contained a recording, kestrel_last_recording.wav, and an encrypted archive, kestrel_logbook.7z. A separate spectrogram for each stereo channel was essential. The right channel visually spelled KSTR-7742-VXQ. Using that exact text as the 7z password opened the logbook, exposing logbook_page.png and operator_codepad.png. The left channel carried a timed tone sequence. Band-pass filtering around 600–800 Hz and measuring a smoothed amplitude envelope separated dots, dashes, character gaps, and word gaps. The recorded decoder used a 0.15-second threshold for marks and character gaps and 0.4

## Concept

The supplied dead-air.zip had SHA-256 dfe73eb9bb3fc8e02e4f5fa5dddbd6689791d9eb49f7d042941d3e31df55637f. It contained a recording, kestrel_last_recording.wav, and an encrypted archive, kestrel_logbook.7z. A separate spectrogram for each stereo channel was essential. The right channel visually spelled KSTR-7742-VXQ. Using that exact text as the 7z password opened the logbook, exposing logbook_page.png and operator_codepad.png. The left channel carried a timed tone sequence. Band-pass filtering around 600–800 Hz and measuring a smoothed amplitude envelope separated dots, dashes, character gaps, and word gaps. The recorded decoder used a 0.15-second threshold for marks and character gaps and 0.4

## Objective

Reproduce the documented solution for Dead Air and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Inspect both channels
- Decode the symbols
- Flag candidate and caveat

## Tools

python

## Phases

### analysis: Inspect both channels

The supplied dead-air.zip had SHA-256 dfe73eb9bb3fc8e02e4f5fa5dddbd6689791d9eb49f7d042941d3e31df55637f. It contained a recording, kestrel_last_recording.wav, and an encrypted archive, kestrel_logbook.7z. A separate spectrogram for each stereo channel was essential. The right channel visually spelled KSTR-7742-VXQ. Using that exact text as the 7z password opened the logbook, exposing logbook_page.png and operator_codepad.png. The left channel carried a timed tone sequence. Band-pass filtering aro

```bash
7z x -pKSTR-7742-VXQ -ologbook kestrel_logbook.7z
```

**Expected:** KESTREL STATION OFF AIR KEY IS NIGHTJAR LISTEN WITH YOUR EYES

### exploitation: Decode the symbols

Transcribe the logbook's 28 glyphs in numbered order using the operator code pad. This yielded 59R_6L3Q9BYGBQ3QZAYZMP3QIZ92. The key is NIGHTJAR; the alphabet includes digits and underscore, so ordinary 26-letter Vigenere is insufficient.

```python
alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_'
ciphertext = '59R_6L3Q9BYGBQ3QZAYZMP3QIZ92'
key = 'NIGHTJAR'
message = ''.join(
    alphabet[(alphabet.index(c) - alphabet.index(key[i % len(key)])) % len(alphabet)]
    for i, c in enumerate(ciphertext)
)
assert message == 'S1L3NC3_W4S_TH3_M3SS4G3_6R3V'
print('<REDACTED_FLAG>')
```

### flag_recovery: Flag candidate and caveat

The decoding is reproducible from the transcription above. Lowercasing the message was a proposed submission correction, not something demonstrated by an acceptance response in the available history.

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `ushoxa/HI-Cyber-Con-2026-CTF`
- Path: `Miscellaneous/Dead Air/Dead Air.md`
- Commit: `5a244e972dd80965ae1d786de3661c334351a04e`
- URL: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Miscellaneous/Dead%20Air/Dead%20Air.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
