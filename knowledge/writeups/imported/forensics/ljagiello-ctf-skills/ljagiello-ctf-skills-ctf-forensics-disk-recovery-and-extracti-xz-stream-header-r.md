# CTF Forensics - Disk Recovery and Extraction Patterns - XZ Stream Header Repair via CRC32 Reconstruction (Hackover 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-683338C71088229B`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/disk-recovery.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-recovery.md#xz-stream-header-repair-via-crc32-reconstruction-hackover-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

The file has a valid XZ stream footer but the stream header has been overwritten (commonly with PK\x03\x04 to make it look like a ZIP). Rebuild the 12-byte XZ header from the format spec: magic FD 37 7A 58 5A 00, two bytes of stream flags, and a 4-byte little-endian CRC32 of those flags. Prepend the reconstructed header to the rest of the file and xz -d decompresses cleanly.

## Concept

Apply the documented XZ Stream Header Repair via CRC32 Reconstruction (Hackover 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented XZ Stream Header Repair via CRC32 Reconstruction (Hackover 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- The file has a valid XZ stream footer but the stream header has been overwritten (commonly with PK\x03\x04 to make it look like a ZIP). Rebuild the 12-byte XZ header from the forma
- XZ Stream Header Repair via CRC32 Reconstruction (Hackover 2018)

## Tools

python, file

## Phases

### analysis: Recognize XZ Stream Header Repair via CRC32 Reconstruction (Hackover 2018)

The file has a valid XZ stream footer but the stream header has been overwritten (commonly with PK\x03\x04 to make it look like a ZIP). Rebuild the 12-byte XZ header from the format spec: magic FD 37 7A 58 5A 00, two bytes of stream flags, and a 4-byte little-endian CRC32 of those flags. Prepend the reconstructed header to the rest of the file and xz -d decompresses cleanly.

### exploitation: XZ Stream Header Repair via CRC32 Reconstruction (Hackover 2018)

Apply the documented xz stream header repair via crc32 reconstruction (hackover 2018) technique with challenge-specific parameters and inspect the result.

```bash
# 1. Confirm the footer — XZ stream footer magic is "YZ" at the end.
xxd broken.xz | tail -1
# 00002ff0: 00 00 01 59 5A  ...YZ

# 2. Read stream_flags from the footer (byte at offset -6 from EOF)
STREAM_FLAGS=$(xxd -p -s -6 -l 2 broken.xz)
# e.g. 00 04  → CHECK_CRC64

# 3. Compute CRC32 of the 2 flag bytes (little-endian output)
CRC=$(python3 -c "import binascii; print(binascii.crc32(bytes.fromhex('$STREAM_FLAGS')).to_bytes(4,'little').hex())")

# 4. Rebuild the header and replace the first 12 bytes
printf '\xFD7zXZ\x00' > newhdr.bin
printf '%s' "$STREAM_FLAGS" | xxd -r -p >> newhdr.bin
printf '%s' "$CRC"          | xxd -r -p >> newhdr.bin
dd if=newhdr.bin of=broken.xz bs=1 count=12 conv=notrunc

# 5. Decompress
xz -d broken.xz
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/disk-recovery.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-recovery.md#xz-stream-header-repair-via-crc32-reconstruction-hackover-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
