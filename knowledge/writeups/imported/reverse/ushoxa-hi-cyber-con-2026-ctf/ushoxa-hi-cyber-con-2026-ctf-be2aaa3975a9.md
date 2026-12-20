# VaultKeeper — local recovery, contest result disputed

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-290FEADE96F6503A`
> Repository: ushoxa/HI-Cyber-Con-2026-CTF
> Original path: android/VaultKeeper/VaultKeeper.md
> Source: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/android/VaultKeeper/VaultKeeper.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `android_reversing`
**Platform:** HI Cyber Con 2026 CTF
**Difficulty:** 

## Description

The original chat returned the candidate, then the user said “the flag is incorrect.” A later local checksum check matched the APK, but no later contest acceptance was recorded. That conflict must remain visible. Archive SHA-256:

## Concept

The original chat returned the candidate, then the user said “the flag is incorrect.” A later local checksum check matched the APK, but no later contest acceptance was recorded. That conflict must remain visible. Archive SHA-256:

## Objective

Reproduce the documented solution for VaultKeeper — local recovery, contest result disputed and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Why this is separate
- What was recovered
- Local integrity evidence

## Tools

python, strings, file

## Phases

### analysis: Why this is separate

The original chat returned the candidate, then the user said “the flag is incorrect.” A later local checksum check matched the APK, but no later contest acceptance was recorded. That conflict must remain visible. Archive SHA-256:

**Expected:** 7c0ccbd218561af27d1f51dcb18cf3ef5ab566e538788d88e285de1fb8d7aa10

### exploitation: What was recovered

The APK contains classes.dex, assets/vault.bin, and architecture-specific libvaultnative.so libraries. It also contains decoy flags, so a strings scan alone was insufficient. The investigation traced the Java claim pipeline and native bridge. The preserved loader performs: The K1 mixer updates 128 32-bit cells for seven rounds, alternating traversal direction. It uses neighboring cells, rotations, and multiplication by 0x85ebca6b. K2 derives 256-byte keystream blocks from those cells and XORs th

**Expected:** vault.bin
  -> nv_seed
  -> Java K1 word mixer
  -> nv_unseal
  -> Java K2 byte mixer
  -> nv_exec
  -> nv_final

### analysis: Local integrity evidence

The recovered bytes produce: The prefix matches the final-check constant recorded from the APK: This calculation was repeated on 1 November: The spelling includes uppercase I, digit 1 in 10v3 and f331, and uppercase O in g0Od.

```python
import hashlib

candidate = b"<REDACTED_FLAG>"
digest = hashlib.sha256(b"VK-TAG-2026" + candidate).hexdigest()
assert digest.startswith("62672db15a0b6a4793b351292f29a0b3")
print(digest)
```

**Expected:** SHA256("VK-TAG-2026" || candidate)
= 62672db15a0b6a4793b351292f29a0b370783347eb3c973dc2e84c138facc1e1
...
62672db15a0b6a4793b351292f29a0b3

## Source

- Repository: `ushoxa/HI-Cyber-Con-2026-CTF`
- Path: `android/VaultKeeper/VaultKeeper.md`
- Commit: `5a244e972dd80965ae1d786de3661c334351a04e`
- URL: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/android/VaultKeeper/VaultKeeper.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
