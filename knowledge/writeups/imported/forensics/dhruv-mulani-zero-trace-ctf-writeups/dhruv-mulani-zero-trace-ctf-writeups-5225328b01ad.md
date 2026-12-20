# Last Ferry Out — HackCTF Challenge Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-781146BC3C0D20FF`
> Repository: DHRUV-MULANI/zero-trace-ctf-writeups
> Original path: Last_Ferry_Out_Writeup.md
> Source: https://github.com/DHRUV-MULANI/zero-trace-ctf-writeups/blob/1d1ac62c4855690109197871d1eea9d5e4b35b71/Last_Ferry_Out_Writeup.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `log_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

Challenge: Last Ferry Out Category: Digital Forensics / OSINT / Steganography / Signal Processing Points: 100 Flag:

## Concept

Reproduce the documented solution for Last Ferry Out — HackCTF Challenge Writeup and recover the flag.

## Objective

Reproduce the documented solution for Last Ferry Out — HackCTF Challenge Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 9/9 snippets parsed; none executed.

## Indicators

- Metadata Extraction
- The Embedded Thumbnail ("The Small Picture")
- GitHub Profiling
- GitHub Profiling (command 2)

## Tools

curl, python, file, binwalk, exiftool, steghide, git

## Phases

### exfiltration: Metadata Extraction

Running exiftool on ghost.jpg revealed two critical anomalies: Decoding the base64 comment string:

```bash
echo -n "bjBydGhzdDRyNw==" | base64 -d
# Output: n0rthst4r7
```

**Expected:** File Modify Date     : 2026:10:25 18:58:30+05:30
Comment              : bjBydGhzdDRyNw==
Thumbnail Offset     : 222
Thumbnail Length     : 40729
Image Size           : 3556x2000
Thumbnail Image      : (Binary data 40729 bytes)

### analysis: The Embedded Thumbnail ("The Small Picture")

The challenge hint states: *"The small picture remembers what the big one forgot."* In digital forensics, when an image is replaced or cropped in basic photo editing software, the main image stream updates, but the embedded EXIF thumbnail often remains untouched. Extracting the thumbnail using exiftool: Inspecting thumb.jpg visually: Instead of the Los Angeles night skyline, the thumbnail shows an outdoor daylight scene with a road sign: Changi Point Ferry Terminal ➔ Geographic Location: Changi

```bash
exiftool -b -ThumbnailImage ghost.jpg > thumb.jpg
```

**Expected:** shows an outdoor daylight scene with a road sign: Changi Point Ferry Terminal ➔ Geographic Location: Changi Point, Singapore (embarkation point for bumboat ferries to Pulau Ubin and Pengerang, Malaysia).

### analysis: GitHub Profiling

Querying the GitHub API for user n0rthst4r7: The user existed with a single public repository: n0rthst4r7/ferry-notes. Querying repository contents: The repository confirmed: Base: Changi Point Steghide / Photo Vault Passphrase: Biscuit

```bash
curl -s https://api.github.com/users/n0rthst4r7
```

**Expected:** backup phrase for the photo vault: Biscuit
(named after the dog. do NOT forget)

### analysis: GitHub Profiling (command 2)

Querying the GitHub API for user n0rthst4r7: The user existed with a single public repository: n0rthst4r7/ferry-notes. Querying repository contents: The repository confirmed: Base: Changi Point Steghide / Photo Vault Passphrase: Biscuit

```bash
curl -s https://api.github.com/repos/n0rthst4r7/ferry-notes/contents
```

**Expected:** backup phrase for the photo vault: Biscuit
(named after the dog. do NOT forget)

### exfiltration: 5. Phase 4: Steganography Extraction

Equipped with the confirmed passphrase Biscuit, steghide was executed against ghost.jpg: Result:

```bash
steghide extract -sf ghost.jpg -p Biscuit
```

**Expected:** wrote extracted data to "voicemail.wav".

### analysis: File Analysis

Perform the documented File Analysis step.

```bash
file voicemail.wav
# RIFF (little-endian) data, WAVE audio, Microsoft PCM, 8 bit, mono 8000 Hz
# Total size: 8044 bytes (44 bytes header + 8000 samples = exactly 1.0 second)
```

### recon: 7. Phase 6: Timeline Reconstruction & Date Identification

To determine the departure date, the git history and GitHub event logs for n0rthst4r7/ferry-notes were inspected. Cloning the repository and fetching unreferenced commits from GitHub event logs: The push payload showed a before SHA of d5e799a14e062a4b09b1804d54eacac5602b119c. Fetching this commit:

