# CTF Web - Auth & Access Control Attacks (Part 2) - SRP A=0, A=N Auth Bypass (OTW Advent 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D7564DCAA37A2488`
> Repository: ljagiello/ctf-skills
> Original path: ctf-web/auth-and-access-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-web/auth-and-access-2.md#srp-a0-an-auth-bypass-otw-advent-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `authentication_bypass`
**Platform:** CTF Skills
**Difficulty:** 

## Description

SRP (Secure Remote Password) implementations that do not validate A % N != 0 allow the client to send A = 0 (or A = k*N). The server computes S = (A * v^u)^b mod N = 0, so the session key is H(0) — known to the attacker. Bypass login without knowing the password.

## Concept

Apply the documented SRP A=0, A=N Auth Bypass (OTW Advent 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented SRP A=0, A=N Auth Bypass (OTW Advent 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed.

## Indicators

- SRP (Secure Remote Password) implementations that do not validate A % N != 0 allow the client to send A = 0 (or A = k*N). The server computes S = (A * v^u)^b mod N = 0, so the sess
- SRP A=0, A=N Auth Bypass (OTW Advent 2018)

## Phases

### analysis: Recognize SRP A=0, A=N Auth Bypass (OTW Advent 2018)

SRP (Secure Remote Password) implementations that do not validate A % N != 0 allow the client to send A = 0 (or A = k*N). The server computes S = (A * v^u)^b mod N = 0, so the session key is H(0) — known to the attacker. Bypass login without knowing the password.

### exploitation: SRP A=0, A=N Auth Bypass (OTW Advent 2018)

Apply the documented srp a=0, a=n auth bypass (otw advent 2018) technique with challenge-specific parameters and inspect the result.

**Expected:** Client: sends A = 0
Server: computes S = 0
Session key: K = H(0)   # attacker knows this

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-web/auth-and-access-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-web/auth-and-access-2.md#srp-a0-an-auth-bypass-otw-advent-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
