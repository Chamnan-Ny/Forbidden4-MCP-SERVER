# rotation picoCTF 2023 Solution - picoctf 2023 rotation

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BDD5195F77A53D98`
> Repository: url/picoctfsolutions-com-bff6a36f70
> Original path: https://picoctfsolutions.com/picoctf-2023-rotation
> Source: https://picoctfsolutions.com/picoctf-2023-rotation
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A single text file contains an encrypted string; the challenge name hints at a Caesar/ROT-style cipher. Discover the shift that restores the flag.

## Concept

A single text file contains an encrypted string; the challenge name hints at a Caesar/ROT-style cipher. Discover the shift that restores the flag.

## Objective

Apply the documented picoctf 2023 rotation technique when a challenge shows the same pattern.

## Prerequisites

- ROT / Caesar CipherDecode Caesar-shifted and ROT-encoded text. Drag the shift slider or scan all 26 rotations at once. Cipher Identifier & Auto-DecoderPaste any ciphertext and the tool auto-runs every common decoder (base64, hex, Morse, ROT, Atbash, Bacon, binary, decimal, URL) and ranks the results by English-likeness.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A single text file contains an encrypted string; the challenge name hints at a Caesar/ROT-style cipher. Discover the shift that restores the flag.
- picoctf 2023 rotation

## Tools

python, file

## Phases

### analysis: Recognize picoctf 2023 rotation

A single text file contains an encrypted string; the challenge name hints at a Caesar/ROT-style cipher. Discover the shift that restores the flag.

### exploitation: picoctf 2023 rotation

Apply the documented picoctf 2023 rotation technique with challenge-specific parameters and inspect the result.

```bash
cat
 encrypted.txt
```

### analysis: picoctf 2023 rotation (implementation 2)

Apply the documented picoctf 2023 rotation technique with challenge-specific parameters and inspect the result.

```python
python3 
-
 <<
'PY'

from
 pathlib 
import
 Path

cipher 
=
 Path(
'encrypted.txt'
).read_text().strip()

for
 shift 
in
 range
(
1
, 
26
):

    plain 
=
 []

    for
 ch 
in
 cipher:

        if
 'a'
 <=
 ch 
<=
 'z'
:

            plain.append(
chr
((
ord
(ch) 
-
 97
 -
 shift) 
%
 26
 +
 97
))

        elif
 'A'
 <=
 ch 
<=
 'Z'
:

            plain.append(
chr
((
ord
(ch) 
-
 65
 -
 shift) 
%
 26
 +
 65
))

        else
:

            # digits, braces, underscores, punctuation pass through unchanged

            plain.append(ch)

    line 
=
 ''
.join(plain)

    if
 line.lower().startswith(
'picoctf'
):

        print
(
f
'shift 
{
shift
}
: 
{
line
}
'
)

PY
```

## Source

- Repository: `url/picoctfsolutions-com-bff6a36f70`
- Path: `https://picoctfsolutions.com/picoctf-2023-rotation`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2023-rotation

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
