# writeups

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-27E94FB60239DB71`
> Repository: umair-aziz025/CTF_WRITEUPS
> Original path: Ramadan CTF 2026/writeups/immobilzed_writeup.md
> Source: https://github.com/umair-aziz025/CTF_WRITEUPS/blob/6146a7dc24011d0b95b3d937eafbe2cd343c24d8/Ramadan%20CTF%202026/writeups/immobilzed_writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Ramadan CTF 2026
**Difficulty:** medium

## Description

Immobilzed Something doesn't fit. We are provided with a single file: can_capture.log. This appears to be a standard candump log file from a Linux SocketCAN interface.

## Concept

Immobilzed Something doesn't fit. We are provided with a single file: can_capture.log. This appears to be a standard candump log file from a Linux SocketCAN interface.

## Objective

Reproduce the documented solution for writeups and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Log Inspection
- 1. Log Inspection (command 2)
- 4. Solve Script

## Tools

python, strings, file

## Phases

### analysis: 1. Log Inspection

Opening can_capture.log, we see standard CAN traffic patterns. Frequently appearing IDs include 7DF and 7E8 (standard OBD-II diagnostic request/response pairs) and high-frequency data IDs like 130, 1A0, 309. However, scanning for less frequent IDs or those with varying payloads often reveals hidden data in simple CTFs. We filtered the log by ID. Most IDs appeared 25+ times. However, ID 5EC appeared only 4 times. In automotive networks, 0x5EC is sometimes associated with immobilizer or security e

```bash
# Count occurrences of each ID
cat can_capture.log | awk '{print $3}' | cut -d# -f1 | sort | uniq -c
```

**Expected:** we see standard CAN traffic patterns.

### analysis: 1. Log Inspection (command 2)

Opening can_capture.log, we see standard CAN traffic patterns. Frequently appearing IDs include 7DF and 7E8 (standard OBD-II diagnostic request/response pairs) and high-frequency data IDs like 130, 1A0, 309. However, scanning for less frequent IDs or those with varying payloads often reveals hidden data in simple CTFs. We filtered the log by ID. Most IDs appeared 25+ times. However, ID 5EC appeared only 4 times. In automotive networks, 0x5EC is sometimes associated with immobilizer or security e

Documented artifact:
(1710000000.654272) vcan0 5EC#00081D241A57535C
(1710000001.440098) vcan0 5EC#01AC93C5C4959192
(1710000002.136490) vcan0 5EC#027C25227F2F2B7F
(1710000003.029090) vcan0 5EC#03A5A0F1F0E89697

**Expected:** we see standard CAN traffic patterns.

### exploitation: 4. Solve Script

Perform the documented 4. Solve Script step.

```python
def solve():
    # Extracted payloads (excluding the first byte counter)
    frames = [
        bytes.fromhex("081D241A57535C"),
        bytes.fromhex("AC93C5C4959192"),
        bytes.fromhex("7C25227F2F2B7F"),
        bytes.fromhex("A5A0F1F0E89697")
    ]
    
    # Determined Start Keys for each frame
    # F0: Matches 'VBD{'
    # F1, F2: Brute-forced for Hex characters
    # F3: Back-calculated from closing brace '}' and null bytes
    keys = [0x5E, 0x9F, 0x45, 0x91]
    
    flag = ""
    
    for i, frame in enumerate(frames):
        start_key = keys[i]
        decoded_chunk = ""
        for j, byte in enumerate(frame):
            # Sequential Key Logic: Key[j] = Start_Key + j
            current_key = (start_key + j) % 256
            
            val = byte ^ current_key
            if val != 0: # Ignore null padding
                decoded_chunk += chr(val)
        
        flag += decoded_chunk
        print(f"Frame {i}: {decoded_chunk}")

    print(f"\nFlag: {flag}")

if __name__ == "__main__":
    solve()
```

## Source

- Repository: `umair-aziz025/CTF_WRITEUPS`
- Path: `Ramadan CTF 2026/writeups/immobilzed_writeup.md`
- Commit: `6146a7dc24011d0b95b3d937eafbe2cd343c24d8`
- URL: https://github.com/umair-aziz025/CTF_WRITEUPS/blob/6146a7dc24011d0b95b3d937eafbe2cd343c24d8/Ramadan%20CTF%202026/writeups/immobilzed_writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
