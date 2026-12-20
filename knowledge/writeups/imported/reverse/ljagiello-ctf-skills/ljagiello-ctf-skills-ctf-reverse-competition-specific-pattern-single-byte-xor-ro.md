# CTF Reverse - Competition-Specific Patterns (Part 3) - Single-Byte XOR ROM Deobfuscation Sweep (X-MAS CTF 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-92FD590AE96BB918`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/patterns-ctf-3.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-3.md#single-byte-xor-rom-deobfuscation-sweep-x-mas-ctf-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `obfuscation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A large opaque blob (GBA ROM, firmware, game binary) refuses binwalk/file identification. Sweep all 256 single-byte XOR keys and re-run file + strings over the outputs; the correct key reveals a recognisable magic/signature.

## Concept

Apply the documented Single-Byte XOR ROM Deobfuscation Sweep (X-MAS CTF 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented Single-Byte XOR ROM Deobfuscation Sweep (X-MAS CTF 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- A large opaque blob (GBA ROM, firmware, game binary) refuses binwalk/file identification. Sweep all 256 single-byte XOR keys and re-run file + strings over the outputs; the correct
- Single-Byte XOR ROM Deobfuscation Sweep (X-MAS CTF 2018)

## Tools

python, strings, file, binwalk

## Phases

### analysis: Recognize Single-Byte XOR ROM Deobfuscation Sweep (X-MAS CTF 2018)

A large opaque blob (GBA ROM, firmware, game binary) refuses binwalk/file identification. Sweep all 256 single-byte XOR keys and re-run file + strings over the outputs; the correct key reveals a recognisable magic/signature.

### exploitation: Single-Byte XOR ROM Deobfuscation Sweep (X-MAS CTF 2018)

Apply the documented single-byte xor rom deobfuscation sweep (x-mas ctf 2018) technique with challenge-specific parameters and inspect the result.

```bash
for i in $(seq 0 255); do
  python3 -c "
import sys
k = $i
d = open('blob.bin','rb').read()
open(f'xor_{k}','wb').write(bytes(b^k for b in d))"
  file "xor_$i" | grep -v data
done
strings "xor_0x42" | grep -i "POKEMON\|ELF\|MZ"
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/patterns-ctf-3.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-3.md#single-byte-xor-rom-deobfuscation-sweep-x-mas-ctf-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
