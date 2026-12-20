# Sensory Box

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B34494A2D750E400`
> Repository: ygormendesx/Writeups-CTF2026
> Original path: GlacierCTF/MISC/Sensory-Box.md
> Source: https://github.com/ygormendesx/Writeups-CTF2026/blob/609209c88ca1ea9d714d3062e4ea802796e338b8/GlacierCTF/MISC/Sensory-Box.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** GlacierCTF
**Difficulty:** 

## Description

The challenge presents six isolated shell interactions and a final integrity check. Secret prize data is stored outside the individual boxes, while each box contains a dice.txt file that must remain unchanged. A normal run ends with a bundle message; altering a protected dice file instead triggers a theft warning. My goal was to recover the hidden prize without directly printing it through the interactive shell. I found that commands executed inside a box could make the final integrity check depend on a chosen property of the secret. The two possible responses gave me a one-bit information oracle. The recovery chain is:

## Concept

The challenge presents six isolated shell interactions and a final integrity check. Secret prize data is stored outside the individual boxes, while each box contains a dice.txt file that must remain unchanged. A normal run ends with a bundle message; altering a protected dice file instead triggers a theft warning. My goal was to recover the hidden prize without directly printing it through the interactive shell. I found that commands executed inside a box could make the final integrity check depend on a chosen property of the secret. The two possible responses gave me a one-bit information oracle. The recovery chain is:

## Objective

Reproduce the documented solution for Sensory Box and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge behavior and attack surface
- Turning the integrity check into a bit oracle
- Turning the integrity check into a bit oracle (command 2)
- Turning the integrity check into a bit oracle (command 3)

## Tools

python, strings, file

## Phases

### exploitation: Challenge behavior and attack surface

I examined the extracted challenge files in a local directory, represented here as ./handout/. The handout is not included in this repository. The challenge uses six secret files with the following naming pattern: Each round provides a short-lived shell in a box. The corresponding integrity-controlled file is dice.txt (for example, /boxes/box_01/dice.txt). The challenge subsequently checks whether the dice files were modified. Two observable outcomes matter: These strings are not themselves the

**Expected:** /tmp/prize_slices/prize_01.txt
...
/tmp/prize_slices/prize_06.txt
...
Hey, thief, give me my dice back!   # integrity check failed
Here is the bundle                  # integrity check passed

### analysis: Turning the integrity check into a bit oracle

I realized I could evaluate a predicate on a secret file and modify dice.txt only when the predicate was true. That turned the final integrity check into a yes/no signal without printing the secret directly. I tested the following predicate for bit 0 of byte 0 in the first slice: If the selected bit is 1, the command changes dice.txt, and the final integrity check produces the theft warning. If the bit is 0, the dice file is left untouched, and the normal bundle response is observed. The general

```bash
if python3 -c 'from pathlib import Path;import sys;d=Path("/tmp/prize_slices/prize_01.txt").read_bytes();sys.exit(0 if len(d)>0 and (d[0]&1) else 1)'; then printf F0RK3 >> dice.txt; fi
exit
```

**Expected:** reveal one chosen bit.

### analysis: Turning the integrity check into a bit oracle (command 2)

I realized I could evaluate a predicate on a secret file and modify dice.txt only when the predicate was true. That turned the final integrity check into a yes/no signal without printing the secret directly. I tested the following predicate for bit 0 of byte 0 in the first slice: If the selected bit is 1, the command changes dice.txt, and the final integrity check produces the theft warning. If the bit is 0, the dice file is left untouched, and the normal bundle response is observed. The general

```python
bit = (secret_slice[byte_index] >> bit_index) & 1
```

**Expected:** reveal one chosen bit.

### analysis: Turning the integrity check into a bit oracle (command 3)

I realized I could evaluate a predicate on a secret file and modify dice.txt only when the predicate was true. That turned the final integrity check into a yes/no signal without printing the secret directly. I tested the following predicate for bit 0 of byte 0 in the first slice: If the selected bit is 1, the command changes dice.txt, and the final integrity check produces the theft warning. If the bit is 0, the dice file is left untouched, and the normal bundle response is observed. The general

```python
if bit == 1:
    modify_dice_file()
else:
    leave_dice_file_unchanged()
```

**Expected:** reveal one chosen bit.

### analysis: Remote interaction and proof of work

I connected to the challenge service at: Each connection required a Google kCTF-style proof of work. I used Google's kCTF proof-of-work helper, kctf_pow.py. For reproduction, place kctf_pow.py beside exploit.py (referenced as ./kctf_pow.py). I used a remote wrapper to solve the proof of work, enter the six-round interaction, submit the conditional mutation in the selected round, and interpret the final integrity response. I exited all other rounds without altering their protected dice files. I c

**Expected:** challs.glacierctf.com:13377

### exploitation: Recovering the six slices

I first determined the length of each secret slice and then queried the individual bits. The recovered lengths and bytes were: Because each byte requires eight independent bit observations, the complete flag consists of 320 recoverable bits. I reused the first byte recovered in my initial test instead of querying it again. I ran a resumable extractor with four concurrent workers and up to 64 new remote connections per batch, saving progress to: One query timed out at S02 B03 BIT4. I left that bi

**Expected:** checkpoint.json

### exploitation: Complete exploit

The following is a consolidated, single-file version of the extraction workflow. I combined the remote extractor with the socket and proof-of-work interface, so the published solution has one entry point instead of separate internal development scripts. The extraction logic, six-round interaction, concurrency limits, and checkpoint behavior are preserved. The socket/PoW compatibility functions were reconstructed for publication; this consolidated version has not been rerun against the live servi

```bash
python3 -u exploit.py
```

**Expected:** #!/usr/bin/env python3
import concurrent.futures as cf
import json
import re
import shlex
import socket
import threading
import time
import select
import subprocess
import weakref
from pathlib import Path

BASE = Path(__file__).resolve().parent
PILOT = BASE / "pilot_report.json"
STATE = BASE / "checkpoint.json"
REPORT = BASE / "recovery_report.json"
OUTPUT = BASE / "recovered_flag.txt"

HOST = "challs.glacierctf.com"
PORT = 13377
WORKERS = 4
MAX_CONNECTIONS = 64
MAX_SLICE_BYTES = 64
POW_LIMIT = 2

PRINT_LOCK = threading.Lock()

SOLVER = BASE / "kctf_pow.py"
_BUFFERS = weakref.WeakKeyDictionary()

def receive(sock, expected, timeout):
    """Read until any expected marker; preserve trailing bytes per socket."""
    markers = expected if isinstance(expected, (list, tuple)) else [expected]
    if not markers:
        raise ValueError("At least one expected marker is required")
    markers = [m if isinstance(m, bytes) else m.encode() for m in markers]
    buffered = _BUFFERS.setdefault(so
...
[BITS] 320 / 320
[SLICE 01] b'<REDACTED_FLAG>'

### flag_recovery: Flag

I reconstructed the 40-byte flag from the 320 observed bits and submitted it successfully.

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `ygormendesx/Writeups-CTF2026`
- Path: `GlacierCTF/MISC/Sensory-Box.md`
- Commit: `609209c88ca1ea9d714d3062e4ea802796e338b8`
- URL: https://github.com/ygormendesx/Writeups-CTF2026/blob/609209c88ca1ea9d714d3062e4ea802796e338b8/GlacierCTF/MISC/Sensory-Box.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
