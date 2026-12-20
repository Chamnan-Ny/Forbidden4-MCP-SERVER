# CTF Forensics - Advanced Steganography - MIDI Note-On/Note-Off Pitch Pair Encoding (X-MAS CTF 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C3C659C597667F3E`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/stego-advanced.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-advanced.md#midi-note-onnote-off-pitch-pair-encoding-x-mas-ctf-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `audio_steganography`
**Platform:** CTF Skills
**Difficulty:** 

## Description

MIDI file plays nothing recognisable but has a strict alternating Note-On/Note-Off pattern. The hidden message is split one byte per *pair*: ord(char) = note_on_pitch + note_off_pitch. Sometimes encoded as high/low nibble: ord(char) = (on << 4) | off.

## Concept

Apply the documented MIDI Note-On/Note-Off Pitch Pair Encoding (X-MAS CTF 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented MIDI Note-On/Note-Off Pitch Pair Encoding (X-MAS CTF 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- MIDI file plays nothing recognisable but has a strict alternating Note-On/Note-Off pattern. The hidden message is split one byte per *pair*: ord(char) = note_on_pitch + note_off_pi
- MIDI Note-On/Note-Off Pitch Pair Encoding (X-MAS CTF 2018)

## Tools

python, file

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
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-advanced.md#midi-note-onnote-off-pitch-pair-encoding-x-mas-ctf-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
