---
id: challenge-sus-42107e
name: sus
description: Overall difficulty for me (From 1-10 stars): ★★★★★★☆☆☆☆ Something about this audio is pretty _sus_... Author: gsemaj Difficulty: Easy
category: misc
triggers: [sus, general, buckeyectf 2022]
tools: [python, file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-c97ec5c08e7f
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [audacity]
---
# sus

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-c97ec5c08e7f.json` (`TECH-89824743529B7E93`)
**Source validation:** `imported`

## When to use

- sus
- general
- BuckeyeCTF 2022

## Steps

### 1. Find the flag

In this challenge, we can download a file: Hmm... A sound file. Let's fire up Audacity to find anything weird: Nothing weird here. Let's switch to Spectrogram mode: Still no dice. Then, after I banging my head against the wall, I googled about audio steganography: Let's look at this Medium blog! Hmm... Using LSB algorithm to hide hidden messages?? Let's copy and paste that receiver.py to our attacker machine! Run that script! We got the flag!

```python
#!/usr/bin/env python3

import wave
song = wave.open("sus.wav", mode='rb')
# Convert audio to byte array
frame_bytes = bytearray(list(song.readframes(song.getnframes())))

# Extract the LSB of each byte
extracted = [frame_bytes[i] & 1 for i in range(len(frame_bytes))]
# Convert byte array back to string
string = "".join(chr(int("".join(map(str,extracted[i:i+8])),2)) for i in range(0,len(extracted),8))
# Cut off at the filler characters
decoded = string.split("###")[0]

# Print the extracted text
print("Sucessfully decoded: "+decoded)
song.close()
```

**Expected:** ┌──(root🌸siunam)-[~/ctf/BuckeyeCTF-2022/Misc/sus] └─# file sus.wav sus.wav: RIFF (little-endian) data, WAVE audio, Microsoft PCM, 16 bit, mono 48000 Hz ... ┌──(root🌸siunam)-[~/ctf/BuckeyeCTF-2022/Misc/sus] └─# audacity sus.wav

### 2. Find the flag (command 2)

In this challenge, we can download a file: Hmm... A sound file. Let's fire up Audacity to find anything weird: Nothing weird here. Let's switch to Spectrogram mode: Still no dice. Then, after I banging my head against the wall, I googled about audio steganography: Let's look at this Medium blog! Hmm... Using LSB algorithm to hide hidden messages?? Let's copy and paste that receiver.py to our attacker machine! Run that script! We got the flag! Documented artifact: ┌──(root🌸siunam)-[~/ctf/BuckeyeCTF-2022/Misc/sus] └─# python3 solve.py Sucessfully decoded: <REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG>[...]

**Expected:** ┌──(root🌸siunam)-[~/ctf/BuckeyeCTF-2022/Misc/sus] └─# file sus.wav sus.wav: RIFF (little-endian) data, WAVE audio, Microsoft PCM, 16 bit, mono 48000 Hz ... ┌──(root🌸siunam)-[~/ctf/BuckeyeCTF-2022/Misc/sus] └─# audacity sus.wav

## Placeholders to review

`LSB`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
