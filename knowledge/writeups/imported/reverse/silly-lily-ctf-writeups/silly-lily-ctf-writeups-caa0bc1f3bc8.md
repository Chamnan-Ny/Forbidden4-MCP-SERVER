# Reverse

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-51AC87EA741A212B`
> Repository: silly-lily/CTF-Writeups
> Original path: 2025_SANS_Holiday_Hack/Act2/Reverse/README.md
> Source: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2025_SANS_Holiday_Hack/Act2/Reverse/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** 2025 SANS Holiday Hack
**Difficulty:** 

## Description

Kevin in the Retro Store needs help rewinding tech and going in reverse. Extract the flag and enter it here. Difficulty: 2 Kevin* Hello, I'm Kevin (though past friends have referred to me as 'Heavy K'). If you ever hear any one say that philosophy is a useless college degree, don't believe them; it's not. I've arrived where I am at because of it. It just made the path more interesting. I have more hobbies than I can keep up with, including Amateur Astronomy, Shortwave Radio, and retro-gaming. Things like backyard observances of distant galaxies, non-internet involved, around the world communications, and those who program for the Atari 2600 still invoke degrees of awe for me. One of the most

## Concept

Reproduce the documented solution for Reverse and recover the flag.

## Objective

Reproduce the documented solution for Reverse and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 0/1 snippets parsed; none executed.

## Indicators

- login.bas
- Answer

## Tools

file

## Phases

### analysis: `login.bas`

The challenge file login.bas loops through each character of the encoded flag ENC_FLAG, converts it to ASCII, XORs it with 7, converts it back to a character, and appends it to the decoded flag:

Documented artifact:
10 REM *** COMMODORE 64 SECURITY SYSTEM ***
20 ENC_PASS$ = "D13URKBT"
30 ENC_FLAG$ = "DSA|auhts*wkfi=dhjwubtthut+dhhkfis+hnkz" ' old "DSA|qnisf`bX_huXariz"
40 INPUT "ENTER PASSWORD: "; PASS$
50 IF LEN(PASS$) <> LEN(ENC_PASS$) THEN GOTO 90
60 FOR I = 1 TO LEN(PASS$)
70 IF CHR$(ASC(MID$(PASS$,I,1)) XOR 7) <> MID$(ENC_PASS$,I,1) THEN GOTO 90
80 NEXT I
85 FLAG$ = "" : FOR I = 1 TO LEN(ENC_FLAG$) : FLAG$ = FLAG$ + CHR$(ASC(MID$(ENC_FLAG$,I,1)) XOR 7) : NEXT I : PRINT FLAG$
90 PRINT "ACCESS DENIED"
100 END

### analysis: Answer

<REDACTED_FLAG> We can write a bash script to XOR every character in the encrypted flag with 7. The output is the answer: Kevin* Excellent work! You've just demonstrated one of the most valuable skills in cybersecurity - the ability to think like the original programmer and unravel their logic without needing to execute a single line of code.

```bash
#!/bin/bash

enc="DSA|auhts*wkfi=dhjwubtthut+dhhkfis+hnkz"
out=""

for ((i=0; i<${#enc}; i++)); do
    c=$(printf "%d" "'${enc:$i:1}")
    xor=$(( c ^ 7 ))
    out+=$(printf "\\$(printf '%03o' $xor)")
echo "$out"
```

**Expected:** output is the answer: Kevin* Excellent work! You've just demonstrated one of the most valuable skills in cybersecurity - the ability to think like the original programmer and unravel their logic without needing to execute a single line of code.

## Source

- Repository: `silly-lily/CTF-Writeups`
- Path: `2025_SANS_Holiday_Hack/Act2/Reverse/README.md`
- Commit: `052e8f003ca8db06134b81e7b776fc086280b930`
- URL: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2025_SANS_Holiday_Hack/Act2/Reverse/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
