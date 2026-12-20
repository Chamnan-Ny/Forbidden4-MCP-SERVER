# Serial Experimental 00

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AA38B27E6DB6F6DE`
> Repository: EspilonOrg/EspilonCTF-2026-Writeups
> Original path: Hardware/Serial_Experimental_00/README.md
> Source: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/Hardware/Serial_Experimental_00/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** easy

## Description

You gained access to a split UART debug interface from a WIRED-MED prototype. TX (read): tcp/:1111 RX (write): tcp/:2222 Investigate serial diagnostics, recover the maintenance token, then unlock the node. Format: ESPILON{...}

## Concept

Split UART: TX and RX are on separate TCP ports — mirrors real hardware where TX/RX lines are physically separated. You must open both simultaneously. Hex encoding: Raw bytes presented as hex strings are common in serial diagnostic outputs. XOR obfuscation: Fragment B uses a single-byte XOR key; knowing the key is trivial once you have the hint.

## Objective

Reproduce the documented solution for Serial Experimental 00 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 2 — Query the diagnostic commands
- Step 3 — Recover the fragments
- Step 3 — Recover the fragments (command 2)
- Step 3 — Recover the fragments (command 3)

## Tools

netcat, python, strings, git

## Phases

### analysis: Step 2 — Query the diagnostic commands

In the RX terminal: Watch the TX terminal for responses.

**Expected:** diag.uart
diag.eeprom
diag.order

### exploitation: Step 3 — Recover the fragments

Each diagnostic command returns a fragment: Fragment A — from diag.uart: Decode: bytes.fromhex("4c41494e").decode() → LAIN Fragment B — from diag.eeprom: Decode: Fragment C — from diag.order: Decode: bytes.fromhex("3030").decode() → 00

Documented artifact:
frag_a_hex=4c41494e

**Expected:** returns a fragment: Fragment A — from diag.

### exploitation: Step 3 — Recover the fragments (command 2)

Each diagnostic command returns a fragment: Fragment A — from diag.uart: Decode: bytes.fromhex("4c41494e").decode() → LAIN Fragment B — from diag.eeprom: Decode: Fragment C — from diag.order: Decode: bytes.fromhex("3030").decode() → 00

Documented artifact:
frag_b_xor_hex=4056415a525f
xor_key=0x13

**Expected:** returns a fragment: Fragment A — from diag.

### exploitation: Step 3 — Recover the fragments (command 3)

Each diagnostic command returns a fragment: Fragment A — from diag.uart: Decode: bytes.fromhex("4c41494e").decode() → LAIN Fragment B — from diag.eeprom: Decode: Fragment C — from diag.order: Decode: bytes.fromhex("3030").decode() → 00

```python
data = bytes.fromhex("4056415a525f")
key = 0x13
result = bytes(b ^ key for b in data)
print(result.decode())  # SERIAL
```

**Expected:** returns a fragment: Fragment A — from diag.

### analysis: Step 4 — Build the maintenance token

Concatenate in the order specified by diag.order:

Documented artifact:
LAIN + "-" + SERIAL + "-" + 00 = LAIN-SERIAL-00

### analysis: Step 5 — Unlock the node

In the RX terminal: The flag is returned on the TX terminal.

**Expected:** unlock LAIN-SERIAL-00

## Source

- Repository: `EspilonOrg/EspilonCTF-2026-Writeups`
- Path: `Hardware/Serial_Experimental_00/README.md`
- Commit: `23430d6c1e622139d47cd4e4a7b1ec588f711588`
- URL: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/Hardware/Serial_Experimental_00/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
