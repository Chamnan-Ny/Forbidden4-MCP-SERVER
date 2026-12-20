# CTF Forensics - Disk and Memory Analysis - VMware Snapshot Forensics

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-438FEE12B1648E1D`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/disk-and-memory.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-and-memory.md#vmware-snapshot-forensics
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Converting VMware snapshots to memory dumps: Malware hunting in snapshots (Armorless): 1. Check Amcache for executed binaries near encryption timestamp 2. Look for deceptive names (Unicode lookalikes: ṙ instead of r) 3. Dump suspicious executables from memory 4. If PyInstaller-packed: pyinstxtractor → decompile .pyc 5. If PyArmor-protected: use PyArmor-Unpacker

## Concept

Apply the documented VMware Snapshot Forensics technique when a challenge shows the same pattern.

## Objective

Apply the documented VMware Snapshot Forensics technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- Converting VMware snapshots to memory dumps: Malware hunting in snapshots (Armorless): 1. Check Amcache for executed binaries near encryption timestamp 2. Look for deceptive names
- VMware Snapshot Forensics

## Tools

volatility

## Phases

### analysis: Recognize VMware Snapshot Forensics

Converting VMware snapshots to memory dumps: Malware hunting in snapshots (Armorless): 1. Check Amcache for executed binaries near encryption timestamp 2. Look for deceptive names (Unicode lookalikes: ṙ instead of r) 3. Dump suspicious executables from memory 4. If PyInstaller-packed: pyinstxtractor → decompile .pyc 5. If PyArmor-protected: use PyArmor-Unpacker

### exploitation: VMware Snapshot Forensics

Apply the documented vmware snapshot forensics technique with challenge-specific parameters and inspect the result.

```bash
# .vmss (suspended state) + .vmem (memory) → memory.dmp
vmss2core -W path/to/snapshot.vmss path/to/snapshot.vmem
# Output: memory.dmp (analyzable with Volatility/MemprocFS)
```

### analysis: VMware Snapshot Forensics (implementation 2)

Apply the documented vmware snapshot forensics technique with challenge-specific parameters and inspect the result.

```bash
vol -f memory.dmp windows.mftscan | grep flag
# mtime as Unix epoch → seed for PRNG → derive encryption key
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/disk-and-memory.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-and-memory.md#vmware-snapshot-forensics

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
