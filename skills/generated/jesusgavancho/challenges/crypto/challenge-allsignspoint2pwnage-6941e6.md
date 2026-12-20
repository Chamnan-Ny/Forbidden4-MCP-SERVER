---
id: challenge-allsignspoint2pwnage-6941e6
name: AllSignsPoint2Pwnage
description: Start Machine Deploy the Virtual Machine and Enumerate it. Please note that it can take upto 5 minutes for the machine to fully boot. IP: MACHINE_IP Answer the questions below Deploy the machine Completed How many TCP ports under 1024 are open? 6* What is the hidden share where images should be copied to? Hidden shares in windows end up with a certain symbol images$*
category: crypto
triggers: [allsignspoint2pwnage, rsa, unknown]
tools: [nmap, netcat, python, file, openssl, smbclient, evil-winrm]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-65d6de9a02b6
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# AllSignsPoint2Pwnage

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-65d6de9a02b6.json` (`TECH-6A3930588369387C`)
**Source validation:** `imported`

## When to use

- AllSignsPoint2Pwnage
- rsa
- Unknown

## Steps

### 1. Enumeration

Start Machine Deploy the Virtual Machine and Enumerate it. Please note that it can take upto 5 minutes for the machine to fully boot. IP: MACHINE_IP Answer the questions below Deploy the machine Completed How many TCP ports under 1024 are open? 6* What is the hidden share where images should be copied to? Hidden shares in windows end up with a certain symbol images$*

**Expected:** ┌──(kali㉿kali)-[~/Downloads] └─$ rustscan -a {target_ip} --ulimit 5500 -b 65535 -- -A -Pn .----. .-. .-. .----..---. .----. .---. .--. .-. .-. | {} }| { } |{ {__ {_ _}{ {__ / ___} / {} \ | `| | | .-. \| {_} |.-._} } | | .-._} }\ }/ /\ \| |\ | `-' `-'`-----'`----' `-' `----' `---' `-' `-'`-' `-' The Modern Day Port Scanner. ________________________________________ : https://discord.gg/GFrQsGy : : https://github.com/RustScan/RustScan : -------------------------------------- 🌍HACK THE PLANET🌍 [~] T

### 2. Pwnage

Find the passwords and Admin Flag Answer the questions below What is the Users Password? The user is automatically logged into the computer gKY1uxHLuU1zzlI4wwdAcKUw35TPMdv7PAEE5dAFbV2NxpPJVO7eeSH* What is the Administrators Password? RCYCc3GIjM0v98HDVJ1KOuUm4xsWUxqZabeofbbpAss9KCKpYfs2rCi* What executable is used to run the installer with the Administrator username and password? CaSesensitive.exe PsExec.exe* What is the VNC Password? There are a few versions but some do not work. The version her

**Expected:** C:\Users\sign\Desktop>powershell Windows PowerShell Copyright (C) Microsoft Corporation. All rights reserved. Try the new cross-platform PowerShell https://aka.ms/pscore6 PS C:\Users\sign\Desktop> reg query "HKLM\SOFTWARE\microsoft\windows nt\currentversion\winlogon" HKEY_LOCAL_MACHINE\SOFTWARE\microsoft\windows nt\currentversion\winlogon AutoRestartShell REG_DWORD 0x1 Background REG_SZ 0 0 0 CachedLogonsCount REG_SZ 10 DebugServerCommand REG_SZ no DisableBackButton REG_DWORD 0x1 EnableSIHostInt

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
