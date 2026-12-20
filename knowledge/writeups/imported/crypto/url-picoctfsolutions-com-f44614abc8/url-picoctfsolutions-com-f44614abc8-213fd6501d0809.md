# It's Not My Fault 2 picoCTF 2021 Solution - picoctf 2021 it s not my fault 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CA75EA810FB7A5B0`
> Repository: url/picoctfsolutions-com-f44614abc8
> Original path: https://picoctfsolutions.com/picoctf-2021-it-s-not-my-fault-2
> Source: https://picoctfsolutions.com/picoctf-2021-it-s-not-my-fault-2
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A cryptography challenge that escalates from Part 1. The server sends an RSA public modulus n and public exponent e that was generated using CRT exponents d_p and d_q, where d_p is at most 36 bits. Brute-force is no longer feasible; you need polynomial arithmetic to recover p and q, then send p + q back to the server, which answers with the flag.

## Concept

A cryptography challenge that escalates from Part 1. The server sends an RSA public modulus n and public exponent e that was generated using CRT exponents d_p and d_q, where d_p is at most 36 bits. Brute-force is no longer feasible; you need polynomial arithmetic to recover p and q, then send p + q back to the server, which answers with the flag.

## Objective

Apply the documented picoctf 2021 it s not my fault 2 technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A cryptography challenge that escalates from Part 1. The server sends an RSA public modulus n and public exponent e that was generated using CRT exponents d_p and d_q, where d_p is
- picoctf 2021 it s not my fault 2

## Tools

netcat

## Phases

### analysis: Recognize picoctf 2021 it s not my fault 2

A cryptography challenge that escalates from Part 1. The server sends an RSA public modulus n and public exponent e that was generated using CRT exponents d_p and d_q, where d_p is at most 36 bits. Brute-force is no longer feasible; you need polynomial arithmetic to recover p and q, then send p + q back to the server, which answers with the flag.

### exploitation: picoctf 2021 it s not my fault 2

Apply the documented picoctf 2021 it s not my fault 2 technique with challenge-specific parameters and inspect the result.

```bash
nc
 mercury.picoctf.net
```

## Source

- Repository: `url/picoctfsolutions-com-f44614abc8`
- Path: `https://picoctfsolutions.com/picoctf-2021-it-s-not-my-fault-2`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2021-it-s-not-my-fault-2

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
