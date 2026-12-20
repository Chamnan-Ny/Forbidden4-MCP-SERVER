# CTF Forensics - Advanced Steganography - DeepSound Audio Steganography with Password Cracking (INShAck 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0CFA4389EA785B6B`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/stego-advanced.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-advanced.md#deepsound-audio-steganography-with-password-cracking-inshack-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `audio_steganography`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Two-phase audio steganography: part 1 visible in Audacity spectrogram, part 2 hidden with DeepSound tool (password-protected). Use deepsound2john.py to extract the hash, crack with John, then retrieve hidden files.

## Concept

Apply the documented DeepSound Audio Steganography with Password Cracking (INShAck 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented DeepSound Audio Steganography with Password Cracking (INShAck 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- Two-phase audio steganography: part 1 visible in Audacity spectrogram, part 2 hidden with DeepSound tool (password-protected). Use deepsound2john.py to extract the hash, crack with
- DeepSound Audio Steganography with Password Cracking (INShAck 2018)

## Tools

python, file, john, git, audacity

## Phases

### analysis: Recognize DeepSound Audio Steganography with Password Cracking (INShAck 2018)

Two-phase audio steganography: part 1 visible in Audacity spectrogram, part 2 hidden with DeepSound tool (password-protected). Use deepsound2john.py to extract the hash, crack with John, then retrieve hidden files.

### exploitation: DeepSound Audio Steganography with Password Cracking (INShAck 2018)

Apply the documented deepsound audio steganography with password cracking (inshack 2018) technique with challenge-specific parameters and inspect the result.

```bash
# Phase 1: Check spectrogram for visible text
sox audio.wav -n spectrogram -o spec.png

# Phase 2: Extract DeepSound password hash
python3 deepsound2john.py audio.wav > hash.txt

# Crack password
john --wordlist=rockyou.txt hash.txt

# Extract hidden file with DeepSound GUI or CLI using cracked password
```

### analysis: DeepSound Audio Steganography with Password Cracking (INShAck 2018) (implementation 2)

Apply the documented deepsound audio steganography with password cracking (inshack 2018) technique with challenge-specific parameters and inspect the result.

```python
# DeepSound embeds a signature in WAV files
# Check for DeepSound header pattern in audio data
with open('audio.wav', 'rb') as f:
    data = f.read()
    # DeepSound uses specific byte patterns in the audio data section
    # deepsound2john.py from John the Ripper's bleeding-jumbo branch
    # handles detection and hash extraction automatically
```

### analysis: DeepSound Audio Steganography with Password Cracking (INShAck 2018) (implementation 3)

Apply the documented deepsound audio steganography with password cracking (inshack 2018) technique with challenge-specific parameters and inspect the result.

```bash
# deepsound2john.py is part of John the Ripper bleeding-jumbo
git clone https://github.com/openwall/john.git
# Script located at: john/run/deepsound2john.py

# DeepSound GUI (Windows): http://jpinsoft.net/deepsound/
# For Linux: run under Wine or use the extracted hash + john approach
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/stego-advanced.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-advanced.md#deepsound-audio-steganography-with-password-cracking-inshack-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
