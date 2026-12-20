# Play Nice

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F37C37C435083F25`
> Repository: Dvd848/CTFs
> Original path: 2021_picoCTF/Play_Nice.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_picoCTF/Play_Nice.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** picoCTF
**Difficulty:** 

## Description

Not all ancient ciphers were so bad... The flag is not in standard format. A Python file was attached.

## Concept

Not all ancient ciphers were so bad... The flag is not in standard format. A Python file was attached.

## Objective

Reproduce the documented solution for Play Nice and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

netcat, python, file, dcode

## Phases

### exploitation: Solution

Let's connect to the attached service: This is a Playfair cipher, as hinted by the title: The Playfair cipher is a manual symmetric encryption technique and was the first literal digram substitution cipher. The technique encrypts pairs of letters (bigrams or digrams), instead of single letters as in the simple substitution cipher and rather more complex Vigenère cipher systems then in use. To decrypt, we form a grid using the alphabet: Then, we work according to the following rules: For each pai

```bash
┌──(user@kali)-[/media/sf_CTFs/pico/Play_Nice]
└─$ nc mercury.picoctf.net 6057
Here is the alphabet: meiktp6yh4wxruavj9no13fb8d027c5glzsq
Here is the encrypted message: y7bcvefqecwfste224508y1ufb21ld
What is the plaintext message?
```

### exploitation: Solution (command 2)

Let's connect to the attached service: This is a Playfair cipher, as hinted by the title: The Playfair cipher is a manual symmetric encryption technique and was the first literal digram substitution cipher. The technique encrypts pairs of letters (bigrams or digrams), instead of single letters as in the simple substitution cipher and rather more complex Vigenère cipher systems then in use. To decrypt, we form a grid using the alphabet: Then, we work according to the following rules: For each pai

Documented artifact:
m e i k t p
6 y h 4 w x
r u a v j 9
n o 1 3 f b
8 d 0 2 7 c
5 g l z s q

### exploitation: Solution (command 3)

Let's connect to the attached service: This is a Playfair cipher, as hinted by the title: The Playfair cipher is a manual symmetric encryption technique and was the first literal digram substitution cipher. The technique encrypts pairs of letters (bigrams or digrams), instead of single letters as in the simple substitution cipher and rather more complex Vigenère cipher systems then in use. To decrypt, we form a grid using the alphabet: Then, we work according to the following rules: For each pai

```bash
┌──(user@kali)-[/media/sf_CTFs/pico/Play_Nice]
└─$ nc mercury.picoctf.net 6057
Here is the alphabet: meiktp6yh4wxruavj9no13fb8d027c5glzsq
Here is the encrypted message: y7bcvefqecwfste224508y1ufb21ld
What is the plaintext message? wd9bukbspdtj7skd3kl8d6oa3f03g0
Congratulations! Here's the flag: <REDACTED_HASH>
```

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_picoCTF/Play_Nice.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_picoCTF/Play_Nice.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
