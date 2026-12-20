# CTF Misc - Advanced Encodings & Specialized Formats - RFC 4042 UTF-9 Decoding (SECCON 2015)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D235DBE808B9FD21`
> Repository: ljagiello/ctf-skills
> Original path: ctf-misc/encodings-advanced.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/encodings-advanced.md#rfc-4042-utf-9-decoding-seccon-2015
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** CTF Skills
**Difficulty:** 

## Description

RFC 4042 (April Fools' RFC) defines UTF-9, a 9-bit encoding for Unicode on systems with 9-bit bytes:

## Concept

Apply the documented RFC 4042 UTF-9 Decoding (SECCON 2015) technique when a challenge shows the same pattern.

## Objective

Apply the documented RFC 4042 UTF-9 Decoding (SECCON 2015) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- RFC 4042 (April Fools' RFC) defines UTF-9, a 9-bit encoding for Unicode on systems with 9-bit bytes:
- RFC 4042 UTF-9 Decoding (SECCON 2015)

## Tools

python

## Phases

### analysis: Recognize RFC 4042 UTF-9 Decoding (SECCON 2015)

RFC 4042 (April Fools' RFC) defines UTF-9, a 9-bit encoding for Unicode on systems with 9-bit bytes:

### exploitation: RFC 4042 UTF-9 Decoding (SECCON 2015)

Apply the documented rfc 4042 utf-9 decoding (seccon 2015) technique with challenge-specific parameters and inspect the result.

```python
def decode_utf9(data_bits):
    """Decode UTF-9 from a bitstring"""
    chars = []
    i = 0
    while i < len(data_bits):
        # Read 9-bit units until continuation bit is 0
        codepoint_bits = ''
        while i + 9 <= len(data_bits):
            continuation = int(data_bits[i])
            codepoint_bits += data_bits[i+1:i+9]
            i += 9
            if continuation == 0:
                break
        if codepoint_bits:
            chars.append(chr(int(codepoint_bits, 2)))
    return ''.join(chars)

# Convert octal/hex input to binary first
binary_string = bin(int(octal_data, 8))[2:]
result = decode_utf9(binary_string)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-misc/encodings-advanced.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/encodings-advanced.md#rfc-4042-utf-9-decoding-seccon-2015

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
