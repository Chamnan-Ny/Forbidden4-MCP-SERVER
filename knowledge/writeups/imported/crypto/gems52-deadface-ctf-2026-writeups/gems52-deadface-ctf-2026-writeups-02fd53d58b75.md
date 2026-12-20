# Hail Caesar

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F0C7235D61A91D9F`
> Repository: Gems52/deadface-ctf-2026-writeups
> Original path: writeups/crypto/hail-caesar.md
> Source: https://github.com/Gems52/deadface-ctf-2026-writeups/blob/ea9f891a7b86244656e60ddbad81cf3c8d8fe231/writeups/crypto/hail-caesar.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** Unknown
**Difficulty:** 

## Description

A faculty member at "Night Veil University" wrote a password hint on a sticky note stuck to their monitor. The note shows a doodle of a dog and a line of scrambled text. The challenge says the password is the dog's name, and asks for a submission as deadface{dog's name}. The sticky note photographed on the victim's monitor.*

## Concept

A faculty member at "Night Veil University" wrote a password hint on a sticky note stuck to their monitor. The note shows a doodle of a dog and a line of scrambled text. The challenge says the password is the dog's name, and asks for a submission as deadface{dog's name}. The sticky note photographed on the victim's monitor.*

## Objective

Reproduce the documented solution for Hail Caesar and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Step 2: Decode with ROT13
- Flag

## Tools

python

## Phases

### exploitation: Step 2: Decode with ROT13

ROT13 shifts each letter 13 places forward in the alphabet (and wraps around from Z back to A): This can also be verified by hand, letter by letter: Z→M, l→y, q→d, b→o, t→g (spelling "My dog"), and so on. Every letter simply moves 13 positions through the alphabet.

```python
import codecs
s = "Zl qbt'f anzr vf Srgpu"
print(codecs.decode(s, 'rot13'))
```

**Expected:** My dog's name is Fetch

### flag_recovery: Flag

← Back to index

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `Gems52/deadface-ctf-2026-writeups`
- Path: `writeups/crypto/hail-caesar.md`
- Commit: `ea9f891a7b86244656e60ddbad81cf3c8d8fe231`
- URL: https://github.com/Gems52/deadface-ctf-2026-writeups/blob/ea9f891a7b86244656e60ddbad81cf3c8d8fe231/writeups/crypto/hail-caesar.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
