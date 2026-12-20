# CTF Forensics - Advanced Steganography - MIDI Note-On/Note-Off Pitch Pair Encoding (X-MAS CTF 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EE0B6057FD659B68`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/stego-advanced.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-advanced.md#fft-frequency-domain-steganography-pragyan-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Zion): Distributed file is a valid .docx (ZIP archive). Extract it normally and you see only a decoy document. Reverse the entire file byte-for-byte and the result is *also* a valid ZIP archive — containing a second word/media/*.png whose contents are the flag.

## Concept

(Zion): Distributed file is a valid .docx (ZIP archive). Extract it normally and you see only a decoy document. Reverse the entire file byte-for-byte and the result is *also* a valid ZIP archive — containing a second word/media/*.png whose contents are the flag.

## Objective

Apply the documented Byte-Reversed .docx ZIP Bidirectional Archive (Security Fest CTF 2018) technique when a challenge shows the same pattern.

## Prerequisites

- Install: pip install stego-lsb

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (H@rDl4u6H): Image encodes data in frequency domain via 2D FFT.
- FFT Frequency Domain Steganography (Pragyan 2026)
- (Melodie): WAV contains SSTV signal (Scottie 1) that decodes to "SEEMS LIKE A DEADEND". Real flag in 2-bit LSB of audio samples.
- SSTV Red Herring + LSB Audio Stego (0xFun 2026)
- (Phone Home): Audio file contains phone dialing tones encoding data.
- DTMF Audio Decoding
- (Quantum Message): Audio with dual-tone sequences at non-standard frequencies, aligned at regular intervals (e.g., every 1 second). Hints about "harmonic oscillators" or physics po
- Custom Frequency DTMF / Dual-Tone Keypad Encoding (EHAX 2026)
- (Penguin): MKV/video file with two nearly-identical audio tracks. Hidden data is embedded as a tiny difference between the tracks, invisible when listening to either individually.
- Multi-Track Audio Differential Subtraction (EHAX 2026)
- (Beneath the Armor): Standard LSB tools (zsteg, stegsolve) fail because different bit positions are used per RGB channel: Red channel bit 0, Green channel bit 1, Blue channel bit 2
- Cross-Channel Multi-Bit LSB Steganography (ApoorvCTF 2026)
- (Piano): Identify dominant frequencies via FFT (Fast Fourier Transform), map to musical notes (A-G), then read the letter names as a word.
- Audio FFT Musical Note Identification (BYPASS CTF 2025)
- (Piano metadata): Audio file metadata (exiftool comment field) contains underscore-separated numbers representing octal-encoded ASCII values (digits 0-7 only).
- Audio Metadata Octal Encoding (BYPASS CTF 2025)
- (Silent Archive): Deeply nested tar archives where data is encoded in whitespace characters (spaces, tabs, newlines) within file names or content.
- Nested Tar Archive with Whitespace Encoding (UTCTF 2026)
- Two-phase audio steganography: part 1 visible in Audacity spectrogram, part 2 hidden with DeepSound tool (password-protected). Use deepsound2john.py to extract the hash, crack with
- DeepSound Audio Steganography with Password Cracking (INShAck 2018)
- WAV file contains two distinct waveform shapes representing binary 0 and 1. Group 8 bits into bytes and decode as ASCII.
- Audio Waveform Binary Encoding (BackdoorCTF 2013)
- Audio file contains visual data hidden in the frequency domain, visible only in a spectrogram view.
- Audio Spectrogram Hidden QR Code (BaltCTF 2013)
- (Zion): Distributed file is a valid .docx (ZIP archive). Extract it normally and you see only a decoy document. Reverse the entire file byte-for-byte and the result is *also* a val
- Byte-Reversed .docx ZIP Bidirectional Archive (Security Fest CTF 2018)
- MIDI file plays nothing recognisable but has a strict alternating Note-On/Note-Off pattern. The hidden message is split one byte per *pair*: ord(char) = note_on_pitch + note_off_pi
- MIDI Note-On/Note-Off Pitch Pair Encoding (X-MAS CTF 2018)

## Tools

python, numpy, file, zsteg, exiftool, john, git, audacity, sonic-visualiser, binwalk

## Phases

### analysis: Recognize MIDI Note-On/Note-Off Pitch Pair Encoding (X-MAS CTF 2018)

MIDI file plays nothing recognisable but has a strict alternating Note-On/Note-Off pattern. The hidden message is split one byte per *pair*: ord(char) = note_on_pitch + note_off_pitch. Sometimes encoded as high/low nibble: ord(char) = (on << 4) | off.

### exploitation: MIDI Note-On/Note-Off Pitch Pair Encoding (X-MAS CTF 2018)

Apply the documented midi note-on/note-off pitch pair encoding (x-mas ctf 2018) technique with challenge-specific parameters and inspect the result.

```python
import mido
mid = mido.MidiFile('hidden.mid')
ons, offs = [], []
for ev in mid.tracks[0]:
    if ev.type == 'note_on':   ons.append(ev.note)
    elif ev.type == 'note_off': offs.append(ev.note)
flag = ''.join(chr(o + f) for o, f in zip(ons, offs))
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/stego-advanced.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-advanced.md#fft-frequency-domain-steganography-pragyan-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/stego-advanced.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/stego-advanced.md#fft-frequency-domain-steganography-pragyan-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/stego-advanced.md#sstv-red-herring-lsb-audio-stego-0xfun-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/stego-advanced.md#dtmf-audio-decoding
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/stego-advanced.md#custom-frequency-dtmf-dual-tone-keypad-encoding-ehax-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/stego-advanced.md#multi-track-audio-differential-subtraction-ehax-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/stego-advanced.md#cross-channel-multi-bit-lsb-steganography-apoorvctf-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/stego-advanced.md#audio-fft-musical-note-identification-bypass-ctf-2025
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/stego-advanced.md#audio-metadata-octal-encoding-bypass-ctf-2025
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/stego-advanced.md#nested-tar-archive-with-whitespace-encoding-utctf-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/stego-advanced.md#deepsound-audio-steganography-with-password-cracking-inshack-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/stego-advanced.md#audio-waveform-binary-encoding-backdoorctf-2013
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/stego-advanced.md#audio-spectrogram-hidden-qr-code-baltctf-2013
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/stego-advanced.md#byte-reversed-docx-zip-bidirectional-archive-security-fest-ctf-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/stego-advanced.md#midi-note-onnote-off-pitch-pair-encoding-x-mas-ctf-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
