# Cyber Security Challenge 2015: Guess the Algorithm

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-980204F97258421A`
> Repository: ctfs/write-ups-2015
> Original path: cyber-security-challenge-2015/cryptography/guess-the-algorithm/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/cyber-security-challenge-2015/cryptography/guess-the-algorithm/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** Cyber Security Challenge 2015
**Difficulty:** 

## Description

Category: Cryptography Points: 15 Description: When will they finally learn to hash passwords! Another Fortune 500 company breached… Can you recover the password? Unfortunately we don’t have any information on the hashing algorithm… Hash: 06f8aa28b9237866e3e289f18ade19e1736d809d

## Concept

Category: Cryptography Points: 15 Description: When will they finally learn to hash passwords! Another Fortune 500 company breached… Can you recover the password? Unfortunately we don’t have any information on the hashing algorithm… Hash: 06f8aa28b9237866e3e289f18ade19e1736d809d

## Objective

Reproduce the documented solution for Cyber Security Challenge 2015: Guess the Algorithm and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

file, john

## Phases

### analysis: Write-up

Let’s save the hash to a file and fire up John the Ripper: That first warning is what the challenge description hinted at: this is a LinkedIn hash. The above command already gave us the solution, but just to make sure we recover the expected password, let’s explicitly tell john to use the raw-sha1-linkedin format: The username is ? and the password is jrahyn+.

```bash
echo '06f8aa28b9237866e3e289f18ade19e1736d809d' > hash.txt

john hash.txt
Warning: detected hash type "raw-sha1", but the string is also recognized as "raw-sha1-linkedin"
Use the "--format=raw-sha1-linkedin" option to force loading these as that type instead
Warning: detected hash type "raw-sha1", but the string is also recognized as "raw-sha"
Use the "--format=raw-sha" option to force loading these as that type instead
Warning: detected hash type "raw-sha1", but the string is also recognized as "raw-sha1-ng"
Use the "--format=raw-sha1-ng" option to force loading these as that type instead
Loaded 1 password hash (Raw SHA-1 [128/128 SSE2 intrinsics 4x])
guesses: 0  time: 0:00:00:36 0.00% (3)  c/s: 12146K  trying: slwerat - slweras
jrahyn+          (?)
guesses: 1  time: 0:00:00:37 DONE (Thu Mar  5 05:47:17 2015)  c/s: 12159K  trying: jrahyn+ - jrahyni
Use the "--show" option to display all of the cracked passwords reliably
```

### analysis: Write-up (command 2)

Let’s save the hash to a file and fire up John the Ripper: That first warning is what the challenge description hinted at: this is a LinkedIn hash. The above command already gave us the solution, but just to make sure we recover the expected password, let’s explicitly tell john to use the raw-sha1-linkedin format: The username is ? and the password is jrahyn+.

```bash
john --format=raw-sha1-linkedin hash.txt
Loaded 1 password hash (Raw SHA-1 LinkedIn [128/128 SSE2 intrinsics 4x])
jrahyn+          (?)
guesses: 1  time: 0:00:00:36 DONE (Thu Mar  5 05:51:29 2015)  c/s: 12531K  trying: jrahyn+ - jrahyni
Use the "--show" option to display all of the cracked passwords reliably

john --show hash.txt
?:jrahyn+

1 password hash cracked, 0 left
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `cyber-security-challenge-2015/cryptography/guess-the-algorithm/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/cyber-security-challenge-2015/cryptography/guess-the-algorithm/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
