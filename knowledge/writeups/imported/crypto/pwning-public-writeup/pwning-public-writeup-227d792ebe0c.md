# RSAbaby

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-81666780FD7C2423`
> Repository: pwning/public-writeup
> Original path: codegate2018/RSAbaby/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2018/RSAbaby/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Codegate 2018
**Difficulty:** 

## Description

The goal of this challenge is to decrypt an RSA message, given the following hints: Our solution (math due to @ThinerDAS) only makes use of g. Let k = 0xdeadbeef, and perform the following computation to derive p: Using p, we simply compute d and decrypt the message. Full solution is in solve.sage.

## Concept

The goal of this challenge is to decrypt an RSA message, given the following hints: Our solution (math due to @ThinerDAS) only makes use of g. Let k = 0xdeadbeef, and perform the following computation to derive p: Using p, we simply compute d and decrypt the message. Full solution is in solve.sage.

## Objective

Reproduce the documented solution for RSAbaby and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- RSAbaby - Crypto Challenge
- RSAbaby - Crypto Challenge (command 2)

## Tools

sage

## Phases

### analysis: RSAbaby - Crypto Challenge

The goal of this challenge is to decrypt an RSA message, given the following hints: Our solution (math due to @ThinerDAS) only makes use of g. Let k = 0xdeadbeef, and perform the following computation to derive p: Using p, we simply compute d and decrypt the message. Full solution is in solve.sage.

Documented artifact:
h = (d+p)^(d-p)
g = d*(p-0xdeadbeef)

### analysis: RSAbaby - Crypto Challenge (command 2)

The goal of this challenge is to decrypt an RSA message, given the following hints: Our solution (math due to @ThinerDAS) only makes use of g. Let k = 0xdeadbeef, and perform the following computation to derive p: Using p, we simply compute d and decrypt the message. Full solution is in solve.sage.

Documented artifact:
m_pmc = pow(c, g, n)
m_epmc = pow(m_pmc, e, n)
m_ce = pow(c, k, n)
m_ep = m_ce * m_epmc
p = gcd(m_ep - c, n)

## Source

- Repository: `pwning/public-writeup`
- Path: `codegate2018/RSAbaby/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2018/RSAbaby/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
