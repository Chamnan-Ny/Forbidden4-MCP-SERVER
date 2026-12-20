# CTF Forensics - Disk and Memory Analysis - VM Forensics (OVA/VMDK)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-875916CBDCF23355`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/disk-and-memory.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-and-memory.md#vm-forensics-ovavmdk
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `registry_analysis`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Key files to extract from VM images: Windows/System32/config/SAM - Password hashes Windows/System32/config/SYSTEM - Boot key Windows/System32/config/SOFTWARE - Installed software Users/*/NTUSER.DAT - User registry Users/*/AppData/ - Browser data, credentials

## Concept

Apply the documented VM Forensics (OVA/VMDK) technique when a challenge shows the same pattern.

## Objective

Apply the documented VM Forensics (OVA/VMDK) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Key files to extract from VM images: Windows/System32/config/SAM - Password hashes Windows/System32/config/SYSTEM - Boot key Windows/System32/config/SOFTWARE - Installed software U
- VM Forensics (OVA/VMDK)

## Phases

### analysis: Recognize VM Forensics (OVA/VMDK)

Key files to extract from VM images: Windows/System32/config/SAM - Password hashes Windows/System32/config/SYSTEM - Boot key Windows/System32/config/SOFTWARE - Installed software Users/*/NTUSER.DAT - User registry Users/*/AppData/ - Browser data, credentials

### exploitation: VM Forensics (OVA/VMDK)

Apply the documented vm forensics (ova/vmdk) technique with challenge-specific parameters and inspect the result.

```bash
# OVA = TAR archive containing VMDK + OVF
tar -xvf machine.ova

# 7z reads VMDK directly (no mount needed)
7z l disk.vmdk | head -100
7z x disk.vmdk -oextracted "Windows/System32/config/SAM" -r
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/disk-and-memory.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-and-memory.md#vm-forensics-ovavmdk

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
