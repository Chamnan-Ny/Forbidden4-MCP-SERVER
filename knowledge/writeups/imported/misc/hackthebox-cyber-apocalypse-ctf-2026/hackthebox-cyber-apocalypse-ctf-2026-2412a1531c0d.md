# htb

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-07D1B5E6FF38E074`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: mobile/Overstrike/htb/solve.py
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/mobile/Overstrike/htb/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `networking`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** 

## Description

Reference solver for "Overstrike".

What a player extracts from the exported .NET assembly (Overstrike.dll,
pulled out of the APK and opened in dnSpy / ILSpy):

  * TrueSeal    = 0xD9A1BB0CABB52586   (the constant the vow-stones compare against)
  * Mix()       = the splitmix64 finalizer  (worldSeal = Mix(carriedMark))
  * SealedRecord  = the encrypted byte blob in GameState
  * KDF         = key = SHA256( carriedMark as 8 little-endian bytes )
                 keystream = SHA256(key || counter_LE) blocks, XORed with blob

The vow-stones bridge the fire-rift only when Mix(carriedMark) == TrueSeal, and the
flag only decrypts when carriedMark is the exact preimage. So the win is to
forge carriedMark = Mix^-1(TrueSeal). No amount of in-game mark pickups
reaches it; you must invert the mix.

Two ways to finish:
  (A) Live cheat on the phone: memory-edit `carriedMark` (a Qword) to the
      v

## Concept

Reference solver for "Overstrike".

What a player extracts from the exported .NET assembly (Overstrike.dll,
pulled out of the APK and opened in dnSpy / ILSpy):

  * TrueSeal    = 0xD9A1BB0CABB52586   (the constant the vow-stones compare against)
  * Mix()       = the splitmix64 finalizer  (worldSeal = Mix(carriedMark))
  * SealedRecord  = the encrypted byte blob in GameState
  * KDF         = key = SHA256( carriedMark as 8 little-endian bytes )
                 keystream = SHA256(key || counter_LE) blocks, XORed with blob

The vow-stones bridge the fire-rift only when Mix(carriedMark) == TrueSeal, and the
flag only decrypts when carriedMark is the exact preimage. So the win is to
forge carriedMark = Mix^-1(TrueSeal). No amount of in-game mark pickups
reaches it; you must invert the mix.

Two ways to finish:
  (A) Live cheat on the phone: memory-edit `carriedMark` (a Qword) to the
      v

## Objective

Use the documented htb script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- htb
- miscellaneous
- Python

## Tools

python

## Phases

### analysis: Review the documented script

Reference solver for "Overstrike".

What a player extracts from the exported .NET assembly (Overstrike.dll,
pulled out of the APK and opened in dnSpy / ILSpy):

  * TrueSeal    = 0xD9A1BB0CABB52586   (the constant the vow-stones compare against)
  * Mix()       = the splitmix64 finalizer  (worldSeal = Mix(carriedMark))
  * SealedRecord  = the encrypted byte blob in GameState
  * KDF         = key = SHA256( carriedMark as 8 little-endian bytes )
                 keystream = SHA256(key || counter_LE) blocks, XORed with blob

The vow-stones bridge the fire-rift only when Mix(carriedMark) == TrueSeal, and the
flag only decrypts when carriedMark is the exact preimage. So the win is to
forge carriedMark = Mix^-1(TrueSeal). No amount of in-game mark pickups
reaches it; you must invert the mix.

Two ways to finish:
  (A) Live cheat on the phone: memory-edit `carriedMark` (a Qword) to the
      v

**Expected:** The script's inputs and assumptions match the target.

### exploitation: htb

Run the documented htb script with challenge-specific values.

```python
#!/usr/bin/env python3
"""
Reference solver for "Overstrike".

What a player extracts from the exported .NET assembly (Overstrike.dll,
pulled out of the APK and opened in dnSpy / ILSpy):

  * TrueSeal    = 0xD9A1BB0CABB52586   (the constant the vow-stones compare against)
  * Mix()       = the splitmix64 finalizer  (worldSeal = Mix(carriedMark))
  * SealedRecord  = the encrypted byte blob in GameState
  * KDF         = key = SHA256( carriedMark as 8 little-endian bytes )
                 keystream = SHA256(key || counter_LE) blocks, XORed with blob

The vow-stones bridge the fire-rift only when Mix(carriedMark) == TrueSeal, and the
flag only decrypts when carriedMark is the exact preimage. So the win is to
forge carriedMark = Mix^-1(TrueSeal). No amount of in-game mark pickups
reaches it; you must invert the mix.

Two ways to finish:
  (A) Live cheat on the phone: memory-edit `carriedMark` (a Qword) to the
      value below with GameGuardian, cross the span that appears, and read
      the Registry inside the archive.
  (B) Offline: run this script.

Editing `worldSeal` directly does nothing -- it is recomputed from
carriedMark every frame. Freezing worldSeal at TrueSeal wakes the stones but
leaves the Registry as noise, because the flag key is cut from carriedMark.
"""
import hashlib

MASK = (1 > shift)
    return x & MASK

def unmix(z):
    z &= MASK
    z = inv_xorshift_right(z, 31)
    z = (z * pow(0x94D049BB133111EB, -1, 1 << 64)) & MASK
    z = inv_xorshift_right(z, 27)
    z = (z * pow(0xBF58476D1CE4E5B9, -1, 1 << 64)) & MASK
    z = inv_xorshift_right(z, 30)
    z = (z - 0x9E3779B97F4A7C15) & MASK
    return z

def decrypt(carried):
    key = hashlib.sha256(carried.to_bytes(8, "little")).digest()
    ks, i = b"", 0
    while len(ks) < len(SEALED):
        ks += hashlib.sha256(key + i.to_bytes(4, "little")).digest()
        i += 1
    return bytes(a ^ b for a, b in zip(SEALED, ks))

if __name__ == "__main__":
    carried = unmix(TRUE_SEAL)
    print(f"forge carriedMark = {carried}  (<REDACTED_FLAG>)")
    print("flag =", decrypt(carried).decode(errors="replace"))
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `mobile/Overstrike/htb/solve.py`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/mobile/Overstrike/htb/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
