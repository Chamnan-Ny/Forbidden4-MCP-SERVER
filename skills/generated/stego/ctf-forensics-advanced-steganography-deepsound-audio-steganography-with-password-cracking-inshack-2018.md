---
id: ctf-forensics-advanced-steganography-deepsound-audio-steganography-with-password-cracking-inshack-2018
name: CTF Forensics - Advanced Steganography - DeepSound Audio Steganography with Password Cracking (INShAck 2018)
description: Two-phase audio steganography: part 1 visible in Audacity spectrogram, part 2 hidden with DeepSound tool (password-protected). Use deepsound2john.py to extract the hash, crack with John, then retrieve hidden files.
category: stego
triggers: [deepsound audio steganography with password cracking inshack, audio_steganography, steganography, ctf, forensics, advanced, deepsound, audio, password, cracking]
tools: [python, file, john, git]
artifacts: [.png, .txt]
requires: [target]
auto: false
trusted: false
priority: 50
network: true
validation: imported
source_playbook: ljagiello-ctf-skills-1623421999250c
source_type: technique
version: 1.0.0
level: advanced
depends_on: [stego-category-overview]
references: [skill:stego-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [audacity]
---
# CTF Forensics - Advanced Steganography - DeepSound Audio Steganography with Password Cracking (INShAck 2018)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-1623421999250c.json` (`TECH-0CFA4389EA785B6B`)
**Source validation:** `imported`

## When to use

- DeepSound Audio Steganography with Password Cracking (INShAck 2018)
- audio_steganography
- steganography

## Steps

### 1. Recognize DeepSound Audio Steganography with Password Cracking (INShAck 2018)

Two-phase audio steganography: part 1 visible in Audacity spectrogram, part 2 hidden with DeepSound tool (password-protected). Use deepsound2john.py to extract the hash, crack with John, then retrieve hidden files.

### 2. DeepSound Audio Steganography with Password Cracking (INShAck 2018)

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

### 3. DeepSound Audio Steganography with Password Cracking (INShAck 2018) (implementation 2)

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

### 4. DeepSound Audio Steganography with Password Cracking (INShAck 2018) (implementation 3)

Apply the documented deepsound audio steganography with password cracking (inshack 2018) technique with challenge-specific parameters and inspect the result.

```bash
# deepsound2john.py is part of John the Ripper bleeding-jumbo
git clone https://github.com/openwall/john.git
# Script located at: john/run/deepsound2john.py

# DeepSound GUI (Windows): http://jpinsoft.net/deepsound/
# For Linux: run under Wine or use the extracted hash + john approach
```

## Placeholders to review

`GUI`, `CLI`, `WAV`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
