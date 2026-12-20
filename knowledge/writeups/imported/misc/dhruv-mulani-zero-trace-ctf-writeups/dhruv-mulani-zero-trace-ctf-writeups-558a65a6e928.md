# Ghost in the Pocket — Complete CTF Forensics Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9EAEA27FFAA0D888`
> Repository: DHRUV-MULANI/zero-trace-ctf-writeups
> Original path: Mobile/Ghost_in_the_Pocket_Writeup.md
> Source: https://github.com/DHRUV-MULANI/zero-trace-ctf-writeups/blob/1d1ac62c4855690109197871d1eea9d5e4b35b71/Mobile/Ghost_in_the_Pocket_Writeup.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

During an incident response investigation, a suspect was detained at 2:00 AM, and their Android device was wiped prior to law enforcement seizure. A partial /data acquisition (pixel_dump.tar.gz) was recovered. Through forensic artifact reconstruction, the investigation progressed through four layered defensive measures: 1. Android Gesture Pattern Lock Recovery: Cracking the SHA-1 hash of /data/system/gesture.key to reveal a drawn letter (Z). 2. SQLite Database Freelist Analysis: Carving deleted SMS records from /data/data/com.android.providers.telephony/databases/mmssms.db to uncover the archive password construction rule. 3. EXIF Decoy Identification & Coordinate Calculation: Detecting an intentional spoof in the EXIF thumbnail of IMG_0214.jpg and extracting the true timestamp (0214) and GPS latitude (18.520). 4. Archive Decryption & Spectrogram Steganography: Unpacking an obfuscated 7-

## Concept

Reproduce the documented solution for Ghost in the Pocket — Complete CTF Forensics Writeup and recover the flag.

## Objective

Reproduce the documented solution for Ghost in the Pocket — Complete CTF Forensics Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 4/4 snippets parsed; none executed.

## Indicators

- 2. Initial Reconnaissance & Artifact Inventory
- Hypothesis & Mechanics
- Hash Recovery & Brute-Force
- Roadblock 2: SQLite Querying of `mmssms.db

## Tools

python, strings, file, exiftool

## Phases

### recon: 2. Initial Reconnaissance & Artifact Inventory

Extracting pixel_dump.tar.gz produced the following file hierarchy: The clue given in the prompt served as the investigative compass: “Everything you need is in the dump, but nothing is where it should be, and not everything is telling the truth.”* “I never save what I fear. I only draw it.”*

Documented artifact:
pixel_dump/
├── data/
│   ├── system/
│   │   └── gesture.key (20 bytes)
│   └── data/
│       └── com.android.providers.telephony/
│           └── databases/
│               └── mmssms.db (8,192 bytes)
└── media/
    └── 0/
        ├── DCIM/
        │   └── Camera/
        │       └── IMG_0214.jpg (24,835 bytes)
        └── Android/
            └── .cache/
                ├── .thumbcache.dat (409,649 bytes)
                └── cache_0.tmp ... cache_14.tmp (15 files)

### analysis: Hypothesis & Mechanics

On Android devices prior to File-Based Encryption (FBE), pattern locks were stored in /data/system/gesture.key. The file is exactly 20 bytes long, representing the unsalted SHA-1 hash of the sequential byte array of the connected grid points. The standard 3x3 pattern grid is indexed 0 to 8:

**Expected:** 0 (1)    1 (2)    2 (3)
3 (4)    4 (5)    5 (6)
6 (7)    7 (8)    8 (9)

### exploitation: Hash Recovery & Brute-Force

Reading the raw bytes of gesture.key: Because pattern lengths range from 4 to 9 nodes without repeating points, the entire key space is only 389,112 possibilities. A Python script brute-forced all permutations:

```python
import hashlib, itertools

target = bytes.fromhex('6a062b9b3452e366407181a1bf92ea73e9ed4c48')

for length in range(1, 10):
    for p in itertools.permutations(range(9), length):
        if hashlib.sha1(bytes(p)).digest() == target:
            print("Found (0-indexed):", list(p))
            print("Found (1-indexed):", [x + 1 for x in p])
            break
```

**Expected:** SHA-1 Hash: 6a062b9b3452e366407181a1bf92ea73e9ed4c48

### analysis: Roadblock 2: SQLite Querying of `mmssms.db`

The database mmssms.db was opened to inspect SMS messages. However, analyzing the _id sequence revealed a gap: IDs 1 through 39 were present. ID 40 was missing! IDs 41 through 79 continued normally.

Documented artifact:
SELECT _id, address, date, body FROM sms;

**Expected:** revealed a gap: IDs 1 through 39 were present.

### analysis: Change of Approach: SQLite Freelist Carving

In SQLite, deleting a row marks the corresponding B-tree leaf page cell as free space (freelist) rather than zeroing it out immediately. Running low-level string extraction on the database binary: This successfully extracted the unallocated deleted record: The password construction formula was confirmed: $$\ = \ + \text{"\_"} + \ + \text{"\_"} + \$$

```bash
strings mmssms.db
```

### analysis: Change of Approach: SQLite Freelist Carving (command 2)

In SQLite, deleting a row marks the corresponding B-tree leaf page cell as free space (freelist) rather than zeroing it out immediately. Running low-level string extraction on the database binary: This successfully extracted the unallocated deleted record: The password construction formula was confirmed: $$\ = \ + \text{"\_"} + \ + \text{"\_"} + \$$

Documented artifact:
+919855935680
(Pass = the letter on my lock screen + the time on the photo (HHMM) + where I stood (lat, 3 decimals). Glue with underscores. The thumbnail lies.

### exploitation: 6. Phase 4: Archive Decryption

Assembling the components with underscores: Lock screen letter: Z Photo time: 0214 Latitude (3 decimals): 18.520 Candidate Password:  <REDACTED_SECRET> with 7-Zip: Result: The archive decrypted cleanly, yielding an uncompressed PCM WAVE file: flag.wav.

```bash
7z x -p"Z_0214_18.520" -oextracted_thumbcache .thumbcache.dat
```

### exploitation: 6. Phase 4: Archive Decryption (command 2)

Assembling the components with underscores: Lock screen letter: Z Photo time: 0214 Latitude (3 decimals): 18.520 Candidate Password:  <REDACTED_SECRET> with 7-Zip: Result: The archive decrypted cleanly, yielding an uncompressed PCM WAVE file: flag.wav.

Documented artifact:
Extracting archive: .thumbcache.dat
Everything is Ok
Size: 741,420 bytes
Files: 1 (flag.wav)

### analysis: Generating the Spectrogram

The suspect's statement: *“I never save what I fear. I only draw it.”* confirms that the visual data was drawn in the frequency domain. Using Python, NumPy, SciPy, and Matplotlib:

```python
import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile

sample_rate, data = wavfile.read('flag.wav')
plt.figure(figsize=(24, 8))
plt.specgram(data, Fs=sample_rate, NFFT=1024, noverlap=900, cmap='inferno')
plt.ylim(1500, 7000)
plt.xlim(0, 12)
plt.savefig('spectrogram.png', dpi=300)
```

### analysis: 9. Final Answer

Perform the documented 9. Final Answer step.

Documented artifact:

## Source

- Repository: `DHRUV-MULANI/zero-trace-ctf-writeups`
- Path: `Mobile/Ghost_in_the_Pocket_Writeup.md`
- Commit: `1d1ac62c4855690109197871d1eea9d5e4b35b71`
- URL: https://github.com/DHRUV-MULANI/zero-trace-ctf-writeups/blob/1d1ac62c4855690109197871d1eea9d5e4b35b71/Mobile/Ghost_in_the_Pocket_Writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
