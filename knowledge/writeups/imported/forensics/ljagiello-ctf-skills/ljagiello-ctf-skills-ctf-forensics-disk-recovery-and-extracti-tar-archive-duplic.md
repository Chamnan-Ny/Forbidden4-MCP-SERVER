# CTF Forensics - Disk Recovery and Extraction Patterns - Tar Archive Duplicate Entry Extraction (BSidesSF 2025)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0693583BFFAD447B`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/disk-recovery.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-recovery.md#tar-archive-duplicate-entry-extraction-bsidessf-2025
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `file_recovery`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Tar format allows multiple entries with the same filename. Standard extraction overwrites earlier entries, but specific occurrences can be targeted:

## Concept

Apply the documented Tar Archive Duplicate Entry Extraction (BSidesSF 2025) technique when a challenge shows the same pattern.

## Objective

Apply the documented Tar Archive Duplicate Entry Extraction (BSidesSF 2025) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Tar format allows multiple entries with the same filename. Standard extraction overwrites earlier entries, but specific occurrences can be targeted:
- Tar Archive Duplicate Entry Extraction (BSidesSF 2025)

## Tools

python, file, binwalk

## Phases

### analysis: Recognize Tar Archive Duplicate Entry Extraction (BSidesSF 2025)

Tar format allows multiple entries with the same filename. Standard extraction overwrites earlier entries, but specific occurrences can be targeted:

### exploitation: Tar Archive Duplicate Entry Extraction (BSidesSF 2025)

Apply the documented tar archive duplicate entry extraction (bsidessf 2025) technique with challenge-specific parameters and inspect the result.

```bash
# List all entries (shows duplicates)
tar -tvf archive.tar.xz | grep -c '^\.'

# Extract specific occurrence (1-indexed)
tar -Jxvf archive.tar.xz '.' --occurrence=2 -O > second_entry.bin

# Extract all occurrences via file carving
binwalk -e archive.tar
# Or iterate programmatically
python3 -c "
import tarfile
with tarfile.open('archive.tar.xz') as tf:
    for i, member in enumerate(tf.getmembers()):
        if member.name == '.':
            data = tf.extractfile(member).read()
            with open(f'entry_{i}.bin', 'wb') as f:
                f.write(data)
"
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/disk-recovery.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-recovery.md#tar-archive-duplicate-entry-extraction-bsidessf-2025

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
