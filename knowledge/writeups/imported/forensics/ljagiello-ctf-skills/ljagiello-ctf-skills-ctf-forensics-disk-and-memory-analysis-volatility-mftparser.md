# CTF Forensics - Disk and Memory Analysis - Volatility mftparser Offset-Based Deleted File Recovery (BSides Delhi 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4036F3554CBFE99C`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/disk-and-memory.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-and-memory.md#volatility-mftparser-offset-based-deleted-file-recovery-bsides-delhi-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Standard dumpfiles or filescan + dumpfiles --physaddr fails on a deleted file because its directory entry has been marked free. The MFT record that still holds the file's $DATA attribute survives until the record is reused. Volatility 2's mftparser can dump the resident $DATA directly when given the exact --offset of the MFT record found via filescan.

## Concept

Apply the documented Volatility mftparser Offset-Based Deleted File Recovery (BSides Delhi 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented Volatility mftparser Offset-Based Deleted File Recovery (BSides Delhi 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Standard dumpfiles or filescan + dumpfiles --physaddr fails on a deleted file because its directory entry has been marked free. The MFT record that still holds the file's $DATA att
- Volatility mftparser Offset-Based Deleted File Recovery (BSides Delhi 2018)

## Tools

file, volatility

## Phases

### analysis: Recognize Volatility mftparser Offset-Based Deleted File Recovery (BSides Delhi 2018)

Standard dumpfiles or filescan + dumpfiles --physaddr fails on a deleted file because its directory entry has been marked free. The MFT record that still holds the file's $DATA attribute survives until the record is reused. Volatility 2's mftparser can dump the resident $DATA directly when given the exact --offset of the MFT record found via filescan.

### exploitation: Volatility mftparser Offset-Based Deleted File Recovery (BSides Delhi 2018)

Apply the documented volatility mftparser offset-based deleted file recovery (bsides delhi 2018) technique with challenge-specific parameters and inspect the result.

```bash
# 1. Locate the MFT record offset (Volatility 2 example; Vol3 uses windows.mftscan)
vol.py -f Challenge.raw --profile=Win7SP1x86 mftparser \
    | grep -A2 "target_filename"

# 2. Dump every attribute of the matching MFT entry, including $DATA
vol.py -f Challenge.raw --profile=Win7SP1x86 mftparser \
    --offset=0x7ca3c00 --dump-dir=./out/

ls ./out/
# file.data.$DATA contains the recovered content
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/disk-and-memory.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-and-memory.md#volatility-mftparser-offset-based-deleted-file-recovery-bsides-delhi-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
