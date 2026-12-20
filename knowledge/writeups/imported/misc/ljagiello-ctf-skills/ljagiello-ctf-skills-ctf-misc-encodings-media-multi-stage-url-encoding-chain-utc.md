# CTF Misc - Encodings & Media - Trojan Source BiDi Control Character Reordering (L3HCTF 2021)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1C61A8A0A5C69BE9`
> Repository: ljagiello/ctf-skills
> Original path: ctf-misc/encodings.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/encodings.md#multi-stage-url-encoding-chain-utctf-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(EasyPHP): The served PHP source looked like an ordinary if, but the highlighting was off: text that looked like a comment was code. Invisible Unicode BiDi controls change how a line is *displayed*, while the parser reads the stored (logical) order. This is CVE-2021-42574, "Trojan Source". The real condition compared $_GET[\u202e\u2066L3H\u2069\u2066password] to "\u202e\u2066CTF\u2069\u2066l3hctf". The controls are part of the key and the value, so stripping them breaks the solve. The Trojan Source paper describes three variants: Early return: a live return is rendered as if it sat inside a docstring or comment. Commenting-out: a visible if (isAdmin) actually sits inside /* */. Stretched str

## Concept

(EasyPHP): The served PHP source looked like an ordinary if, but the highlighting was off: text that looked like a comment was code. Invisible Unicode BiDi controls change how a line is *displayed*, while the parser reads the stored (logical) order. This is CVE-2021-42574, "Trojan Source". The real condition compared $_GET[\u202e\u2066L3H\u2069\u2066password] to "\u202e\u2066CTF\u2069\u2066l3hctf". The controls are part of the key and the value, so stripping them breaks the solve. The Trojan Source paper describes three variants: Early return: a live return is rendered as if it sat inside a docstring or comment. Commenting-out: a visible if (isAdmin) actually sits inside /* */. Stretched str

## Objective

Apply the documented Trojan Source BiDi Control Character Reordering (L3HCTF 2021) technique when a challenge shows the same pattern.

## Prerequisites

- Install: npm install -g base65536; pip install base65536

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (Breadcrumbs): Flag is hidden behind a chain of URLs, each encoded differently. Follow the breadcrumbs across external resources (GitHub Gists, Pastebin, etc.), decoding at each ho
- Multi-Stage URL Encoding Chain (UTCTF 2026)
- A blob that looks like a wall of Chinese characters (CJK Unified Ideographs) is actually a base65536 encoding: each character carries two bytes of data, mapping 0x0000..0xFFFF to a
- base65536 CJK Unicode Binary Encoding (IceCTF 2018)
- (EasyPHP): The served PHP source looked like an ordinary if, but the highlighting was off: text that looked like a comment was code. Invisible Unicode BiDi controls change how a li
- Trojan Source BiDi Control Character Reordering (L3HCTF 2021)

## Tools

python, file, curl

## Phases

### analysis: Recognize Trojan Source BiDi Control Character Reordering (L3HCTF 2021)

(EasyPHP): The served PHP source looked like an ordinary if, but the highlighting was off: text that looked like a comment was code. Invisible Unicode BiDi controls change how a line is *displayed*, while the parser reads the stored (logical) order. This is CVE-2021-42574, "Trojan Source". The real condition compared $_GET[\u202e\u2066L3H\u2069\u2066password] to "\u202e\u2066CTF\u2069\u2066l3hctf". The controls are part of the key and the value, so stripping them breaks the solve. The Trojan Source paper describes three variants: Early return: a live return is rendered as if it sat inside a docstring or comment. Commenting-out: a visible if (isAdmin) actually sits inside /* */. Stretched str

### exploitation: Trojan Source BiDi Control Character Reordering (L3HCTF 2021)

Apply the documented trojan source bidi control character reordering (l3hctf 2021) technique with challenge-specific parameters and inspect the result.

```python
# bidi_scan.py — usage: python3 bidi_scan.py file1 [file2 ...]
import sys, unicodedata
# 12 Bidi_Control code points (UAX #9): embeddings/overrides, isolates, LRM/RLM/ALM
BIDI = {*range(0x202A, 0x202F), *range(0x2066, 0x206A), 0x200E, 0x200F, 0x061C}
for path in sys.argv[1:]:
    for n, line in enumerate(open(path, encoding="utf-8", errors="replace"), 1):
        hits = [(i, c) for i, c in enumerate(line) if unicodedata.category(c) == "Cf"]  # + ZWSP/ZWJ/BOM/tags
        if hits:
            print(f"{path}:{n}: " + ", ".join(f"col {i} U+{ord(c):04X} {'[BIDI] ' * (ord(c) in BIDI)}"
                                              f"{unicodedata.name(c, '?')}" for i, c in hits))
            print("  logical:", ascii(line.rstrip("\n")))  # storage order = what the parser sees
```

### analysis: Trojan Source BiDi Control Character Reordering (L3HCTF 2021) (implementation 2)

Apply the documented trojan source bidi control character reordering (l3hctf 2021) technique with challenge-specific parameters and inspect the result.

```bash
# Locate BiDi controls (U+202A-202E, U+2066-2069, LRM/RLM U+200E/F, ALM U+061C)
rg -n '[\x{202A}-\x{202E}\x{2066}-\x{2069}\x{200E}\x{200F}\x{061C}]' .
# GNU grep -P only accepts \x{...} > 0xFF under a UTF-8 locale (C.UTF-8 or en_US.UTF-8)
LC_ALL=C.UTF-8 grep -rnP '[\x{202A}-\x{202E}\x{2066}-\x{2069}\x{200E}\x{200F}\x{061C}]' .
# Locale-free UTF-8 byte match (works with BSD/macOS grep too)
LC_ALL=C grep -rnE $'\xe2\x80[\x8e\x8f\xaa-\xae]|\xe2\x81[\xa6-\xa9]|\xd8\x9c' .
LC_ALL=C cat -v file.c                 # RLO -> M-bM-^@M-.   LRI -> M-bM-^AM-&   PDI -> M-bM-^AM-)
find . -name $'*\xe2\x80\xae*'         # filenames containing RLO
LC_ALL=C ls -b                         # invoice_\342\200\256fdp.exe: real extension is .exe

# Solve: send the controls byte-for-byte, percent-encoded
python3 -c "import urllib.parse as u; print(u.quote('\u202e\u2066L3H\u2069\u2066password'))"
# %E2%80%AE%E2%81%A6L3H%E2%81%A9%E2%81%A6password
curl "http://target.example.com/?username=admin&%E2%80%AE%E2%81%A6L3H%E2%81%A9%E2%81%A6password=%E2%80%AE%E2%81%A6CTF%E2%81%A9%E2%81%A6l3hctf"
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-misc/encodings.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/encodings.md#multi-stage-url-encoding-chain-utctf-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-misc/encodings.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-misc/encodings.md#multi-stage-url-encoding-chain-utctf-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-misc/encodings.md#base65536-cjk-unicode-binary-encoding-icectf-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-misc/encodings.md#trojan-source-bidi-control-character-reordering-l3hctf-2021

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
