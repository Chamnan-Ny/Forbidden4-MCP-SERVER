# Popcnt Oracle -- BlackHat MEA 2026

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-06534B207AB050BC`
> Repository: secopssite/BHMEA26
> Original path: crypto/popcnt-oracle.md
> Source: https://github.com/secopssite/BHMEA26/blob/7e278d8e33cd04d0400bafc796f344bdaf561650/crypto/popcnt-oracle.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** medium

## Description

An RSA challenge with a Hamming-weight oracle: for a chosen value you learn HW(a·m mod n) — the popcount of a *multiplied* plaintext. Using RSA's multiplicative homomorphism you multiply the ciphertext by a^e, then recover the plaintext bit by bit with inverse-halving and complement queries (a 3m query resolves the equal-weight ambiguity). Finally verify with pow(m,e,n) == c. Correction vs. our original notes: this is a direct bit-recovery off the HW oracle, not a Ben-Or/Tiwari recurrence reconstruction.

## Concept

Multiplying the ciphertext by an encryption of a chosen a gives the Hamming weight of a·m mod n. Choosing a = 2^{-1} mod n (inverse halving) shifts m right by one bit: comparing HW(m) with HW(m/2) reveals the LSB (whether a 1-bit was shifted out), and a complement query disambiguates. A 3·m query resolves cases where two candidates share the same weight. Iterate to recover all bits of m.

## Objective

Reproduce the documented solution for Popcnt Oracle -- BlackHat MEA 2026 and recover the flag.

## Prerequisites

- Install: sudo apt install -y python3 python3-pip && pip3 install pwntools pycryptodome

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Analysis

## Tools

netcat, python, pwntools, pycryptodome

## Phases

### analysis: Analysis

Multiplying the ciphertext by an encryption of a chosen a gives the Hamming weight of a·m mod n. Choosing a = 2^{-1} mod n (inverse halving) shifts m right by one bit: comparing HW(m) with HW(m/2) reveals the LSB (whether a 1-bit was shifted out), and a complement query disambiguates. A 3·m query resolves cases where two candidates share the same weight. Iterate to recover all bits of m.

**Expected:** Oracle          : HW(m)                     (Hamming weight / popcount)
RSA transform   : c' = c * a^e mod n   ->   HW(a * m mod n)
Bit recovery    : inverse halving + complement query
Ambiguity fix   : query 3*m
Verification    : pow(m, e, n) == c

## Source

- Repository: `secopssite/BHMEA26`
- Path: `crypto/popcnt-oracle.md`
- Commit: `7e278d8e33cd04d0400bafc796f344bdaf561650`
- URL: https://github.com/secopssite/BHMEA26/blob/7e278d8e33cd04d0400bafc796f344bdaf561650/crypto/popcnt-oracle.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
