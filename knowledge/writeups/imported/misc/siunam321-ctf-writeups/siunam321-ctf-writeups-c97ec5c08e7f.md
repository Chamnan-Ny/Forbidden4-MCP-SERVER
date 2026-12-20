# sus

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-89824743529B7E93`
> Repository: siunam321/CTF-Writeups
> Original path: BuckeyeCTF-2022/Misc/sus/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/BuckeyeCTF-2022/Misc/sus/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** BuckeyeCTF 2022
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★★★★★★☆☆☆☆ Something about this audio is pretty _sus_... Author: gsemaj Difficulty: Easy

## Concept

Overall difficulty for me (From 1-10 stars): ★★★★★★☆☆☆☆ Something about this audio is pretty _sus_... Author: gsemaj Difficulty: Easy

## Objective

Reproduce the documented solution for sus and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag
- Find the flag (command 2)

## Tools

python, file, audacity

## Phases

### flag_recovery: Find the flag

In this challenge, we can download a file: Hmm... A sound file. Let's fire up Audacity to find anything weird: Nothing weird here. Let's switch to Spectrogram mode: Still no dice. Then, after I banging my head against the wall, I googled about audio steganography: Let's look at this Medium blog! Hmm... Using LSB algorithm to hide hidden messages?? Let's copy and paste that receiver.py to our attacker machine! Run that script! We got the flag!

```py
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

**Expected:** ┌──(root🌸siunam)-[~/ctf/BuckeyeCTF-2022/Misc/sus]
└─# file sus.wav 
sus.wav: RIFF (little-endian) data, WAVE audio, Microsoft PCM, 16 bit, mono 48000 Hz
...
┌──(root🌸siunam)-[~/ctf/BuckeyeCTF-2022/Misc/sus]
└─# audacity sus.wav

### flag_recovery: Find the flag (command 2)

In this challenge, we can download a file: Hmm... A sound file. Let's fire up Audacity to find anything weird: Nothing weird here. Let's switch to Spectrogram mode: Still no dice. Then, after I banging my head against the wall, I googled about audio steganography: Let's look at this Medium blog! Hmm... Using LSB algorithm to hide hidden messages?? Let's copy and paste that receiver.py to our attacker machine! Run that script! We got the flag!

Documented artifact:
┌──(root🌸siunam)-[~/ctf/BuckeyeCTF-2022/Misc/sus]
└─# python3 solve.py
Sucessfully decoded: <REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG>[...]

**Expected:** ┌──(root🌸siunam)-[~/ctf/BuckeyeCTF-2022/Misc/sus]
└─# file sus.wav 
sus.wav: RIFF (little-endian) data, WAVE audio, Microsoft PCM, 16 bit, mono 48000 Hz
...
┌──(root🌸siunam)-[~/ctf/BuckeyeCTF-2022/Misc/sus]
└─# audacity sus.wav

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `BuckeyeCTF-2022/Misc/sus/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/BuckeyeCTF-2022/Misc/sus/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
