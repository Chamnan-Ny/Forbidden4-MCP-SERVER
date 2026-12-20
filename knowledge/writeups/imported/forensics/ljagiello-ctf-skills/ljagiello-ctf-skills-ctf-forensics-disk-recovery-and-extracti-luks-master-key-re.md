# CTF Forensics - Disk Recovery and Extraction Patterns - LUKS Master Key Recovery from Memory Dump (Hack.lu 2015)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-64FFC428D9A08E43`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/disk-recovery.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-recovery.md#luks-master-key-recovery-from-memory-dump-hacklu-2015
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Recover LUKS encryption keys from VM memory dumps using AES key schedule detection:

## Concept

Apply the documented LUKS Master Key Recovery from Memory Dump (Hack.lu 2015) technique when a challenge shows the same pattern.

## Objective

Apply the documented LUKS Master Key Recovery from Memory Dump (Hack.lu 2015) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- Recover LUKS encryption keys from VM memory dumps using AES key schedule detection:
- LUKS Master Key Recovery from Memory Dump (Hack.lu 2015)

## Tools

file

## Phases

### analysis: Recognize LUKS Master Key Recovery from Memory Dump (Hack.lu 2015)

Recover LUKS encryption keys from VM memory dumps using AES key schedule detection:

### exploitation: LUKS Master Key Recovery from Memory Dump (Hack.lu 2015)

Apply the documented luks master key recovery from memory dump (hack.lu 2015) technique with challenge-specific parameters and inspect the result.

```bash
aeskeyfind memory.elf
# Output: candidate AES-256 keys (64 hex chars each)
```

### analysis: LUKS Master Key Recovery from Memory Dump (Hack.lu 2015) (implementation 2)

Apply the documented luks master key recovery from memory dump (hack.lu 2015) technique with challenge-specific parameters and inspect the result.

```bash
echo "deadbeef..." | xxd -r -p > master.key
```

### analysis: LUKS Master Key Recovery from Memory Dump (Hack.lu 2015) (implementation 3)

Apply the documented luks master key recovery from memory dump (hack.lu 2015) technique with challenge-specific parameters and inspect the result.

```bash
cryptsetup luksAddKey --master-key-file master.key /dev/mapper/volume
# Enter new passphrase when prompted
cryptsetup luksOpen /dev/mapper/volume decrypted
mount /dev/mapper/decrypted /mnt
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/disk-recovery.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-recovery.md#luks-master-key-recovery-from-memory-dump-hacklu-2015

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
