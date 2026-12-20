# Hashing Crypto 101

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-95EDFB78A8E11E09`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Hashing - Crypto 101.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Hashing%20-%20Crypto%20101.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** Unknown
**Difficulty:** 

## Description

Before we start, we need to get some jargon out of the way. Read these, and take in as much as you can. We'll expand on some of them later in the room. Plaintext - Data before encryption or hashing, often text but not always as it could be a photograph or other file instead. Encoding - This is NOT a form of encryption, just a form of data representation like base64 or hexadecimal. Immediately reversible. Hash - A hash is the output of a hash function. Hashing can also be used as a verb, "to hash", meaning to produce the hash value of some data. Brute force - Attacking cryptography by trying every different password or every different key Cryptanalysis - Attacking cryptography by finding a we

## Concept

Before we start, we need to get some jargon out of the way. Read these, and take in as much as you can. We'll expand on some of them later in the room. Plaintext - Data before encryption or hashing, often text but not always as it could be a photograph or other file instead. Encoding - This is NOT a form of encryption, just a form of data representation like base64 or hexadecimal. Immediately reversible. Hash - A hash is the output of a hash function. Hashing can also be used as a verb, "to hash", meaning to produce the hash value of some data. Brute force - Attacking cryptography by trying every different password or every different key Cryptanalysis - Attacking cryptography by finding a we

## Objective

Reproduce the documented solution for Hashing Crypto 101 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Recognising password hashes
- Password Cracking
- Password Cracking (command 2)

## Tools

file, hashcat, john

## Phases

### analysis: Recognising password hashes

Automated hash recognition tools such as https://pypi.org/project/hashID/ exist, but they are unreliable for many formats. For hashes that have a prefix, the tools are reliable. Use a healthy combination of context and tools. If you found the hash in a web application database, it's more likely to be md5 than NTLM. Automated hash recognition tools often get these hash types mixed up, which highlights the importance of learning yourself. Unix style password hashes are very easy to recognise, as t

Documented artifact:
Prefix	Algorithm
$1$	md5crypt, used in Cisco stuff and older Linux/Unix systems
$2$, $2a$, $2b$, $2x$, $2y$	Bcrypt (Popular for web applications)
$6$	sha512crypt (Default for most Linux/Unix systems)

### analysis: Password Cracking

We've already mentioned rainbow tables as a method to crack hashes that don't have a salt, but what if there's a salt involved? You can't "decrypt" password hashes. They're not encrypted. You have to crack the hashes by hashing a large number of different inputs (often rockyou, these are the possible passwords), potentially adding the salt if there is one and comparing it to the target hash. Once it matches, you know what the password was. Tools like Hashcat and John the Ripper are normally used

**Expected:** then
...
like
...
*85208520*

Crack this hash: 9eb7ee7f551d2f0ac684981bd1f1e2fa4a37590199636753efe614d4db30e8e1
...
or https://hashes.com/en/decrypt/hash
`9eb7ee7f551d2f0ac684981bd1f1e2fa4a37590199636753efe614d4db30e8e1:halloween:SHA256PLAIN`  *halloween*
...
[[Upload Vulnerabilities]]

### analysis: Password Cracking (command 2)

We've already mentioned rainbow tables as a method to crack hashes that don't have a salt, but what if there's a salt involved? You can't "decrypt" password hashes. They're not encrypted. You have to crack the hashes by hashing a large number of different inputs (often rockyou, these are the possible passwords), potentially adding the salt if there is one and comparing it to the target hash. Once it matches, you know what the password was. Tools like Hashcat and John the Ripper are normally used

Documented artifact:
*spaceman*
Bored of this yet? Crack this hash: b6b0d451bbf6fed658659a9e7e5598fe
*funforyou* (crackstation)

###  Hashing for integrity checking 

Integrity Checking

Hashing can be used to check that files haven't been changed. If you put the same data in, you always get the same data out. If even a single bit changes, the hash will change a lot. This means you can use it to check that files haven't been modified or to make sure that they have downloaded correctly. You can also use hashing to find duplicate files, if two pictures have the same hash then they are the same picture.
HMACs

HMAC is a method of using a cryptographic hashing function to verify the authenticity and integrity of data. The TryHackMe VPN uses HMAC-SHA512 for message authentication, which you can see in the terminal output. A HMAC can be used to ensure that the person who created the HMAC is who they say they are (authenticity), and that the message hasn’t been modified or corrupted (integr

**Expected:** then
...
like
...
*85208520*

Crack this hash: 9eb7ee7f551d2f0ac684981bd1f1e2fa4a37590199636753efe614d4db30e8e1
...
or https://hashes.com/en/decrypt/hash
`9eb7ee7f551d2f0ac684981bd1f1e2fa4a37590199636753efe614d4db30e8e1:halloween:SHA256PLAIN`  *halloween*
...
[[Upload Vulnerabilities]]

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Hashing - Crypto 101.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Hashing%20-%20Crypto%20101.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
