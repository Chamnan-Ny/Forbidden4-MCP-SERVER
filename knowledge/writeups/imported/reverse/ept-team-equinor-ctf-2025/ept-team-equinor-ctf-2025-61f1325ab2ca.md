# Flagchecker Writeup - Team B00S

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E80205D7F1E75316`
> Repository: ept-team/equinor-ctf-2025
> Original path: writeups/reversing/FlagChecker/B00S/README.md
> Source: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/reversing/FlagChecker/B00S/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `obfuscation`
**Platform:** Equinor CTF 2025
**Difficulty:** 

## Description

Public equinor ctf 2025 write-up for Flagchecker Writeup - Team B00S.

## Concept

Public equinor ctf 2025 write-up for Flagchecker Writeup - Team B00S.

## Objective

Reproduce the documented solution for Flagchecker Writeup - Team B00S and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```c
printf("Please enter your flag:\n> ");
__isoc99_scanf("%[^\n]s", s);
v3 = strlen(s);
encode(s, s1, v3);
if ( !strcmp(s1, "<REDACTED_FLAG>") )
    puts("CORRECT!");
else
    puts("WRONG!");
return 0;
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```c
for ( i = 0; ; ++i )
    {
    result = i;
    if ( (int)i >= a3 )
        break;
    if ( *(char *)((int)i + a1)  90 )
        *(_BYTE *)((int)i + a2) = *(_BYTE *)((int)i + a1);
    else
        *(_BYTE *)((int)i + a2) = (int)(*(char *)((int)i + a1) - 65 + i + 17) % 26 + 65;
    }
return result;
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
Encoded first part of the flag: VHM
i = 0
E -> 69 - 65 = 4 + 0 + 17 = 21 % 26 = 21 + 65 = 86 -> V
i = 1
P -> 80 - 65 = 15 + 1 + 17 = 33 % 26 = 7 + 65 = 72 -> H
i = 2
T -> 84 - 65 = 19 + 2 + 17 = 38 % 26 = 12 + 65 = 77 -> M

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
def decode(ct):
    out = []
    for i,ch in enumerate(ct):
        if 'A' <= ch <= 'Z':
            x = (ord(ch)-65 - (i + 17)) % 26
            out.append(chr(x + 65))
        else:
            out.append(ch)
    return "".join(out)

decode("<REDACTED_FLAG>")
```

## Source

- Repository: `ept-team/equinor-ctf-2025`
- Path: `writeups/reversing/FlagChecker/B00S/README.md`
- Commit: `98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d`
- URL: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/reversing/FlagChecker/B00S/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
