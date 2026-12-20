# Internetwache CTF 2016 : Crypto-Pirat

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2452D2FF8929438A`
> Repository: ctfs/write-ups-2016
> Original path: internetwache-ctf-2016/crypto/crypto-pirat-50/README.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/internetwache-ctf-2016/crypto/crypto-pirat-50/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** Internetwache CTF 2016
**Difficulty:** 

## Description

by LosFuzzys Given was a text-file with the following content: ♆ - Neptun ... planet 8 ♇ - Pluto ... planet 9 ♀ - Venus ... planet 2 ⊕ - Earth ... planet 3 This gave us the following numbers: TAPIR looks like to be an OTP based crypto system, so with only one message this looked like a dead end. But since TAPIR is an anagram of the word PIRAT (from the challenge name) we assumed to be on the right path, and gave it a closer loook. Before applying OTP (from the agents codebook), TAPIR uses a decoding via the following substituion table: Mind the fact that some characters are mapped to a single digit, while others are mapped to two digits. Some quick python did the job ... ... and since luckil

## Concept

by LosFuzzys Given was a text-file with the following content: ♆ - Neptun ... planet 8 ♇ - Pluto ... planet 9 ♀ - Venus ... planet 2 ⊕ - Earth ... planet 3 This gave us the following numbers: TAPIR looks like to be an OTP based crypto system, so with only one message this looked like a dead end. But since TAPIR is an anagram of the word PIRAT (from the challenge name) we assumed to be on the right path, and gave it a closer loook. Before applying OTP (from the agents codebook), TAPIR uses a decoding via the following substituion table: Mind the fact that some characters are mapped to a single digit, while others are mapped to two digits. Some quick python did the job ... ... and since luckil

## Objective

Reproduce the documented solution for Internetwache CTF 2016 : Crypto-Pirat and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

python, file

## Phases

### analysis: Write-up

by LosFuzzys Given was a text-file with the following content: ♆ - Neptun ... planet 8 ♇ - Pluto ... planet 9 ♀ - Venus ... planet 2 ⊕ - Earth ... planet 3 This gave us the following numbers: TAPIR looks like to be an OTP based crypto system, so with only one message this looked like a dead end. But since TAPIR is an anagram of the word PIRAT (from the challenge name) we assumed to be on the right path, and gave it a closer loook. Before applying OTP (from the agents codebook), TAPIR uses a deco

Documented artifact:
♆♀♇♀♆ ♇♇♀♆⊕ ♇♀♇♀♆ ♇♆♇♆⊕ ♆♇♆♇♇ ♀♆♇♆⊕ ♆♇♆♇♆ ♇♆♇♆⊕ ♆♇♇♀♇ ♀♆⊕♇♀ ♆⊕♇♀♆ ⊕♆♇♆♇
 ♇♀♆♇♆ ⊕♇♀♇♀ ♆⊕♆♇♆ ♇♆♇♇♀ ♆⊕♆♇♆ ♇♆♇♆⊕ ♆♇♆♇♆ ♇♆⊕♇♀ ♆♇♇♀♆ ♇♆⊕♇♀ ♆♇♆♇♇ ♀♆⊕♆♇
 ♆♇♇♀♇ ♀♇♀♆⊕ ♆♇♆♇♇ ♀♆⊕♇♀ ♇♀♆♇♆ ⊕♆♇♇♀ ♆⊕♇♀♆ ♇♇♀♇♀ ♆⊕♆♇♆ ♇♆♇♆♇ ♆⊕♇♀♆ ♇♇♀♆♇
 ♆⊕♇♀♆ ♇♆♇♇♀ ♆⊕♆♇♆ ♇♇♀♇♀ ♇♀♆⊕♇ ♀♆♇♆♇ ♆⊕♇♀♇ ♀♇♀♆⊕ ♇♀♇♀♆ ♇♆♇♆⊕ ♆♇♆♇♆ ♇♆⊕♆♇
 ♇♀♇♀♆ ⊕♆♇♆♇ ♆♇♆♇♇ ♀♆⊕♇♀ ♇♀♆♇♆ ♇♆⊕♆♇ ♆♇♆♇♇ ♀♇♀♆⊕ ♆♇♆♇♆ ♇♆⊕♆♇ ♇♀♆♇♆ ♇♆⊕♆♇
 ♆♇♆♇♆ ♇♆♇♆⊕ ♆♇♇♀♇ ♀♆⊕♇♀ ♇♀♆♇♆ ⊕♆♇♆⊕ ♆♇♆♇♇ ♀♇♀♇♀ ♆⊕♇♀♆ ♇♇♀♆♇ ♆⊕♇♀♇ ♀♆♇♆♇
 ♆♇♆⊕♇ ♀♆♇♆⊕ ♇♀♇♀♆ ♇♆♇♆⊕ ♆♇♆♇♆ ♇♆⊕♇♀ ♆♇♆♇♇ ♀♆⊕♆♇ ♆⊕♇♀♇ ♀♇♀♆⊕ ♆♇♇♀♆ ♇♆⊕♆♇
 ♇♀♇♀♇ ♀♆⊕♆♇ ♇♀♇♀♆ ♇♆⊕♆♇ ♆♇♇♀♆ ⊕♇♀♆♇ ♆♇♆♇♇ ♀♆⊕♇♀ ♆♇♆♇♆ ♇♇♀♆⊕ ♇♀♆♇♆ ♇♆♇♇♀
 ♆⊕♇♀♆ ♇♆♇♆♇ ♇♀♆⊕♇ ♀♆♇♆♇ ♆♇♇♀♆ ⊕♇♀♆♇ ♆♇♆♇♇ ♀

**Expected:** -.- --.. ..-. .... .-- - - ..-. -- ...- ... ... -.-. -..- ..--- ..- --. .- -.-- .... -.-. -..-
..--- -.. --- --.. ... .-- ....- --.. ...-- ... .-.. ..... .-- --. . ..--- -.-. --... -. --.. ...
-..- . --- .-. .--- .--. ..- -...- -...- -...- -...- -...- -...-
...
KZFHWTTFMVSSCX2UGAYHCX2DOZSW4Z3SL5WGE2C7NZSXEORJPU

### analysis: Write-up (command 2)

by LosFuzzys Given was a text-file with the following content: ♆ - Neptun ... planet 8 ♇ - Pluto ... planet 9 ♀ - Venus ... planet 2 ⊕ - Earth ... planet 3 This gave us the following numbers: TAPIR looks like to be an OTP based crypto system, so with only one message this looked like a dead end. But since TAPIR is an anagram of the word PIRAT (from the challenge name) we assumed to be on the right path, and gave it a closer loook. Before applying OTP (from the agents codebook), TAPIR uses a deco

Documented artifact:
82928 99283 92928 98983 89899 28983 89898 98983 89929 28392 83928 38989 92898 39292 83898 98992
 83898 98983 89898 98392 89928 98392 89899 28389 89929 29283 89899 28392 92898 38992 83928 99292
 83898 98989 83928 99289 83928 98992 83898 99292 92839 28989 83929 29283 92928 98983 89898 98389
 92928 38989 89899 28392 92898 98389 89899 29283 89898 98389 92898 98389 89898 98983 89929 28392
 92898 38983 89899 29292 83928 99289 83929 28989 89839 28983 92928 98983 89898 98392 89899 28389
 83929 29283 89928 98389 92929 28389 92928 98389 89928 39289 89899 28392 89898 99283 92898 98992
 83928 98989 92839 28989 89928 39289 89899 2

**Expected:** -.- --.. ..-. .... .-- - - ..-. -- ...- ... ... -.-. -..- ..--- ..- --. .- -.-- .... -.-. -..-
..--- -.. --- --.. ... .-- ....- --.. ...-- ... .-.. ..... .-- --. . ..--- -.-. --... -. --.. ...
-..- . --- .-. .--- .--. ..- -...- -...- -...- -...- -...- -...-
...
KZFHWTTFMVSSCX2UGAYHCX2DOZSW4Z3SL5WGE2C7NZSXEORJPU

### analysis: Write-up (command 3)

by LosFuzzys Given was a text-file with the following content: ♆ - Neptun ... planet 8 ♇ - Pluto ... planet 9 ♀ - Venus ... planet 2 ⊕ - Earth ... planet 3 This gave us the following numbers: TAPIR looks like to be an OTP based crypto system, so with only one message this looked like a dead end. But since TAPIR is an anagram of the word PIRAT (from the challenge name) we assumed to be on the right path, and gave it a closer loook. Before applying OTP (from the agents codebook), TAPIR uses a deco

```python
tapirDecoded = ''
while len(clist) > 0:
    c = clist.pop(0)
    if len(clist) = 5:
        c2 = clist.pop(0)
        char = tapir[c + c2]
    else:
        char = tapir[c]
    if char not in blacklist:  # Control chars are not relevant
        tapirDecoded += char
    if char == 'ZwR':  # 'Zwr' is 'Zwischenraum'
        tapirDecoded += ' '

print tapirDecoded
```

**Expected:** -.- --.. ..-. .... .-- - - ..-. -- ...- ... ... -.-. -..- ..--- ..- --. .- -.-- .... -.-. -..-
..--- -.. --- --.. ... .-- ....- --.. ...-- ... .-.. ..... .-- --. . ..--- -.-. --... -. --.. ...
-..- . --- .-. .--- .--. ..- -...- -...- -...- -...- -...- -...-
...
KZFHWTTFMVSSCX2UGAYHCX2DOZSW4Z3SL5WGE2C7NZSXEORJPU

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `internetwache-ctf-2016/crypto/crypto-pirat-50/README.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/internetwache-ctf-2016/crypto/crypto-pirat-50/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
