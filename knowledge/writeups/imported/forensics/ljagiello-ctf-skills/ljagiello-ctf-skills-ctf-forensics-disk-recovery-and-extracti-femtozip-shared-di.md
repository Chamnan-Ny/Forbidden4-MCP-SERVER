# CTF Forensics - Disk Recovery and Extraction Patterns - FemtoZip Shared Dictionary Decompression (Sharif CTF 2016)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-81091CC3A9F115F1`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/disk-recovery.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-recovery.md#femtozip-shared-dictionary-decompression-sharif-ctf-2016
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

FemtoZip uses a shared dictionary model for compressing corpora of similar documents. When given a .model file and compressed data:

## Concept

Apply the documented FemtoZip Shared Dictionary Decompression (Sharif CTF 2016) technique when a challenge shows the same pattern.

## Objective

Apply the documented FemtoZip Shared Dictionary Decompression (Sharif CTF 2016) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- FemtoZip uses a shared dictionary model for compressing corpora of similar documents. When given a .model file and compressed data:
- FemtoZip Shared Dictionary Decompression (Sharif CTF 2016)

## Tools

file, git

## Phases

### analysis: Recognize FemtoZip Shared Dictionary Decompression (Sharif CTF 2016)

FemtoZip uses a shared dictionary model for compressing corpora of similar documents. When given a .model file and compressed data:

### exploitation: FemtoZip Shared Dictionary Decompression (Sharif CTF 2016)

Apply the documented femtozip shared dictionary decompression (sharif ctf 2016) technique with challenge-specific parameters and inspect the result.

```bash
# Install femtozip
git clone https://github.com/gtoubassi/femtozip
cd femtozip && make

# Decompress using provided model
./fzip --model fashion.model --decompress compressed_dir/ --output decompressed_dir/
```

### analysis: FemtoZip Shared Dictionary Decompression (Sharif CTF 2016) (implementation 2)

Apply the documented femtozip shared dictionary decompression (sharif ctf 2016) technique with challenge-specific parameters and inspect the result.

```bash
# Filter by metadata fields
grep -r "category.*forensic" decompressed_dir/ | grep "year.*2016"
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/disk-recovery.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-recovery.md#femtozip-shared-dictionary-decompression-sharif-ctf-2016

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
