# Music assignment

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-97379260B67BAB2C`
> Repository: siunam321/CTF-Writeups
> Original path: VU-Cyberthon-2023/Steganography/Music-assignment/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/VU-Cyberthon-2023/Steganography/Music-assignment/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `audio_steganography`
**Platform:** VU Cyberthon 2023
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Music assignment and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag
- Find the flag (command 2)
- Find the flag (command 3)

## Tools

file, audacity

## Phases

### flag_recovery: Find the flag

In this challenge, we can download a file: We can open it in firefox: Hmm... Nothing weird? Let's view the source page: The bit.ly link looks sussy: It's a google drive shared file! Let's download it! It's a WAV sound file. If we open it in Audacity and listen it, you'll find that it's a morse code: We can go to an online tool to decode it: We found it! Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/VU-Cyberthon-2023/Steganography/Music-assignment)-[2023.02.25|18:58:17(HKT)]
└> file Music_assignment.zip
Music_assignment.zip: Zip archive data, at least v2.0 to extract, compression method=deflate
┌[siunam♥earth]-(~/ctf/VU-Cyberthon-2023/Steganography/Music-assignment)-[2023.02.25|18:58:18(HKT)]
└> unzip Music_assignment.zip
Archive:  Music_assignment.zip
  inflating: VU Cyberthon 2023.html
```

**Expected:** [...]

### flag_recovery: Find the flag (command 2)

In this challenge, we can download a file: We can open it in firefox: Hmm... Nothing weird? Let's view the source page: The bit.ly link looks sussy: It's a google drive shared file! Let's download it! It's a WAV sound file. If we open it in Audacity and listen it, you'll find that it's a morse code: We can go to an online tool to decode it: We found it! Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/VU-Cyberthon-2023/Steganography/Music-assignment)-[2023.02.25|18:58:21(HKT)]
└> firefox VU\ Cyberthon\ 2023.html
```

**Expected:** [...]

### flag_recovery: Find the flag (command 3)

In this challenge, we can download a file: We can open it in firefox: Hmm... Nothing weird? Let's view the source page: The bit.ly link looks sussy: It's a google drive shared file! Let's download it! It's a WAV sound file. If we open it in Audacity and listen it, you'll find that it's a morse code: We can go to an online tool to decode it: We found it! Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/VU-Cyberthon-2023/Steganography/Music-assignment)-[2023.02.25|18:58:32(HKT)]
└> file CT-Instrument-23.wav
CT-Instrument-23.wav: RIFF (little-endian) data, WAVE audio, Microsoft PCM, 8 bit, mono 11050 Hz
```

**Expected:** [...]

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `VU-Cyberthon-2023/Steganography/Music-assignment/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/VU-Cyberthon-2023/Steganography/Music-assignment/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
