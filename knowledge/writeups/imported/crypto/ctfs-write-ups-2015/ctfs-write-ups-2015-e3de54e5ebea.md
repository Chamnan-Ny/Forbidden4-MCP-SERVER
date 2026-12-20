# IBTeam Blackvalentine CTF 2015: Crypto1 100

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FD21C1A6FBB43F26`
> Repository: ctfs/write-ups-2015
> Original path: ibteam-blackvalentine-ctf-2015/crypto/crypto-1/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/ibteam-blackvalentine-ctf-2015/crypto/crypto-1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** Ibteam Blackvalentine CTF 2015
**Difficulty:** 

## Description

by unicornsasfuel The hint suggests that the ciphertexts are related. Ciphertext #1 is very clearly just backwards, giving us the text: Ciphertext #2 is a simple substitution cipher: With some resemblance to the letter patterns and word lengths of the line: Ciphertext #3 is clearly 1337-speak. Applying the original Lewis Caroll line: Ciphertext #4 is navajo code, and translates to: Putting the lines in the order they appear in the original poem, we get: NOTE: As this was solved after the CTF ended, it's not clear if this reassembled poem was the flag or not, but this at least provides the steps to decrypting the ciphertexts.

## Concept

by unicornsasfuel The hint suggests that the ciphertexts are related. Ciphertext #1 is very clearly just backwards, giving us the text: Ciphertext #2 is a simple substitution cipher: With some resemblance to the letter patterns and word lengths of the line: Ciphertext #3 is clearly 1337-speak. Applying the original Lewis Caroll line: Ciphertext #4 is navajo code, and translates to: Putting the lines in the order they appear in the original poem, we get: NOTE: As this was solved after the CTF ended, it's not clear if this reassembled poem was the flag or not, but this at least provides the steps to decrypting the ciphertexts.

## Objective

Reproduce the documented solution for IBTeam Blackvalentine CTF 2015: Crypto1 100 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Phases

### analysis: Write-up

by unicornsasfuel The hint suggests that the ciphertexts are related. Ciphertext #1 is very clearly just backwards, giving us the text: Ciphertext #2 is a simple substitution cipher: With some resemblance to the letter patterns and word lengths of the line: Ciphertext #3 is clearly 1337-speak. Applying the original Lewis Caroll line: Ciphertext #4 is navajo code, and translates to: Putting the lines in the order they appear in the original poem, we get: NOTE: As this was solved after the CTF end

Documented artifact:
qll mi/|\sey wa? the F||?,An|] |he RJ& <>utg|2abe,

**Expected:** "Beware the ARPANET, my son; The bits that byte,"
...
"Beware the Jabberwock, my son! The jaws that bite, the claws that catch!"
...
"Twas brillig, and the slithy toves did gyre and gimble in the wabe"
...
"TWAS BRILLIG, AND THE PROTOCOLS DID USER-SERVER IN THE WABE"
...
"All mimsy were the borogoves, and the mome raths outgrabe"
...
all mimsey was the (AR)?, and the (RJG)? outgrabe,
...
THEY HEADSTHAT SCRATCH
...
"Twas brillig, and the protocols did user-server in the wabe
all mimsey was the AR, and the RJG outgrabe,
Beware the ARPANET my son; the bits that byte, they heads that scratch"

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `ibteam-blackvalentine-ctf-2015/crypto/crypto-1/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/ibteam-blackvalentine-ctf-2015/crypto/crypto-1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
