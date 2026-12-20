# GSC-7 Ground Station — Write-up

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-97D0112AA55AA1F1`
> Repository: ushoxa/HI-Cyber-Con-2026-CTF
> Original path: hardware/Ground Station/Ground Station.md
> Source: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/hardware/Ground%20Station/Ground%20Station.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** HI Cyber Con 2026 CTF
**Difficulty:** 

## Description

We were given access to a fictional GSC-7 industrial controller responsible for satellite ground-station fueling and cooling. The controller refused to pass its safety validation because someone had modified its ladder logic. Our objective was to authenticate as an engineer, identify and correct the unsafe logic, ensure the changes persisted, and successfully complete the controller's validation test. The provided archive contained four main resources: gsc-fw.bin — stripped x86-64 controller firmware. gsc_tech.py — a basic protocol client. GSP_reference.md — protocol specification. README.txt — setup instructions. The challenge used a custom protocol called GSP/1.0, exposed over TLS.

## Concept

We were given access to a fictional GSC-7 industrial controller responsible for satellite ground-station fueling and cooling. The controller refused to pass its safety validation because someone had modified its ladder logic. Our objective was to authenticate as an engineer, identify and correct the unsafe logic, ensure the changes persisted, and successfully complete the controller's validation test. The provided archive contained four main resources: gsc-fw.bin — stripped x86-64 controller firmware. gsc_tech.py — a basic protocol client. GSP_reference.md — protocol specification. README.txt — setup instructions. The challenge used a custom protocol called GSP/1.0, exposed over TLS.

## Objective

Reproduce the documented solution for GSC-7 Ground Station — Write-up and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. Understanding the Protocol
- 3. Reverse Engineering the Firmware
- 3. Reverse Engineering the Firmware (command 2)
- 3. Reverse Engineering the Firmware (command 3)

## Tools

python, strings, file

## Phases

### analysis: 2. Understanding the Protocol

The protocol documentation showed that the controller presents a randomly generated 8-byte nonce whenever a client connects. The initial greeting follows this structure: To authenticate, the client must calculate a response and submit: A correct response produces: The main problem was that the protocol reference did not explain how to calculate this response. Instead, the algorithm was embedded in the firmware.

**Expected:** GSP/1.0 GSC-7 Ground Station Controller
UNIT GS-ALPHA-07
NONCE 
READY
OK greeting
...
AUTH 
...
OK access=engineer

### analysis: 3. Reverse Engineering the Firmware

First, we inspected the binary: The firmware identified itself as version 2.3.1 and printed a diagnostic signature: This signature was useful for checking whether our reconstructed authentication algorithm was correct. Analyzing the binary revealed a custom challenge-response function. The algorithm generates a 16-byte key using a deterministic linear congruential generator. Its initial state and constants are: Each key byte is generated using: The resulting key is interpreted as four little-end

```bash
file gsc-fw.bin
strings gsc-fw.bin
chmod +x gsc-fw.bin
./gsc-fw.bin
```

**Expected:** POST: controller self-check OK
image-sig=de8c1297
...
Seed       = 0x1F2E3D4C
Multiplier = 0x0019660D
Increment  = 0x3C6EF35F
Rounds     = 12
...
Nonce:     4753432d37000123
Response:  de8c1297e603570f
Image sig: de8c1297

### analysis: 3. Reverse Engineering the Firmware (command 2)

First, we inspected the binary: The firmware identified itself as version 2.3.1 and printed a diagnostic signature: This signature was useful for checking whether our reconstructed authentication algorithm was correct. Analyzing the binary revealed a custom challenge-response function. The algorithm generates a 16-byte key using a deterministic linear congruential generator. Its initial state and constants are: Each key byte is generated using: The resulting key is interpreted as four little-end

```python
state = (state * 0x19660D + 0x3C6EF35F) & 0xffffffff
key_byte = ((state >> 17) ^ (i * 0x5B)) & 0xff
```

**Expected:** POST: controller self-check OK
image-sig=de8c1297
...
Seed       = 0x1F2E3D4C
Multiplier = 0x0019660D
Increment  = 0x3C6EF35F
Rounds     = 12
...
Nonce:     4753432d37000123
Response:  de8c1297e603570f
Image sig: de8c1297

### analysis: 3. Reverse Engineering the Firmware (command 3)

First, we inspected the binary: The firmware identified itself as version 2.3.1 and printed a diagnostic signature: This signature was useful for checking whether our reconstructed authentication algorithm was correct. Analyzing the binary revealed a custom challenge-response function. The algorithm generates a 16-byte key using a deterministic linear congruential generator. Its initial state and constants are: Each key byte is generated using: The resulting key is interpreted as four little-end

```python
import struct

