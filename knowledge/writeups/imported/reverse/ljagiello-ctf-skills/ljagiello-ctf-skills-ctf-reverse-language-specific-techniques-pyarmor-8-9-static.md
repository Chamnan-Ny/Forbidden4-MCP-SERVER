# CTF Reverse - Language-Specific Techniques - Pyarmor 8/9 Static Unpack (1shot)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E9156F4F25BFB76B`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/languages.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/languages.md#pyarmor-89-static-unpack-1shot
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Tool: Lil-House/Pyarmor-Static-Unpack-1shot Use for Pyarmor 8.x/9.x armored scripts without executing sample code Quick signature check: payload typically starts with PY + six digits (Pyarmor 7 and earlier PYARMOR format is not supported)

## Concept

Apply the documented Pyarmor 8/9 Static Unpack (1shot) technique when a challenge shows the same pattern.

## Objective

Apply the documented Pyarmor 8/9 Static Unpack (1shot) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- Tool: Lil-House/Pyarmor-Static-Unpack-1shot Use for Pyarmor 8.x/9.x armored scripts without executing sample code Quick signature check: payload typically starts with PY + six digi
- Pyarmor 8/9 Static Unpack (1shot)

## Tools

python

## Phases

### analysis: Recognize Pyarmor 8/9 Static Unpack (1shot)

Tool: Lil-House/Pyarmor-Static-Unpack-1shot Use for Pyarmor 8.x/9.x armored scripts without executing sample code Quick signature check: payload typically starts with PY + six digits (Pyarmor 7 and earlier PYARMOR format is not supported)

### exploitation: Pyarmor 8/9 Static Unpack (1shot)

Apply the documented pyarmor 8/9 static unpack (1shot) technique with challenge-specific parameters and inspect the result.

```bash
python /path/to/oneshot/shot.py /path/to/scripts
```

### analysis: Pyarmor 8/9 Static Unpack (1shot) (implementation 2)

Apply the documented pyarmor 8/9 static unpack (1shot) technique with challenge-specific parameters and inspect the result.

```bash
# Specify runtime explicitly
python /path/to/oneshot/shot.py /path/to/scripts -r /path/to/pyarmor_runtime.so

# Write outputs to another directory
python /path/to/oneshot/shot.py /path/to/scripts -o /path/to/output
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/languages.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/languages.md#pyarmor-89-static-unpack-1shot

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
