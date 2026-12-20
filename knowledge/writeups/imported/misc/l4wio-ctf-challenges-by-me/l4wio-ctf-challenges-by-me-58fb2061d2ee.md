# cryptowww

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B1674FDEDBB85188`
> Repository: l4wio/CTF-challenges-by-me
> Original path: 0x3004/cryptowww/README.md
> Source: https://github.com/l4wio/CTF-challenges-by-me/blob/9513ec38a93b785b3ba765aff3d9b18023e83b1d/0x3004/cryptowww/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Challenges By Me
**Difficulty:** 

## Description

Hash extension, everyone can see it. But there are filtering, we can not simply put some invalid characters like %80 %00 etc. to extend the plaintext. https://github.com/l4wio/CTF-challenges-by-me/blob/master/0x3004/cryptowww/index.php#L6-L7 But...take a look at how does it work. It sends the params to api.php behind afterwards. And $_GET['HASH'] doesn't get filterd...

## Concept

Hash extension, everyone can see it. But there are filtering, we can not simply put some invalid characters like %80 %00 etc. to extend the plaintext. https://github.com/l4wio/CTF-challenges-by-me/blob/master/0x3004/cryptowww/index.php#L6-L7 But...take a look at how does it work. It sends the params to api.php behind afterwards. And $_GET['HASH'] doesn't get filterd...

## Objective

Reproduce the documented solution for cryptowww and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

https://github.com/l4wio/CTF-challenges-by-me/blob/master/0x3004/cryptowww/index.php#L12

## Source

- Repository: `l4wio/CTF-challenges-by-me`
- Path: `0x3004/cryptowww/README.md`
- Commit: `9513ec38a93b785b3ba765aff3d9b18023e83b1d`
- URL: https://github.com/l4wio/CTF-challenges-by-me/blob/9513ec38a93b785b3ba765aff3d9b18023e83b1d/0x3004/cryptowww/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
