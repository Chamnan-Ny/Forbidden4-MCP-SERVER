# CTF Forensics - Disk Recovery and Extraction Patterns - Nested Matryoshka Filesystem Extraction (BSidesSF 2025)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-807893C03A0BFF45`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/disk-recovery.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-recovery.md#nested-matryoshka-filesystem-extraction-bsidessf-2025
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Disk images containing nested compressed filesystem layers (potentially 10-20+ levels deep):

## Concept

Apply the documented Nested Matryoshka Filesystem Extraction (BSidesSF 2025) technique when a challenge shows the same pattern.

## Objective

Apply the documented Nested Matryoshka Filesystem Extraction (BSidesSF 2025) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Disk images containing nested compressed filesystem layers (potentially 10-20+ levels deep):
- Nested Matryoshka Filesystem Extraction (BSidesSF 2025)

## Tools

file

## Phases

### analysis: Recognize Nested Matryoshka Filesystem Extraction (BSidesSF 2025)

Disk images containing nested compressed filesystem layers (potentially 10-20+ levels deep):

### exploitation: Nested Matryoshka Filesystem Extraction (BSidesSF 2025)

Apply the documented nested matryoshka filesystem extraction (bsidessf 2025) technique with challenge-specific parameters and inspect the result.

```bash
#!/bin/bash
# Automated layer extraction
IMG="disk.img"
for i in $(seq 1 20); do
    echo "=== Layer $i ==="
    file "$IMG"

    # Detect and decompress
    case "$(file -b "$IMG")" in
        *XZ*)     xz -d "$IMG"; IMG="${IMG%.xz}" ;;
        *gzip*)   gunzip "$IMG"; IMG="${IMG%.gz}" ;;
        *ext4*)
            mkdir -p "layer_$i"
            sudo mount -o ro,loop "$IMG" "layer_$i"
            IMG=$(find "layer_$i" -type f -name "*.img" -o -name "*.xz" | head -1)
            ;;
        *ISO*|*HFS*|*XFS*|*AmigaDOS*)
            mkdir -p "layer_$i"
            sudo mount -o ro,loop "$IMG" "layer_$i" 2>/dev/null || \
            sudo mount -t affs -o ro,loop "$IMG" "layer_$i" 2>/dev/null
            IMG=$(find "layer_$i" -type f | head -1)
            ;;
    esac
done
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/disk-recovery.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-recovery.md#nested-matryoshka-filesystem-extraction-bsidessf-2025

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
