# CTF Forensics - Disk and Memory Analysis - Brotli Blob Detection via ASCII-Art Signature (ASIS Finals 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-45D6E1C2189925C6`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/disk-and-memory.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-and-memory.md#brotli-blob-detection-via-ascii-art-signature-asis-finals-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Binwalk and file miss Brotli-compressed data because the format has no fixed magic. Decompress candidate blobs with brotli.decompress(); the Brotli reference implementation embeds its own ASCII-art logo Brrroootttllliii as a sanity-check output. If the decompressed bytes contain that or other Brotli-specific telemetry strings, the original blob was Brotli.

## Concept

Apply the documented Brotli Blob Detection via ASCII-Art Signature (ASIS Finals 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented Brotli Blob Detection via ASCII-Art Signature (ASIS Finals 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Binwalk and file miss Brotli-compressed data because the format has no fixed magic. Decompress candidate blobs with brotli.decompress(); the Brotli reference implementation embeds
- Brotli Blob Detection via ASCII-Art Signature (ASIS Finals 2018)

## Tools

python, strings, file, binwalk

## Phases

### analysis: Recognize Brotli Blob Detection via ASCII-Art Signature (ASIS Finals 2018)

Binwalk and file miss Brotli-compressed data because the format has no fixed magic. Decompress candidate blobs with brotli.decompress(); the Brotli reference implementation embeds its own ASCII-art logo Brrroootttllliii as a sanity-check output. If the decompressed bytes contain that or other Brotli-specific telemetry strings, the original blob was Brotli.

### exploitation: Brotli Blob Detection via ASCII-Art Signature (ASIS Finals 2018)

Apply the documented brotli blob detection via ascii-art signature (asis finals 2018) technique with challenge-specific parameters and inspect the result.

```python
import brotli
try:
    out = brotli.decompress(blob)
    if b'rrrooottl' in out or b'Brotli' in out:
        print('Brotli-compressed')
except Exception: pass
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/disk-and-memory.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-and-memory.md#brotli-blob-detection-via-ascii-art-signature-asis-finals-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
