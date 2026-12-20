# DEFKTHON CTF: Crypto 100

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C1C2E7308653D56D`
> Repository: ctfs/write-ups-2014
> Original path: defkthon-ctf/crypto-100/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/defkthon-ctf/crypto-100/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** Defkthon CTF
**Difficulty:** 

## Description

During the CTF, a hint for this challenge was provided: [Crypto 100] Clue: Vinegar Since this is crypto challenge, the clue could be an indication that this is a Vigenère cipher. Let’s fire up a Windows VM, open Cryptool 1, enter the ciphertext ucoizsbtkxhtadcg, and do some analysis. Go to _Analysis_ → _Symmetric Encryption (Classic)_ → _Vigenère (Analysis according to Schroedel…)_ and click _Start analysis_. The analysis takes a few minutes. Once it’s finished, click _Show analysis results_, and exactly 9011 possible encryption keys and deciphered texts are presented: At this point I guessed that either the encryption key or the deciphered text would contain FLAG so I searched the result se

## Concept

During the CTF, a hint for this challenge was provided: [Crypto 100] Clue: Vinegar Since this is crypto challenge, the clue could be an indication that this is a Vigenère cipher. Let’s fire up a Windows VM, open Cryptool 1, enter the ciphertext ucoizsbtkxhtadcg, and do some analysis. Go to _Analysis_ → _Symmetric Encryption (Classic)_ → _Vigenère (Analysis according to Schroedel…)_ and click _Start analysis_. The analysis takes a few minutes. Once it’s finished, click _Show analysis results_, and exactly 9011 possible encryption keys and deciphered texts are presented: At this point I guessed that either the encryption key or the deciphered text would contain FLAG so I searched the result se

## Objective

Reproduce the documented solution for DEFKTHON CTF: Crypto 100 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Phases

### analysis: Write-up

During the CTF, a hint for this challenge was provided: [Crypto 100] Clue: Vinegar Since this is crypto challenge, the clue could be an indication that this is a Vigenère cipher. Let’s fire up a Windows VM, open Cryptool 1, enter the ciphertext ucoizsbtkxhtadcg, and do some analysis. Go to _Analysis_ → _Symmetric Encryption (Classic)_ → _Vigenère (Analysis according to Schroedel…)_ and click _Start analysis_. The analysis takes a few minutes. Once it’s finished, click _Show analysis results_, an

Documented artifact:
CrypTool: Ciphertext-only analysis according to Schroedel against Vigenère cipher
Time needed to perform analysis:758 seconds
Length of analyzed ciphertext: 16 characters
Keyword language(s): English
Ciphertext language: English

Ciphertext:
UCOIZSBTKXHTADCG

…

**Expected:** Show analysis results_, and exactly 9011 possible encryption keys and deciphered texts are presented: At this point I guessed that either the encryption key or the deciphered text would contain FLAG so I searched the result set for that.

### analysis: Write-up (command 2)

During the CTF, a hint for this challenge was provided: [Crypto 100] Clue: Vinegar Since this is crypto challenge, the clue could be an indication that this is a Vigenère cipher. Let’s fire up a Windows VM, open Cryptool 1, enter the ciphertext ucoizsbtkxhtadcg, and do some analysis. Go to _Analysis_ → _Symmetric Encryption (Classic)_ → _Vigenère (Analysis according to Schroedel…)_ and click _Start analysis_. The analysis takes a few minutes. Once it’s finished, click _Show analysis results_, an

```bash
grep -B3 'FLAGIS' results.txt
114. Possible key:
PROCRASTINATIONS
Found cleartext:
FLAGISJACKHASPPO
--
418. Possible key:
PROCRASTINATING
Found cleartext:
FLAGISJACKHASQWR
--
419. Possible key:
PROCRASTINATION
Found cleartext:
FLAGISJACKHASPPR
--
420. Possible key:
PROCRASTINATORS
Found cleartext:
FLAGISJACKHAMMKR
--
836. Possible key:
PROCRASTINATED
Found cleartext:
FLAGISJACKHAWANP
--
837. Possible key:
PROCRASTINATES
Found cleartext:
FLAGISJACKHAWLNP
--
838. Possible key:
PROCRASTINATOR
Found cleartext:
FLAGISJACKHAMMNP
--
1493. Possible key:
PROCRASTINATE
Found cleartext:
FLAGISJACKHAWOLS
```

**Expected:** Show analysis results_, and exactly 9011 possible encryption keys and deciphered texts are presented: At this point I guessed that either the encryption key or the deciphered text would contain FLAG so I searched the result set for that.

### analysis: Write-up (command 3)

During the CTF, a hint for this challenge was provided: [Crypto 100] Clue: Vinegar Since this is crypto challenge, the clue could be an indication that this is a Vigenère cipher. Let’s fire up a Windows VM, open Cryptool 1, enter the ciphertext ucoizsbtkxhtadcg, and do some analysis. Go to _Analysis_ → _Symmetric Encryption (Classic)_ → _Vigenère (Analysis according to Schroedel…)_ and click _Start analysis_. The analysis takes a few minutes. Once it’s finished, click _Show analysis results_, an

Documented artifact:
420. Possible key:
PROCRASTINATORS
Found cleartext:
FLAGISJACKHAMMKR

**Expected:** Show analysis results_, and exactly 9011 possible encryption keys and deciphered texts are presented: At this point I guessed that either the encryption key or the deciphered text would contain FLAG so I searched the result set for that.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `defkthon-ctf/crypto-100/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/defkthon-ctf/crypto-100/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
