# Let's All Hate UART

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-88DC36CB71973AE5`
> Repository: EspilonOrg/EspilonCTF-2026-Writeups
> Original path: IoT/Lets_All_Hate_UART/README.md
> Source: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/IoT/Lets_All_Hate_UART/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** medium

## Description

Chapter 1 — Peripheral Access In the basement of Sainte-Mika Clinic, you have gained physical access to a WIRED-MED therapy module. You have identified the UART pads on the PCB. Connect and explore this embedded device — it hides far more than it shows. "Let's all love Lain... but let's all hate UART debug interfaces left open in production."* TX (read): nc CHALLENGE_HOST 1111 RX (write): nc CHALLENGE_HOST 2222

## Concept

Chapter 1 — Peripheral Access In the basement of Sainte-Mika Clinic, you have gained physical access to a WIRED-MED therapy module. You have identified the UART pads on the PCB. Connect and explore this embedded device — it hides far more than it shows. "Let's all love Lain... but let's all hate UART debug interfaces left open in production."* TX (read): nc CHALLENGE_HOST 1111 RX (write): nc CHALLENGE_HOST 2222

## Objective

Reproduce the documented solution for Let's All Hate UART and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1 — Connect
- Step 2 — Discover hidden commands
- Step 3 — Extract the debug token from RAM
- Step 4 — Authenticate as debug user

## Tools

netcat, python, git

## Phases

### analysis: Step 1 — Connect

Read the ESP32 boot sequence on TX carefully — it contains hints.

```bash
# Terminal 1 — TX (read output)
nc  1111

# Terminal 2 — RX (send commands)
nc  2222
```

### recon: Step 2 — Discover hidden commands

Only basic commands shown. But sending ? or help -a reveals hidden ones: The info command also hints: Debug interface: ENABLED (restricted)

**Expected:** help
...
?
>> Extended commands:  debug, mem, nvs, flash

### exfiltration: Step 3 — Extract the debug token from RAM

The public DRAM range 0x3FFB0000–0x3FFB1000 is readable without authentication: Output: The ASCII at offsets 0x810–0x830 is base64: dGgzcmFweV9tMGR1bGU9

```python
import base64
base64.b64decode("dGgzcmFweV9tMGR1bGU9")
# b'th3rapy_m0dule='
```

**Expected:** mem read 0x3FFB0800 48
...
3FFB0800: 57 49 52 45 44 2D 4D 45  44 00 00 00 00 00 00 00  |WIRED-MED.......|
3FFB0810: 64 47 68 33 63 6D 46 77  65 56 39 74 4D 47 52 31  |dGgzcmFweV9tMGR1|
3FFB0820: 62 47 55 39 00 00 00 00  00 00 00 00 00 00 00 00  |bGU9............|

### analysis: Step 4 — Authenticate as debug user

Response: DEBUG MODE ENABLED. Extended commands unlocked.

**Expected:** debug auth th3rapy_m0dule=

### flag_recovery: Step 5 — Read the NVS flag

List NVS entries: Entry crypto_flag appears (blob, 34 bytes). Read it: Returns a hexdump of the XOR-encrypted flag blob.

**Expected:** nvs list
...
nvs read crypto_flag

### exploitation: Step 6 — Decrypt with XOR key WIRED

The key is WIRED (5 bytes). Hint: the flag starts with ESPILON{ — XOR the first 5 bytes of the ciphertext with ESPIO to confirm the key is WIRED.

```python
encrypted = bytes.fromhex("...")  # hex from nvs read
key = b"WIRED"
flag = bytes(b ^ key[i % len(key)] for i, b in enumerate(encrypted))
print(flag.decode())
# <REDACTED_FLAG>
```

## Source

- Repository: `EspilonOrg/EspilonCTF-2026-Writeups`
- Path: `IoT/Lets_All_Hate_UART/README.md`
- Commit: `23430d6c1e622139d47cd4e4a7b1ec588f711588`
- URL: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/IoT/Lets_All_Hate_UART/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
