# Solver

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5F42106445C441C4`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: gamepwn/The Salt Crown/htb/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/gamepwn/The%20Salt%20Crown/htb/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** 

## Description

Undoes the custom UPX fork's cosmetic changes so plain upx -d unpacks the DLL: renames the sections .slt0/1/2 → UPX0/1/2 and the packer magic SCN! → UPX! (the compression is untouched NRV2E, so the result is byte-for-byte a stock-UPX file). Pure standard library. The --unpack step needs stock UPX 5.2.0 on PATH (or --upx ). Produces the 430,080-byte unpacked DLL that §4's submit_event reverse and solve.py both work on.

## Concept

Undoes the custom UPX fork's cosmetic changes so plain upx -d unpacks the DLL: renames the sections .slt0/1/2 → UPX0/1/2 and the packer magic SCN! → UPX! (the compression is untouched NRV2E, so the result is byte-for-byte a stock-UPX file). Pure standard library. The --unpack step needs stock UPX 5.2.0 on PATH (or --upx ). Produces the 430,080-byte unpacked DLL that §4's submit_event reverse and solve.py both work on.

## Objective

Reproduce the documented solution for Solver and recover the flag.

## Prerequisites

- Install: pip install cryptography pefile; pip install pefile capstone cryptography pillow # deps

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- unpatch_upx.py` — restore the DLL to stock UPX
- recover_pck.py` — recover the hidden game code from the exe
- recover_pck.py` — recover the hidden game code from the exe (command 2)
- solve.py` — automated, offline

## Tools

python, file

## Phases

### analysis: `unpatch_upx.py` — restore the DLL to stock UPX

Undoes the custom UPX fork's cosmetic changes so plain upx -d unpacks the DLL: renames the sections .slt0/1/2 → UPX0/1/2 and the packer magic SCN! → UPX! (the compression is untouched NRV2E, so the result is byte-for-byte a stock-UPX file). Pure standard library. The --unpack step needs stock UPX 5.2.0 on PATH (or --upx ). Produces the 430,080-byte unpacked DLL that §4's submit_event reverse and solve.py both work on.

```bash
python unpatch_upx.py challenge_core.windows.template_release.x86_64.dll --unpack -o core.unpacked.dll
# or, fix only (then run upx -d yourself):
python unpatch_upx.py challenge_core.windows.template_release.x86_64.dll -o stock.dll
```

**Expected:** the result is byte-for-byte a stock-UPX file).

### exploitation: `recover_pck.py` — recover the hidden game code from the exe

Recovers the resource pack from The Salt Crown.exe alone (no secrets, no manifest). It reads the SCX1 trailer, recovers the 32-byte script_encryption_key by scanning .data against a deterministic GDPC/MD5 oracle, peels the outer AES-256-CTR layer, decrypts the inner Godot v4 (AES-256-CFB) pack, and writes every file: Then decompile the compiled scripts with GDRE Tools (this build's bytecode is ebc36a7): The recovered scripts/game/challenge_state.gd is the map: the submit_event interface, the win

```bash
pip install cryptography pefile
python recover_pck.py "The Salt Crown.exe" --out pck_files      # scans + recovers the key
python recover_pck.py "The Salt Crown.exe" --key  --out pck_files
```

### exploitation: `recover_pck.py` — recover the hidden game code from the exe (command 2)

Recovers the resource pack from The Salt Crown.exe alone (no secrets, no manifest). It reads the SCX1 trailer, recovers the 32-byte script_encryption_key by scanning .data against a deterministic GDPC/MD5 oracle, peels the outer AES-256-CTR layer, decrypts the inner Godot v4 (AES-256-CFB) pack, and writes every file: Then decompile the compiled scripts with GDRE Tools (this build's bytecode is ebc36a7): The recovered scripts/game/challenge_state.gd is the map: the submit_event interface, the win

```bash
gdre_tools.exe --headless --bytecode=ebc36a7 --decompile="pck_files/scripts/**/*.gdc"
```

### exploitation: `solve.py` — automated, offline

Reproduces the flag from the shipped DLL alone (no game, no debugger, no gameplay): un-patches the custom UPX fork and unpacks the DLL, recovers submit_event's six event opcodes, rebuilds the reward root secret by XOR-ing the three native shares, locates the per-build salt/nonce/ciphertext, derives the transcript-bound HKDF key, decrypts the 1,024 AES-256-GCM blocks and runs the drawing VM. It writes flag.png — open it to read the flag. Expected output ends with draw-VM executed : 532 draws, 58

```bash
pip install pefile capstone cryptography pillow      # deps
# needs stock UPX 5.2.0 on PATH (or pass --upx )

python solve.py                    # auto-unzips ../release/*.zip
python solve.py path/to/challenge_core.windows.template_release.x86_64.dll
python solve.py --unpacked already_unpacked.dll
```

**Expected:** output ends with draw-VM executed : 532 draws, 58 pauses and a rendered flag.

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `gamepwn/The Salt Crown/htb/README.md`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/gamepwn/The%20Salt%20Crown/htb/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