MASK = 0xffffffff

def rol(x, n):
    return ((x > (32 - n))) & MASK

def response(nonce):
    state = 0x1F2E3D4C
    key = bytearray()

    for i in range(16):
        state = (
            state * 0x19660D + 0x3C6EF35F
        ) & MASK

        key.append(
            ((state >> 17) ^ (i * 0x5B)) & 0xff
        )

    a, b, c, d = struct.unpack("<4I", key)
    e, f = struct.unpack("<2I", nonce)

    for i in range(12):
        a = rol((a + e) & MASK, 7)
        b = rol(b ^ a, 11)
        c = rol((c + b + f) & MASK, 17)
        d = rol(d ^ c, 19)

        e = (e + d + i * 0x9E3779B9) & MASK
        f = rol(f ^ a, 13)

        a, b, c, d = b, c, d, a

    return struct.pack("<2I", a ^ c, b ^ d)
```

**Expected:** POST: controller self-check OK
image-sig=de8c1297
...
Seed       = 0x1F2E3D4C
Multiplier = 0x0019660D
Increment  = 0x3C6EF35F
Rounds     = 12
...
Nonce:     4753432d37000123
Response:  de8c1297e603570f
Image sig: de8c1297

### analysis: 5. Identifying the Safety Logic Problem

The controller uses ladder-style expressions to operate four main coils: COOLANT_PUMP VENT_VALVE INTERLOCK_OK FUEL_VALVE We inspected the current program using: The reference documentation defined the required safety behavior. Most importantly, fueling was permitted only when both conditions were satisfied: Therefore, the correct fueling interlock was: The AND operator is essential because temperature and pressure must both be within their safe limits. The fuel valve must also depend on the inte

**Expected:** PROG LIST
...
TANK_TEMP <= 45
TANK_PSI  <= 100
...
(TANK_TEMP <= 45) AND (TANK_PSI <= 100)
...
PROG SET INTERLOCK_OK (TANK_TEMP <= 45) AND (TANK_PSI <= 100)

### analysis: 6. Understanding the Integrity Watchdog

Correcting the ladder logic was not enough. The controller had an integrity watchdog that compared the active ladder program against a trusted checksum whenever a test was armed. If the checksums differed, the watchdog restored an older backup of the program and aborted the test. The relevant diagnostic commands were: The BACKUP STATUS command exposed the active checksum, backup checksum, trusted checksum, and whether the watchdog would restore the backup. The important field was: A value of 1 m

**Expected:** BACKUP GET
BACKUP STATUS
WDOG STATUS
...
arm_will_restore=1
...
BACKUP SAVE
...
arm_will_restore=0

### analysis: 7. Running the Validation Test

After correcting the interlock and saving the trusted backup, the final step was: The controller runs a deterministic fueling and cooling simulation. A successful validation requires the cooling system to operate, tank pressure and temperature to remain within the required limits, and fueling to complete without triggering an unsafe condition. The reference specifies that a successful run returns a response containing: Finally, STATUS can be used to inspect the controller's solved state and last

**Expected:** RUNTEST
...
DATA result=SUCCESS ...
DATA flag=<REDACTED_FLAG>

### exploitation: 8. Automated Solver

We combined the entire process into one Python script. The solver: 1. Reconstructs the firmware's challenge-response algorithm. 2. Authenticates using the live session nonce. 3. Reads the ladder program and watchdog configuration. 4. Repairs the fueling interlock. 5. Saves the corrected program as the trusted backup. 6. Verifies that the watchdog will not restore the old program. 7. Executes RUNTEST and searches the response for <REDACTED_FLAG>'s

```bash
python3 gsc_solve.py
```

## Source

- Repository: `ushoxa/HI-Cyber-Con-2026-CTF`
- Path: `hardware/Ground Station/Ground Station.md`
- Commit: `5a244e972dd80965ae1d786de3661c334351a04e`
- URL: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/hardware/Ground%20Station/Ground%20Station.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
