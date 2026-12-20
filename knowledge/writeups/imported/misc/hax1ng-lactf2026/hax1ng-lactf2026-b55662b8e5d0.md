# Error Correction - LA CTF 2025 Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-25DBB6BC3D71740E`
> Repository: hax1ng/LACTF2026
> Original path: misc/error_correction/README.md
> Source: https://github.com/hax1ng/LACTF2026/blob/53a87adf323c6e03326965f13b4286ea2867df82/misc/error_correction/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** LACTF 2026
**Difficulty:** 

## Description

We're given two files: chall.png - A scrambled image chall.py - The Python script that created it Looking at chall.py: So basically: 1. A QR code was generated containing the flag 2. It was split into a 5x5 grid of chunks (25 pieces total) 3. Those chunks were randomly shuffled 4. We need to unscramble it to read the flag

## Concept

The QR code is Version 7 (45x45 modules) with Error Correction Level L. When split into a 5x5 grid, each chunk is 9x9 modules. Opening chall.png, we see what looks like QR code gibberish - recognizable patterns but all jumbled up:

## Objective

Reproduce the documented solution for Error Correction - LA CTF 2025 Writeup and recover the flag.

## Prerequisites

- Python with numpy, PIL, scipy segno - QR code generation pyzbar - QR code decoding scipy.optimize.linear_sum_assignment - Hungarian algorithm

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The Challenge
- The Solution
- The Solution (command 2)

## Tools

python, z3

## Phases

### analysis: The Challenge

We're given two files: chall.png - A scrambled image chall.py - The Python script that created it Looking at chall.py: So basically: 1. A QR code was generated containing the flag 2. It was split into a 5x5 grid of chunks (25 pieces total) 3. Those chunks were randomly shuffled 4. We need to unscramble it to read the flag

```python
import segno
from PIL import Image
import numpy as np
import random

flag = "<REDACTED_FLAG>"
qr = segno.make(flag, mode='byte', error='L', boost_error=False, version=7)
qr.save("temp.txt", border=0)
# ... splits QR into 25 chunks and shuffles them
random.shuffle(chunks)
# ... reassembles into scrambled image
```

### exploitation: The Solution

When I ran this and tried to decode the result: IT WORKED!

```python
from scipy.optimize import linear_sum_assignment

# Generate a reference QR with a guessed flag
flag_guess = "<REDACTED_FLAG>"  # Just needs similar length
gen_chunks = generate_qr_chunks(flag_guess)

# Build similarity matrix
sim_matrix = np.zeros((25, 25))
for i, gen_chunk in enumerate(gen_chunks):
    for j, challenge_chunk in enumerate(challenge_chunks):
        sim_matrix[i, j] = np.sum(gen_chunk == challenge_chunk)

# Hungarian algorithm finds optimal assignment
row_ind, col_ind = linear_sum_assignment(-sim_matrix)

# Build QR with this mapping
for gen_pos in range(25):
    challenge_chunk_idx = col_ind[gen_pos]
    # Place challenge_chunk_idx at position gen_pos
```

### exploitation: The Solution (command 2)

When I ran this and tried to decode the result: IT WORKED!

Documented artifact:
FLAG: <REDACTED_FLAG>

## Failed Approaches / Negative Results

- Finder patterns - Those big squares in three corners
- Timing patterns - Alternating black/white lines
- Alignment patterns - Smaller squares for positioning
- Found the 3 finder pattern chunks (positions 0, 4, 20 in the grid)
- Found the timing pattern chunks
- Found the alignment pattern chunks

## Lessons Learned

- Read the challenge name carefully - "Error correction" was literally the hint 2.
- Don't overthink it - I spent hours on perfect reconstruction when "good enough" was...
- QR error correction is surprisingly robust - It's designed to work with damaged codes, and that includes our imperfect reconstruction 4.
- Hungarian algorithm is underrated - When you need optimal assignments, it's your friend

## Source

- Repository: `hax1ng/LACTF2026`
- Path: `misc/error_correction/README.md`
- Commit: `53a87adf323c6e03326965f13b4286ea2867df82`
- URL: https://github.com/hax1ng/LACTF2026/blob/53a87adf323c6e03326965f13b4286ea2867df82/misc/error_correction/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
