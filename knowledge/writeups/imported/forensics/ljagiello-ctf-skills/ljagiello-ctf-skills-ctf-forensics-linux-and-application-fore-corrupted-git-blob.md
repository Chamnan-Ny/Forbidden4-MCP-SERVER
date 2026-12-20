# CTF Forensics - Linux and Application Forensics - Corrupted Git Blob Repair via Byte Brute-Force (CSAW CTF 2015)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A1CAD9921F1C2B7F`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/linux-forensics.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/linux-forensics.md#corrupted-git-blob-repair-via-byte-brute-force-csaw-ctf-2015
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(sharpturn): Git repository with corrupted blob objects. Since git identifies objects by SHA-1 hash, a single-byte corruption changes the hash, making the object unreadable. Repair by brute-forcing each byte position until git hash-object produces the expected hash.

## Concept

Apply the documented Corrupted Git Blob Repair via Byte Brute-Force (CSAW CTF 2015) technique when a challenge shows the same pattern.

## Objective

Apply the documented Corrupted Git Blob Repair via Byte Brute-Force (CSAW CTF 2015) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed.

## Indicators

- (sharpturn): Git repository with corrupted blob objects. Since git identifies objects by SHA-1 hash, a single-byte corruption changes the hash, making the object unreadable. Repair
- Corrupted Git Blob Repair via Byte Brute-Force (CSAW CTF 2015)

## Tools

python, git

## Phases

### analysis: Recognize Corrupted Git Blob Repair via Byte Brute-Force (CSAW CTF 2015)

(sharpturn): Git repository with corrupted blob objects. Since git identifies objects by SHA-1 hash, a single-byte corruption changes the hash, making the object unreadable. Repair by brute-forcing each byte position until git hash-object produces the expected hash.

### exploitation: Corrupted Git Blob Repair via Byte Brute-Force (CSAW CTF 2015)

Apply the documented corrupted git blob repair via byte brute-force (csaw ctf 2015) technique with challenge-specific parameters and inspect the result.

**Expected:** import subprocess, shutil

def repair_blob(filepath, target_hash):
    """Brute-force single-byte corruption in a git blob."""
    with open(filepath, 'rb') as f:
        data = bytearray(f.read())

    for pos in range(len(data)):
        original = data[pos]
        for val in range(256):
            if val == original:
                continue
            data[pos] = val
            with open(filepath, 'wb') as f:
                f.write(data)
            result = subprocess.run(
                ['git', 'hash-object', filepath],
                capture_output=True, text=True
            )
            if result.stdout.strip() == target_hash:
                print(f"Fixed byte {pos}:  -> ")
                return True
            data[pos] = original

    with open(filepath, 'wb') as f:
        f.write(data)
    return False

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/linux-forensics.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/linux-forensics.md#corrupted-git-blob-repair-via-byte-brute-force-csaw-ctf-2015

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
