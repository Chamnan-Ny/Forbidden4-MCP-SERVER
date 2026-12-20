# CTF Forensics - Advanced Disk and Memory Techniques - RAID 5 Disk Recovery via XOR (Crypto-Cat)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C35E57BC9F0A8EAA`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/disk-advanced.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-advanced.md#raid-5-disk-recovery-via-xor-crypto-cat
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** CTF Skills
**Difficulty:** 

## Description

RAID 5 array with one damaged/missing disk. Two working disks are provided and the third must be reconstructed using XOR parity.

## Concept

Apply the documented RAID 5 Disk Recovery via XOR (Crypto-Cat) technique when a challenge shows the same pattern.

## Objective

Apply the documented RAID 5 Disk Recovery via XOR (Crypto-Cat) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- RAID 5 array with one damaged/missing disk. Two working disks are provided and the third must be reconstructed using XOR parity.
- RAID 5 Disk Recovery via XOR (Crypto-Cat)

## Tools

python, file

## Phases

### analysis: Recognize RAID 5 Disk Recovery via XOR (Crypto-Cat)

RAID 5 array with one damaged/missing disk. Two working disks are provided and the third must be reconstructed using XOR parity.

### exploitation: RAID 5 Disk Recovery via XOR (Crypto-Cat)

Apply the documented raid 5 disk recovery via xor (crypto-cat) technique with challenge-specific parameters and inspect the result.

```python
# Recover missing disk2 from disk1 and disk3
with open('disk1.img', 'rb') as f:
    disk1 = f.read()
with open('disk3.img', 'rb') as f:
    disk3 = f.read()

# XOR byte-by-byte to recover the missing disk
disk2 = bytes(a ^ b for a, b in zip(disk1, disk3))

with open('disk2.img', 'wb') as f:
    f.write(disk2)
```

### analysis: RAID 5 Disk Recovery via XOR (Crypto-Cat) (implementation 2)

Apply the documented raid 5 disk recovery via xor (crypto-cat) technique with challenge-specific parameters and inspect the result.

```bash
# Reassemble the RAID array
mdadm --create /dev/md0 --level=5 --raid-devices=3 \
  disk1.img disk2.img disk3.img

# Or mount individual recovered disk if it contains a filesystem
mount -o loop,ro disk2.img /mnt/recovered
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/disk-advanced.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-advanced.md#raid-5-disk-recovery-via-xor-crypto-cat

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
