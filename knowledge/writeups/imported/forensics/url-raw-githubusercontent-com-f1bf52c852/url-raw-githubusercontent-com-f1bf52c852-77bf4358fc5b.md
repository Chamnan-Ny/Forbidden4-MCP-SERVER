# Audio Notes — Detailed Forensics Write-up

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BEF9F7C616B590C7`
> Repository: url/raw-githubusercontent-com-f1bf52c852
> Original path: https://raw.githubusercontent.com/umair-aziz025/CTF_WRITEUPS/main/Zero%20Trace%20CTF%202026/Forensics/Audio_Notes_Writeup.md
> Source: https://raw.githubusercontent.com/umair-aziz025/CTF_WRITEUPS/main/Zero%20Trace%20CTF%202026/Forensics/Audio_Notes_Writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

1. Clear Hint: "recording with some tags attached. Read them" explicitly indicated audio metadata. 2. Standard Container Format: RIFF WAVE LIST-INFO ICMT tag standard format. 3. Plaintext Storage: Payload stored as unencrypted ASCII string inside the comment subchunk.

## Concept

Inspecting recording.wav binary headers: File Signature: RIFF (Bytes 0..3: 52 49 46 46) Format: WAVE (Bytes 8..11: 57 41 56 45) Audio Chunk: fmt chunk followed by raw PCM audio sample data chunk. Metadata Chunk: LIST chunk appended after audio samples at offset 32,044.

## Objective

Reproduce the documented solution for Audio Notes — Detailed Forensics Write-up and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The Resource Interchange File Format (RIFF) specification defines an INFO list chunk containing standardized four-character subchunk identifiers:
- INAM: Track Title
- IART: Artist / Performer
- ICRD: Creation Date
- ICMT: General Comments / Notes
- In recording.wav, the author embedded the flag inside the ICMT comment subchunk:
- $$\<REDACTED_FLAG> = \texttt{"INFO"} + \texttt{"ICMT"} + \<REDACTED_FLAG> + \texttt{"PCT\{w4v\_t4gs\_t3ll\_st0r13s\}"}$$
- Because audio playback software processes only the fmt and data chunks for playback, metadata tags remain invisible during normal audio listening but are easily read by inspecting

## Tools

python, file, exiftool

## Phases

### analysis: 1. Result and overall approach

The recovered flag is: The challenge provides a WAV audio file named recording.wav (32,090 bytes). The description hint "A recording with some tags attached. Read them." points directly to Audio Metadata Tags. In multimedia container formats such as WAV (RIFF format), metadata tags (Title, Artist, Comment, Software) are stored inside optional metadata chunks appended to the binary stream. The investigation workflow follows a logical sequence: 1. Inspect recording.wav container chunks using binar

**Expected:** <REDACTED_FLAG>

### analysis: Hex Breakdown of Metadata Chunk (`0x7D2C` / offset 32,044):

Next step: formulate the RIFF metadata chunk specification.

**Expected:** Offset    Hex Bytes                                          ASCII Equivalent
00032044  4c 49 53 54 26 00 00 00 49 4e 46 4f 49 43 4d 54  LIST&...INFOICMT
00032060  1a 00 00 00 50 43 54 7b 77 34 76 5f 74 34 67 73  ....PCT{w4v_t4gs
00032076  5f 74 33 6c 6c 5f 73 74 30 72 31 33 73 7d        _t3ll_st0r13s}

### exploitation: 5. Complete Python Solver Script

Below is the complete standalone Python 3 script (audio_notes_solve.py): Next step: verify solver output.

```python
#!/usr/bin/env python3
"""
Audio Notes Solver
Challenge: "A recording with some tags attached. Read them."

Vulnerability / Analysis:
1. `recording.wav` is a WAV audio file containing RIFF LIST-INFO metadata at the end of the file (offset 32,044).
2. The description hint ("tags attached. Read them.") points to metadata tags (such as ID3 or RIFF INFO tags).
3. Parsing the `ICMT` (Comments) metadata subchunk inside the RIFF `LIST` chunk reveals the flag string:
   <REDACTED_FLAG>
"""

import os
import re

def solve():
    base_dir = os.path.dirname(__file__)
    wav_path = os.path.join(base_dir, "recording.wav")

    if not os.path.exists(wav_path):
        print(f"[-] Input file not found: {wav_path}")
        return None

    with open(wav_path, "rb") as f:
        data = f.read()

    print(f"[*] Loaded {wav_path} ({len(data)} bytes)")

    # Locate RIFF LIST INFO chunk
    list_offset = data.find(b"LIST")
    if list_offset != -1:
        print(f"[+] Found RIFF LIST metadata chunk at byte offset {list_offset}")
        list_chunk = data[list_offset:]
        print(f"    Raw LIST chunk header: {list_chunk[:16]}")

    # Extract flag matching PCT{...}
    match = re.search(rb"PCT\{[^\}]+\}", data)
    if match:
        flag = match.group(0).decode("ascii")
        print(f"\n==========================================")
        print(f"  FLAG: {flag}")
        print(f"==========================================")
        return flag
    else:
        print("[-] Flag format PCT{...} not found in metadata tags.")
        return None

if __name__ == "__main__":
    solve()
```

**Expected:** output.

### analysis: 6. Execution and Verification

Running the script:

```bash
python audio_notes_solve.py
```

### analysis: Execution Output:

Next step: review common mistakes when analyzing audio metadata.

**Expected:** [*] Loaded 1. ctf/TODAY\recording.wav (32090 bytes)
[+] Found RIFF LIST metadata chunk at byte offset 32044
    Raw LIST chunk header: b'LIST&\x00\x00\x00INFOICMT'

==========================================
  FLAG: <REDACTED_FLAG>
==========================================

## Source

- Repository: `url/raw-githubusercontent-com-f1bf52c852`
- Path: `https://raw.githubusercontent.com/umair-aziz025/CTF_WRITEUPS/main/Zero%20Trace%20CTF%202026/Forensics/Audio_Notes_Writeup.md`
- Commit: ``
- URL: https://raw.githubusercontent.com/umair-aziz025/CTF_WRITEUPS/main/Zero%20Trace%20CTF%202026/Forensics/Audio_Notes_Writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
