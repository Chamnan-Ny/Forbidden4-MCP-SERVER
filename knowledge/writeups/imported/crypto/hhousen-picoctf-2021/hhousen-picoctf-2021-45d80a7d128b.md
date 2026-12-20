# It is my Birthday 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-121EF3233AA6C2DD`
> Repository: HHousen/PicoCTF-2021
> Original path: Cryptography/It is my Birthday 2/README.md
> Source: https://github.com/HHousen/PicoCTF-2021/blob/86cc8ef2e07c5e09e8f7ceb4afbd4081a4ae52dc/Cryptography/It%20is%20my%20Birthday%202/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** picoCTF 2021
**Difficulty:** 

## Description

My birthday is coming up again, but I want to have a very exclusive party for only the best cryptologists. See if you can solve my challenge, upload 2 valid PDFs that are different but have the same SHA1 hash. They should both have the same 1000 bytes at the end as the original invite. invite.pdf invite.pdf

## Concept

My birthday is coming up again, but I want to have a very exclusive party for only the best cryptologists. See if you can solve my challenge, upload 2 valid PDFs that are different but have the same SHA1 hash. They should both have the same 1000 bytes at the end as the original invite. invite.pdf invite.pdf

## Objective

Reproduce the documented solution for It is my Birthday 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, file

## Phases

### exploitation: Solution

1. This challenge initially seems extremely difficult if not impossible. The SHAttered collision took the equivalent of 6,500 years of single-CPU computations and 110 years of single-GPU computations for a total cost of approximately $100,000! And this challenge wants us to create our own SHA-1 collision!?! 2. Looking around online does show that people have reduced the cost and complexity of this attack... but all of the current methods still cost tens of thousands of dollars. 3. The following

**Expected:** show that people have reduced the cost and complexity of this attack.

## Source

- Repository: `HHousen/PicoCTF-2021`
- Path: `Cryptography/It is my Birthday 2/README.md`
- Commit: `86cc8ef2e07c5e09e8f7ceb4afbd4081a4ae52dc`
- URL: https://github.com/HHousen/PicoCTF-2021/blob/86cc8ef2e07c5e09e8f7ceb4afbd4081a4ae52dc/Cryptography/It%20is%20my%20Birthday%202/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
