# crypto310 fibbed

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-197012ED0E585877`
> Repository: pwning/public-writeup
> Original path: 9447ctf2015/crypto310-fibbed/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2015/crypto310-fibbed/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** 9447 CTF 2015
**Difficulty:** 

## Description

fibbed implements a special encrypting server. A secret key is established through Diffie-Hellman key exchange, and messages are encrypted with AES. We get a PCAP of the initial handshake and encrypted message.

## Concept

fibbed implements a special encrypting server. A secret key is established through Diffie-Hellman key exchange, and messages are encrypted with AES. We get a PCAP of the initial handshake and encrypted message.

## Objective

Reproduce the documented solution for crypto310 fibbed and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file

## Phases

### exploitation: Solution

Based on the name and a quick glance at the fibCrypt.py file, we quickly establish this scheme uses the Fibonacci numbers mod a prime for the DH exchange. To do this, Alice sends a prime, and F_{n}, F_{n+1}, Bob then sends F_{m}, F_{m+1}. With their respective knowledge of n and m, Alice and Bob are able to calculate F_{n+m} and use that as a shared secret. After only spending a bit of time looking at this, we noticed that the prime number used, 981725946171163877 was only 60 bits long. This mea

## Source

- Repository: `pwning/public-writeup`
- Path: `9447ctf2015/crypto310-fibbed/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2015/crypto310-fibbed/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
