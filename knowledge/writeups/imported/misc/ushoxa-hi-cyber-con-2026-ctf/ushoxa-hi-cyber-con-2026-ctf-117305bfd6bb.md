# Ghost Bus

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2B268DF653DF5705`
> Repository: ushoxa/HI-Cyber-Con-2026-CTF
> Original path: hardware/GhostBus/GhostBus.md
> Source: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/hardware/GhostBus/GhostBus.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** HI Cyber Con 2026 CTF
**Difficulty:** 

## Description

diagram.png gives the frame format AA 55 | LEN | CMD | PAYLOAD | CRC16-LE (CRC16-Modbus over LEN|CMD|PAYLOAD). It also gives the flash map: the sealed region is at 0x6A000 (48 bytes) and board metadata is at 0x7F000. In capture.csv:

## Concept

diagram.png gives the frame format AA 55 | LEN | CMD | PAYLOAD | CRC16-LE (CRC16-Modbus over LEN|CMD|PAYLOAD). It also gives the flash map: the sealed region is at 0x6A000 (48 bytes) and board metadata is at 0x7F000. In capture.csv:

## Objective

Reproduce the documented solution for Ghost Bus and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. The hidden read (UART capture)
- 3. Open the sealed region

## Tools

openssl, radare2

## Phases

### analysis: 1. The hidden read (UART capture)

diagram.png gives the frame format AA 55 | LEN | CMD | PAYLOAD | CRC16-LE (CRC16-Modbus over LEN|CMD|PAYLOAD). It also gives the flash map: the sealed region is at 0x6A000 (48 bytes) and board metadata is at 0x7F000. In capture.csv:

Documented artifact:
nonce = 9e3b7a44 c1d05f82 a6e1b490 7cd3f5a2

### analysis: 3. Open the sealed region

The one trap is the per-word byte swap: decrypting the raw flash bytes gives garbage (the solver shows both).

Documented artifact:
key = SHA256(secret ‖ nonce)[:16] = 664ecd32a0a21d02a90afb1efb6919b1
iv  = nonce
ct  = flash[0x6A000:0x6A030] with each 4-byte word reversed
AES-128-CBC-decrypt → <REDACTED_FLAG> + 07×7

**Expected:** shows both).

## Source

- Repository: `ushoxa/HI-Cyber-Con-2026-CTF`
- Path: `hardware/GhostBus/GhostBus.md`
- Commit: `5a244e972dd80965ae1d786de3661c334351a04e`
- URL: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/hardware/GhostBus/GhostBus.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
