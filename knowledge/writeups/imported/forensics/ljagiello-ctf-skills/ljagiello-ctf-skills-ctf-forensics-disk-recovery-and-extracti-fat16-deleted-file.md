# CTF Forensics - Disk Recovery and Extraction Patterns - FAT16 Deleted File Recovery via Sleuth Kit (MetaCTF Flash 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-934A1D5A0C830805`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/disk-recovery.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-recovery.md#fat16-deleted-file-recovery-via-sleuth-kit-metactf-flash-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(rm -rf flag.png): A file has been deleted from a FAT16 filesystem image. The file's data and cluster chain remain intact, but the directory entry's first byte is replaced with 0xE5 (the FAT deletion marker). Sleuth Kit's fls and icat recover the file by inode.

## Concept

Apply the documented FAT16 Deleted File Recovery via Sleuth Kit (MetaCTF Flash 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented FAT16 Deleted File Recovery via Sleuth Kit (MetaCTF Flash 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (rm -rf flag.png): A file has been deleted from a FAT16 filesystem image. The file's data and cluster chain remain intact, but the directory entry's first byte is replaced with 0xE
- FAT16 Deleted File Recovery via Sleuth Kit (MetaCTF Flash 2026)

## Tools

file, foremost, sleuthkit

## Phases

### analysis: Recognize FAT16 Deleted File Recovery via Sleuth Kit (MetaCTF Flash 2026)

(rm -rf flag.png): A file has been deleted from a FAT16 filesystem image. The file's data and cluster chain remain intact, but the directory entry's first byte is replaced with 0xE5 (the FAT deletion marker). Sleuth Kit's fls and icat recover the file by inode.

### exploitation: FAT16 Deleted File Recovery via Sleuth Kit (MetaCTF Flash 2026)

Apply the documented fat16 deleted file recovery via sleuth kit (metactf flash 2026) technique with challenge-specific parameters and inspect the result.

```bash
# Step 1: Identify the filesystem
file flash.img
# flash.img: DOS/MBR boot sector, code offset 0x3e+2, ... FAT (16 bit) ...

# Step 2: List all files including deleted ones (-d = deleted only, -r = recursive)
fls -r -d flash.img
# r/r * 4:    _lag.png    (first char replaced by FAT deletion marker)

# Step 3: Recover the deleted file by its inode number
icat flash.img 4 > recovered_flag.png

# Step 4: Verify recovery
file recovered_flag.png
# recovered_flag.png: PNG image data, 800 x 600, 8-bit/color RGBA
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/disk-recovery.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-recovery.md#fat16-deleted-file-recovery-via-sleuth-kit-metactf-flash-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
