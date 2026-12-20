# CTF Misc - Advanced Encodings & Specialized Formats - Automated Multi-Encoding Sequential Solver (HackIM 2016)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-16DC2194CE1A8412`
> Repository: ljagiello/ctf-skills
> Original path: ctf-misc/encodings-advanced.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/encodings-advanced.md#automated-multi-encoding-sequential-solver-hackim-2016
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Some challenges require decoding 25+ sequential layers of different encodings. Build an automated decoder:

## Concept

Apply the documented Automated Multi-Encoding Sequential Solver (HackIM 2016) technique when a challenge shows the same pattern.

## Objective

Apply the documented Automated Multi-Encoding Sequential Solver (HackIM 2016) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Some challenges require decoding 25+ sequential layers of different encodings. Build an automated decoder:
- Automated Multi-Encoding Sequential Solver (HackIM 2016)

## Tools

python

## Phases

### analysis: Recognize Automated Multi-Encoding Sequential Solver (HackIM 2016)

Some challenges require decoding 25+ sequential layers of different encodings. Build an automated decoder:

### exploitation: Automated Multi-Encoding Sequential Solver (HackIM 2016)

Apply the documented automated multi-encoding sequential solver (hackim 2016) technique with challenge-specific parameters and inspect the result.

```python
import base64, zlib, gzip, bz2, lzma, codecs

def auto_decode(data):
    """Try each encoding and return first successful decode"""
    decoders = [
        ('base64', lambda d: base64.b64decode(d)),
        ('base32', lambda d: base64.b32decode(d)),
        ('base16', lambda d: base64.b16decode(d.upper())),
        ('zlib',   lambda d: zlib.decompress(d if isinstance(d, bytes) else d.encode())),  # 78 01 / 78 9c
        ('gzip',   lambda d: gzip.decompress(d if isinstance(d, bytes) else d.encode())),  # 1f 8b
        ('bz2',    lambda d: bz2.decompress(d if isinstance(d, bytes) else d.encode())),   # BZh
        ('lzma',   lambda d: lzma.decompress(d if isinstance(d, bytes) else d.encode())),  # fd 37 7a 58 5a 00
        ('rot13',  lambda d: codecs.decode(d, 'rot_13')),
        ('hex',    lambda d: bytes.fromhex(d if isinstance(d, str) else d.decode())),
        ('binary', lambda d: bytes(int(d[i:i+8], 2) for i in range(0, len(d.strip()), 8))),
        ('ebcdic', lambda d: d.decode('cp500') if isinstance(d, bytes) else d.encode().decode('cp500')),
    ]

    for name, decoder in decoders:
        try:
            result = decoder(data)
            if result and len(result) > 0:
                return name, result
        except:
            continue
    return None, data

# Chain decoder
data = initial_input
for i in range(50):  # Max layers
    name, data = auto_decode(data)
    if name is None:
        break
    print(f"Layer {i}: {name}")
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-misc/encodings-advanced.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/encodings-advanced.md#automated-multi-encoding-sequential-solver-hackim-2016

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
