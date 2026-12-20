# Th3Jackers CTF 2015: OHSHIT

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-601A0F42907F2715`
> Repository: ctfs/write-ups-2015
> Original path: th3jackers-ctf-2015/crypto/cry100/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/th3jackers-ctf-2015/crypto/cry100/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Th 3 Jackers CTF 2015
**Difficulty:** 

## Description

by polym We are given a binary and a Readme, called crypto.txt and are instructed to use the binary to decode the message: 019t-0-080-3-1b-19t-25z-080-03f-8j-1b-12n-12n We first call crypto without any parameters: So we enter a parameter a and see, that the output is the decrypted character sequence for this char: Because this matches one of our encode character sequences, we will run the binary with every lower/uppercase character as well as number and special character we can think of: The resulting coding table is here. We are decoding the given ciphertext 019t-0-080-3-1b-19t-25z-080-03f-8j-1b-12n-12 using the coding table and get S-0-.-3-a-s-y-.-c-h-a-l-l. Removing all dashes (-) and we

## Concept

by polym We are given a binary and a Readme, called crypto.txt and are instructed to use the binary to decode the message: 019t-0-080-3-1b-19t-25z-080-03f-8j-1b-12n-12n We first call crypto without any parameters: So we enter a parameter a and see, that the output is the decrypted character sequence for this char: Because this matches one of our encode character sequences, we will run the binary with every lower/uppercase character as well as number and special character we can think of: The resulting coding table is here. We are decoding the given ciphertext 019t-0-080-3-1b-19t-25z-080-03f-8j-1b-12n-12 using the coding table and get S-0-.-3-a-s-y-.-c-h-a-l-l. Removing all dashes (-) and we

## Objective

Reproduce the documented solution for Th3Jackers CTF 2015: OHSHIT and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Phases

### analysis: Write-up

by polym We are given a binary and a Readme, called crypto.txt and are instructed to use the binary to decode the message: 019t-0-080-3-1b-19t-25z-080-03f-8j-1b-12n-12n We first call crypto without any parameters: So we enter a parameter a and see, that the output is the decrypted character sequence for this char: Because this matches one of our encode character sequences, we will run the binary with every lower/uppercase character as well as number and special character we can think of: The res

```bash
./crypto
Enter the fucking argument
```

### analysis: Write-up (command 2)

by polym We are given a binary and a Readme, called crypto.txt and are instructed to use the binary to decode the message: 019t-0-080-3-1b-19t-25z-080-03f-8j-1b-12n-12n We first call crypto without any parameters: So we enter a parameter a and see, that the output is the decrypted character sequence for this char: Because this matches one of our encode character sequences, we will run the binary with every lower/uppercase character as well as number and special character we can think of: The res

```bash
./crypto a
Crypted text: 1b
```

### analysis: Write-up (command 3)

by polym We are given a binary and a Readme, called crypto.txt and are instructed to use the binary to decode the message: 019t-0-080-3-1b-19t-25z-080-03f-8j-1b-12n-12n We first call crypto without any parameters: So we enter a parameter a and see, that the output is the decrypted character sequence for this char: Because this matches one of our encode character sequences, we will run the binary with every lower/uppercase character as well as number and special character we can think of: The res

Documented artifact:
for i in {{A..z},{0..9},.}; do echo -n "[$i]: "; ./crypto $i; done

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `th3jackers-ctf-2015/crypto/cry100/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/th3jackers-ctf-2015/crypto/cry100/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
