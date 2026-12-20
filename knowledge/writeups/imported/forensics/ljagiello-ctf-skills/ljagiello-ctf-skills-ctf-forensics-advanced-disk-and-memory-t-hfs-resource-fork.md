# CTF Forensics - Advanced Disk and Memory Techniques - HFS+ Resource Fork Hidden Binary Recovery (CONFidence CTF 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EDEBB46C8E2C576B`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/disk-advanced.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-advanced.md#hfs-resource-fork-hidden-binary-recovery-confidence-ctf-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** CTF Skills
**Difficulty:** 

## Description

HFS+ files can have a Resource Fork containing hidden data invisible to most tools. Use HFSExplorer to inspect the catalog and 010 Editor with HFS template to extract.

## Concept

Apply the documented HFS+ Resource Fork Hidden Binary Recovery (CONFidence CTF 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented HFS+ Resource Fork Hidden Binary Recovery (CONFidence CTF 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- HFS+ files can have a Resource Fork containing hidden data invisible to most tools. Use HFSExplorer to inspect the catalog and 010 Editor with HFS template to extract.
- HFS+ Resource Fork Hidden Binary Recovery (CONFidence CTF 2017)

## Tools

python, strings, file, binwalk, foremost

## Phases

### analysis: Recognize HFS+ Resource Fork Hidden Binary Recovery (CONFidence CTF 2017)

HFS+ files can have a Resource Fork containing hidden data invisible to most tools. Use HFSExplorer to inspect the catalog and 010 Editor with HFS template to extract.

### exploitation: HFS+ Resource Fork Hidden Binary Recovery (CONFidence CTF 2017)

Apply the documented hfs+ resource fork hidden binary recovery (confidence ctf 2017) technique with challenge-specific parameters and inspect the result.

```bash
# 1. Mount or open the HFS+ image
# Standard tools miss Resource Forks:
binwalk image.dmg    # Won't find resource fork contents
strings image.dmg    # May show fragments

# 2. Use HFSExplorer to browse the catalog
# Look for files with non-zero Resource Fork size
# Suspicious: nodeID 1337 or similar CTF-typical IDs

# 3. Check .fseventsd logs for historical file operations
pip install FSEventsParser
python FSEventsParser.py -s image.dmg -o events.csv
# Reveals creation/deletion of files across the volume

# 4. Extract Resource Fork data with 010 Editor:
# - Load disk image with HFS+ template
# - Navigate to catalog -> target file -> resource fork extents
# - Note start block and length from extent records
# - If split across multiple extents, extract and concatenate:
dd if=image.dmg bs=4096 skip=$BLOCK1 count=$LEN1 of=part1.bin
dd if=image.dmg bs=4096 skip=$BLOCK2 count=$LEN2 of=part2.bin
cat part1.bin part2.bin > recovered_binary
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/disk-advanced.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-advanced.md#hfs-resource-fork-hidden-binary-recovery-confidence-ctf-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
