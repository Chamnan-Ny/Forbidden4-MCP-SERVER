---
id: challenge-tryhackme-tryhack3m-tricipher-summit-write-up-434a1d
name: TryHackMe | TryHack3M: TriCipher Summit | Write-Up
description: > Source: https://blog.michweb.de/2024/06/29/tryhackme-tryhack3m-tricipher-summit-write-up/ June 29, 2024 The _TryHack3M: TriCipher Summit_ room hosted by TryHackMe challenges to reach the apex of this triple-crypto challenge. More details can be found here: <https://tryhackme.com/r/room/tryhack3mencryptionchallenge> I used a Kali Linux VM in VirtualBox and connected to the TryHackMe machine via OpenVPN. * * * Table of Contents Toggle
category: web
triggers: [tryhackme tryhack3m tricipher summit write-up, web, tryhackme, tryhack3m, tricipher, summit, write-up]
tools: [curl]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups4-2026-12-03-38b6f4f59d3f
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# TryHackMe | TryHack3M: TriCipher Summit | Write-Up

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups4-2026-12-03-38b6f4f59d3f.json` (`TECH-52F9989733E22543`)
**Source validation:** `imported`

## When to use

- TryHackMe | TryHack3M: TriCipher Summit | Write-Up
- web

## Steps

### 1. Find the TryHack3M Flags

> Step into the realm of TryHackM3 as we approach 3 million users, where ‘3 is the magic number’! Embark on the TryHackM3 challenge, intercepting credentials, cracking custom crypto, hacking servers, and breaking into smart contracts to steal the 3 million. Are you ready for the cryptography ultimate challenge? > > In this challenge, you will be expected to: > > * Perform supply chain attacks > * Reverse engineer cryptography > * Hack a crypto smart contract > > > Press the Start Machine button and wait at least 5 minutes for the VM to boot up properly. ### What is Flag 1? nmap -sV 10.10.44.37 Doing an nmap scan of the target IP address. Port 80, 443, and 22 were open without surprise, but a

**Expected:** Section objective confirmed.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
