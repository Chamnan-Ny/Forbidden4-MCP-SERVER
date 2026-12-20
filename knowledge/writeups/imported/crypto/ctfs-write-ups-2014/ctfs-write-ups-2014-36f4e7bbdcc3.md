# Plaid CTF 2014: parlor

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8E6AD050AAB8B8CB`
> Repository: ctfs/write-ups-2014
> Original path: plaid-ctf-2014/parlor/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/plaid-ctf-2014/parlor/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** Plaid CTF 2014
**Difficulty:** 

## Description

Source code for this challenge, released after the CTF

## Concept

Source code for this challenge, released after the CTF

## Objective

Reproduce the documented solution for Plaid CTF 2014: parlor and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

netcat

## Phases

### analysis: Write-up

(TODO)

```bash
nc {target_ip} 4321
/------------------------------------------------------------------------------\
| Welcome to the betting parlor!                                               |
|                                                                              |
| We implement State of the Art cryptography to give you the fairest and most  |
| exciting betting experience!                                                 |
|                                                                              |
| Here's how it works: we both pick a nonce, you tell us odds, and you give us |
| some money.                                                                  |
| If md5(our number + your number) % odds == 0, you win bet amount*odds.       |
| UPDATE: IF YOU DIDN'T REALIZE IT, WE DO INCLUDE A NEWLINE AT THE END OF YOUR |
| NUMBER. SORRY FOR THE INCONVENIENCE. THANK YOU FOR USING PARLOR              |
| Otherwise, we get your money! We're even so nice, we gave you $1000 to start.|
|                                                                              |
| If you don't trust us, we will generate a new nonce, and reveal the old nonce|
| to you, so you can verify all of our results!                                |
|                                                                              |
| (Oh, and if you win a billion dollars, we'll give you a flag.)               |
\______________________________________________________________________________/

====================
  1) set your odds
  2) set your bet
  3) play a round
  4) get balance
  5) reveal nonce
  6) quit
====================
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `plaid-ctf-2014/parlor/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/plaid-ctf-2014/parlor/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
