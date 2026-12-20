---
id: challenge-what-s-the-wallet-forensics-55ae16
name: What's the Wallet (forensics)
description: Ransomware was recently discovered on a system within De Monne’s network courtesy of a DEADFACE member. Luckily, they were able to restore from backups. You have been tasked with finding the Bitcoin wallet address from the provided sample so that it can be reported to the authorities. Locate the wallet address in the code sample and submit the flag as <REDACTED_FLAG>. You are given a text file.
category: forensics
triggers: [what s the wallet forensics, general, 2023 deadface ctf, what, wallet, forensics]
tools: [file, cyberchef]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: joannebiltz-ctf-writeups-0de16c02286c
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# What's the Wallet (forensics)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `joannebiltz-ctf-writeups-0de16c02286c.json` (`TECH-A93CFC5425E1D56B`)
**Source validation:** `imported`

## When to use

- What's the Wallet (forensics)
- general
- 2023 Deadface CTF

## Steps

### 1. Introduction

Ransomware was recently discovered on a system within De Monne’s network courtesy of a DEADFACE member. Luckily, they were able to restore from backups. You have been tasked with finding the Bitcoin wallet address from the provided sample so that it can be reported to the authorities. Locate the wallet address in the code sample and submit the flag as <REDACTED_FLAG>. You are given a text file. Documented artifact: # Get the current date and time $currentTime = Get-Date # Format the current date and time $formattedTime = $currentTime.ToString("dddd, MMMM d, yyyy - HH:mm:ss") # Get the current time in different time zones $utcTime = Get-Date -Format "HH:mm:ss" -Utc $nyTime = (Get-Date).ToUniversalTime().AddHours(-4).ToString("HH:mm:ss") $tokyoTime = (Get-Date).ToUniversalTime().AddHours(9).ToString("HH:mm:ss") # Display the current date and time Write-Host "Current Date and Time: $formattedTime" Write-Host "-----------------------------------------" # Display the current time in differe

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
