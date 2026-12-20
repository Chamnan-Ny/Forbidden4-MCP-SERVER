# 34-undertone

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B0D7C5E7F94F5E0D`
> Repository: White0xdi3/NullOrigin-CTF-2026-Writeups
> Original path: stego/34-undertone.md
> Source: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/stego/34-undertone.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** Unknown
**Difficulty:** 

## Description

undertone.wav — 7,056,152 B. 40.000 s of telephone room tone, 16-bit PCM stereo at 44,100 Hz. The LEFT channel carries the stage; the RIGHT channel carries plain tone plus every decoy. linetest.wav — 2,822,444 B. 16.000 s, same format, same scheme on the left channel, but keyed on a published string over a published plaintext. No decoys, nothing planted. line-notes.txt — the engineer's note. Names the calibration plaintext in full, points at the left channel, and says the key comes "off the card, in the ordinary way, from the run before this one." description.txt — story only, no hints. The tone itself is band-limited hiss at -42 dBFS RMS with 50 Hz mains hum and a few relay clicks, drawn in

## Concept

undertone.wav — 7,056,152 B. 40.000 s of telephone room tone, 16-bit PCM stereo at 44,100 Hz. The LEFT channel carries the stage; the RIGHT channel carries plain tone plus every decoy. linetest.wav — 2,822,444 B. 16.000 s, same format, same scheme on the left channel, but keyed on a published string over a published plaintext. No decoys, nothing planted. line-notes.txt — the engineer's note. Names the calibration plaintext in full, points at the left channel, and says the key comes "off the card, in the ordinary way, from the run before this one." description.txt — story only, no hints. The tone itself is band-limited hiss at -42 dBFS RMS with 50 Hz mains hum and a few relay clicks, drawn in

## Objective

Reproduce the documented solution for 34-undertone and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The calibration file
- Solve

## Tools

python, strings, file, exiftool

## Phases

### analysis: The calibration file

linetest.wav exists purely to teach the mechanism: same scheme, keyed on SHA-256(b"LINE TEST") — the ordinary key schedule applied to a fixed string instead of a flag — over the plaintext NULL0RIGIN LINE TEST 1 OF 1, stated in full in the notes "as a works entry, stamp and check and all." You hold ciphertext, key, and plaintext; only the mechanism itself is missing. That's the actual exercise — derivation, not recognition. There's nothing to look up and nothing off-the-shelf to run. One conseque

Documented artifact:
chip length   256 : -
chip length   512 : -
chip length  1024 : -
chip length  2048 : PLATE, b'NULL0RIGIN LINE TEST 1 OF 1'
chip length  4096 : -
chip length  8192 : -

### exploitation: Solve

solve.py re-derives every step from the shipped files. Part A sweeps the chip length on linetest.wav using only its published key and plaintext. Part B decodes undertone.wav with the stage-33 key at the chip length A found, then prints the recovered flag and share. It also prints the right-channel LSB decoy as found.

```bash
python3 solve.py
```

## Source

- Repository: `White0xdi3/NullOrigin-CTF-2026-Writeups`
- Path: `stego/34-undertone.md`
- Commit: `fe40f7056c249e9f04e57e76e84496a463c49796`
- URL: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/stego/34-undertone.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
