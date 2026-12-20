# CTF Forensics - Linux and Application Forensics - TFTP Netascii Decoding

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-91F4D319AE1226B7`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/linux-forensics.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/linux-forensics.md#tftp-netascii-decoding
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Problem: TFTP netascii mode corrupts binary transfers; Wireshark doesn't auto-decode.

## Concept

Apply the documented TFTP Netascii Decoding technique when a challenge shows the same pattern.

## Objective

Apply the documented TFTP Netascii Decoding technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Problem: TFTP netascii mode corrupts binary transfers; Wireshark doesn't auto-decode.
- TFTP Netascii Decoding

## Tools

python, wireshark

## Phases

### analysis: Recognize TFTP Netascii Decoding

Problem: TFTP netascii mode corrupts binary transfers; Wireshark doesn't auto-decode.

### exploitation: TFTP Netascii Decoding

Apply the documented tftp netascii decoding technique with challenge-specific parameters and inspect the result.

```python
# Replace netascii sequences:
# 0d 0a → 0a (CRLF → LF)
# 0d 00 → 0d (escaped CR)
with open('file_raw', 'rb') as f:
    data = f.read()
data = data.replace(b'\r\n', b'\n').replace(b'\r\x00', b'\r')
with open('file_fixed', 'wb') as f:
    f.write(data)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/linux-forensics.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/linux-forensics.md#tftp-netascii-decoding

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
