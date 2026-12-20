# 04 — Greatest Poet of All Time (Veer)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D3B0779907A2B757`
> Repository: KuantumKnight/ZeroDayHeist_CTF_Writeups
> Original path: 04-veer.md
> Source: https://github.com/KuantumKnight/ZeroDayHeist_CTF_Writeups/blob/40f26f6d424b61daf51dc8da24390e54bd47e94a/04-veer.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** medium

## Description

The greatest poet of all time left behind a hidden message. Can you find it? The challenge name "Veer" and the reference to the greatest poet point directly to Vinayak Damodar Savarkar — historically known as Veer Savarkar (वीर सावरकर), the legendary Indian revolutionary, freedom fighter, and poet. This is the first and most important OSINT deduction of the challenge.

## Concept

The greatest poet of all time left behind a hidden message. Can you find it? The challenge name "Veer" and the reference to the greatest poet point directly to Vinayak Damodar Savarkar — historically known as Veer Savarkar (वीर सावरकर), the legendary Indian revolutionary, freedom fighter, and poet. This is the first and most important OSINT deduction of the challenge.

## Objective

Reproduce the documented solution for 04 — Greatest Poet of All Time (Veer) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1 — Identify the File Type
- Step 1 — Identify the File Type (command 2)
- Step 2 — Analyse the WAV — Spectrogram
- Step 3 — Extract the ZIP

## Tools

file, binwalk, dig, audacity

## Phases

### analysis: Step 1 — Identify the File Type

No extension was given. Never assume. Interesting — it's a WAV audio file. But let's dig deeper: This file is a polyglot — a WAV audio file with a ZIP archive appended to the end. It can be: Played as audio ✅ Extracted as a ZIP archive ✅ This is a classic CTF polyglot technique. The file format reads from the front (WAV), and ZIP reads from the end (local file headers + central directory).

```bash
file veer
veer: RIFF (little-endian) data, WAVE audio, Microsoft PCM, ...
```

### analysis: Step 1 — Identify the File Type (command 2)

No extension was given. Never assume. Interesting — it's a WAV audio file. But let's dig deeper: This file is a polyglot — a WAV audio file with a ZIP archive appended to the end. It can be: Played as audio ✅ Extracted as a ZIP archive ✅ This is a classic CTF polyglot technique. The file format reads from the front (WAV), and ZIP reads from the end (local file headers + central directory).

```bash
binwalk veer

DECIMAL       HEXADECIMAL   DESCRIPTION
-----------------------------------------------------------------------
0             0x0           RIFF/WAVE audio file
[offset]      [hex]         Zip archive data, at least v2.0 to extract
```

### analysis: Step 2 — Analyse the WAV — Spectrogram

Open the file in Audacity (or any spectrogram viewer): In the spectrogram view, vertical tone bars are visible at specific intervals — a pattern consistent with Morse code encoding. Each distinct frequency burst corresponds to a dot or dash. Decoding the Morse: Decoded output: This references Savarkar's concept of Swatantrasoorya (Sun of Freedom) — confirming the Savarkar connection.

```bash
File → Import → Audio → veer
View → Show Spectrogram
```

**Expected:** SWATANTRASOORYA@PRX02

### exfiltration: Step 3 — Extract the ZIP

The ZIP is password protected. The Morse string is the password:

```bash
binwalk -e veer
# Extracts ZIP to _veer.extracted/

ls _veer.extracted/
[zip file]
```

### exfiltration: Step 3 — Extract the ZIP (command 2)

The ZIP is password protected. The Morse string is the password:

```bash
unzip -P SWATANTRASOORYA@PRX02 _veer.extracted/[archive].zip
# or directly:
unzip -P SWATANTRASOORYA@PRX02 veer
```

### flag_recovery: Step 4 — Read the Flag

Extraction yields flag.txt: The flag itself decodes as: "savarkaR was the greatest" — confirming every deduction.

```bash
cat flag.txt
<REDACTED_FLAG>
```

## Lessons Learned

- Never skip binwalk — polyglot files appear more common than you'd think in CTFs.
- Spectrogram steganography hides data in the frequency domain, not the waveform.
- Always check spectrograms for CTF audio files.
- Challenge names are OSINT — "Veer" wasn't random.
- The entire solution path flowed from identifying Savarkar.
- The password and the hidden data are always related — once you find the Savarkar reference, you know the ZIP password will reference the same theme.

## Source

- Repository: `KuantumKnight/ZeroDayHeist_CTF_Writeups`
- Path: `04-veer.md`
- Commit: `40f26f6d424b61daf51dc8da24390e54bd47e94a`
- URL: https://github.com/KuantumKnight/ZeroDayHeist_CTF_Writeups/blob/40f26f6d424b61daf51dc8da24390e54bd47e94a/04-veer.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