```bash
curl -s https://api.github.com/users/n0rthst4r7/events
```

**Expected:** showed a before SHA of d5e799a14e062a4b09b1804d54eacac5602b119c.

### recon: 7. Phase 6: Timeline Reconstruction & Date Identification (command 2)

To determine the departure date, the git history and GitHub event logs for n0rthst4r7/ferry-notes were inspected. Cloning the repository and fetching unreferenced commits from GitHub event logs: The push payload showed a before SHA of d5e799a14e062a4b09b1804d54eacac5602b119c. Fetching this commit:

```bash
git fetch origin d5e799a14e062a4b09b1804d54eacac5602b119c
git log -1 --format=fuller FETCH_HEAD
```

**Expected:** showed a before SHA of d5e799a14e062a4b09b1804d54eacac5602b119c.

### flag_recovery: 8. Flag Construction

Format:  Date: 18-Feb-2024 Time: 23:41

### exploitation: 9. Full Automated Solution Script

Perform the documented 9. Full Automated Solution Script step.

```python
import base64
import json
import subprocess
import urllib.request
import wave
import numpy as np

# Step 1: Extract EXIF comment to get handle
cmd = ["exiftool", "-s3", "-Comment", "ghost.jpg"]
comment = subprocess.check_output(cmd).decode().strip()
handle = base64.b64decode(comment).decode().strip()
print(f"[+] Recovered Handle: {handle}")

# Step 2: Query GitHub for notes repository
api_url = f"https://raw.githubusercontent.com/{handle}/ferry-notes/main/notes.txt"
req = urllib.request.urlopen(api_url)
notes = req.read().decode()
passphrase = None
for line in notes.splitlines():
    if "backup phrase" in line:
        passphrase = line.split(":")[-1].strip()
print(f"[+] Found Passphrase: {passphrase}")

# Step 3: Extract hidden voicemail using steghide
subprocess.run(["steghide", "extract", "-sf", "ghost.jpg", "-p", passphrase, "-f"], check=True)

# Step 4: DTMF Decode on voicemail.wav
with wave.open("voicemail.wav", "rb") as w:
    frames = w.readframes(w.getnframes())
audio = np.frombuffer(frames, dtype=np.uint8).astype(np.float32) - 128.0

low_freqs = [697, 770, 852, 941]
high_freqs = [1209, 1336, 1477, 1633]
dtmf_map = {
    (697, 1209): "1", (697, 1336): "2", (697, 1477): "3", (697, 1633): "A",
    (770, 1209): "4", (770, 1336): "5", (770, 1477): "6", (770, 1633): "B",
    (852, 1209): "7", (852, 1336): "8", (852, 1477): "9", (852, 1633): "C",
    (941, 1209): "*", (941, 1336): "0", (941, 1477): "#", (941, 1633): "D",
}

def goertzel(samples, target_freq, sample_rate=8000):
    k = int(0.5 + (len(samples) * target_freq) / sample_rate)
    omega = (2.0 * np.pi * k) / len(samples)
    coeff = 2.0 * np.cos(omega)
    q1 = q2 = 0.0
    for s in samples:
        q0 = coeff * q1 - q2 + s
        q2 = q1
        q1 = q0
    return q1 * q1 + q2 * q2 - q1 * q2 * coeff

digits = []
segment_len = len(audio) // 4
for i in range(4):
    seg = audio[i * segment_len : (i + 1) * segment_len]
    best_low = max(low_freqs, key=lambda f: goertzel(seg, f))
    best_high = max(high_freqs, key=lambda f: goertzel(seg, f))
    digits.append(dtmf_map[(best_low, best_high)])

time_str = f"{digits[0]}{digits[1]}:{digits[2]}{digits[3]}"
print(f"[+] Decoded Time: {time_str}")

# Step 5: Format Final Flag
date_str = "18-Feb-2024"  # From commit timestamps
flag = f"_{time_str}}}"
print(f"[+] Flag: {flag}")
```

## Source

- Repository: `DHRUV-MULANI/zero-trace-ctf-writeups`
- Path: `Last_Ferry_Out_Writeup.md`
- Commit: `1d1ac62c4855690109197871d1eea9d5e4b35b71`
- URL: https://github.com/DHRUV-MULANI/zero-trace-ctf-writeups/blob/1d1ac62c4855690109197871d1eea9d5e4b35b71/Last_Ferry_Out_Writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
