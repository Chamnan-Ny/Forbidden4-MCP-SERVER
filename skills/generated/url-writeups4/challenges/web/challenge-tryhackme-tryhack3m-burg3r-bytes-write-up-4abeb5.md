---
id: challenge-tryhackme-tryhack3m-burg3r-bytes-write-up-4abeb5
name: TryHackMe | TryHack3M: Burg3r Bytes | Write-Up
description: > Source: https://blog.michweb.de/2024/07/06/tryhackme-tryhack3m-burg3r-bytes-write-up/ July 6, 2024 The _TryHack3M: Burg3r Bytes_ room hosted by TryHackMe challenges to exploit a system to buy some burgers for free. More details can be found here: <https://tryhackme.com/r/room/burg3rbytes> I used a Kali Linux VM in VirtualBox and connected to the TryHackMe machine via OpenVPN. * * * Table of Contents Toggle
category: web
triggers: [tryhackme tryhack3m burg3r bytes write-up, web, tryhackme, tryhack3m, burg3r, bytes, write-up]
tools: [curl]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups4-2026-12-03-6211d86ce06f
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# TryHackMe | TryHack3M: Burg3r Bytes | Write-Up

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups4-2026-12-03-6211d86ce06f.json` (`TECH-4FDE747D348480A7`)
**Source validation:** `imported`

## When to use

- TryHackMe | TryHack3M: Burg3r Bytes | Write-Up
- web

## Steps

### 1. Coupon 3mpire

> **Scenario** > > Burg3r Bytes is a global fast-food giant renowned for its burgers and pizzas. Recently, rumours have surfaced on underground forums about a glitch in Burg3r Byte’s checkout system that allows users to manipulate orders. ** _Your goal?_** Exploit this system to score the ultimate haul: 3 million burgers or pizzas. > > **Challenge Background** > > Burg3r Bytes has recently upgraded its checkout system, implementing a modern digital ordering platform to help streamline operations. This new release offers a first sign-up £10 voucher to spend on any order. There is also a free order promotion for the 3 millionth customer; Burg3r Bytes will pay for all items! However, after rush

**Expected:** Section objective confirmed.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
