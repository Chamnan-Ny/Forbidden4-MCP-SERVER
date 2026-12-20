# AllSignsPoint2Pwnage

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6A3930588369387C`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: AllSignsPoint2Pwnage.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/AllSignsPoint2Pwnage.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

Start Machine Deploy the Virtual Machine and Enumerate it. Please note that it can take upto 5 minutes for the machine to fully boot. IP: MACHINE_IP Answer the questions below Deploy the machine Completed How many TCP ports under 1024 are open? 6* What is the hidden share where images should be copied to? Hidden shares in windows end up with a certain symbol images$*

## Concept

Start Machine Deploy the Virtual Machine and Enumerate it. Please note that it can take upto 5 minutes for the machine to fully boot. IP: MACHINE_IP Answer the questions below Deploy the machine Completed How many TCP ports under 1024 are open? 6* What is the hidden share where images should be copied to? Hidden shares in windows end up with a certain symbol images$*

## Objective

Reproduce the documented solution for AllSignsPoint2Pwnage and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration
- Pwnage

## Tools

nmap, netcat, python, file, openssl, smbclient, evil-winrm

## Phases

### enumeration: Enumeration

Start Machine Deploy the Virtual Machine and Enumerate it. Please note that it can take upto 5 minutes for the machine to fully boot. IP: MACHINE_IP Answer the questions below Deploy the machine Completed How many TCP ports under 1024 are open? 6* What is the hidden share where images should be copied to? Hidden shares in windows end up with a certain symbol images$*

**Expected:** ┌──(kali㉿kali)-[~/Downloads]
└─$ rustscan -a {target_ip} --ulimit 5500 -b 65535 -- -A -Pn
.----. .-. .-. .----..---.  .----. .---.   .--.  .-. .-.
| {}  }| { } |{ {__ {_   _}{ {__  /  ___} / {} \ |  `| |
| .-. \| {_} |.-._} } | |  .-._} }\     }/  /\  \| |\  |
`-' `-'`-----'`----'  `-'  `----'  `---' `-'  `-'`-' `-'
The Modern Day Port Scanner.
________________________________________
: https://discord.gg/GFrQsGy           :
: https://github.com/RustScan/RustScan :
 --------------------------------------
🌍HACK THE PLANET🌍

[~] The config file is expected to be at "/home/kali/.rustscan.toml"
[~] Automatically increasing ulimit value to 5500.
[!] File limit is lower than default batch size. Consider upping with --ulimit. May cause harm to sensitive servers
Open {target_ip}:21
Open {target_ip}:80
Open {target_ip}:135
Open {target_ip}:139
Open {target_ip}:443
Open {target_ip}:445
Open {target_ip}:3389
Open {target_ip}:5040
Open {target_ip}:49665
Open {target_ip}:49664
Open 10.10

### analysis: Pwnage

Find the passwords and Admin Flag Answer the questions below What is the Users Password? The user is automatically logged into the computer gKY1uxHLuU1zzlI4wwdAcKUw35TPMdv7PAEE5dAFbV2NxpPJVO7eeSH* What is the Administrators Password? RCYCc3GIjM0v98HDVJ1KOuUm4xsWUxqZabeofbbpAss9KCKpYfs2rCi* What executable is used to run the installer with the Administrator username and password? CaSesensitive.exe PsExec.exe* What is the VNC Password? There are a few versions but some do not work. The version her

**Expected:** C:\Users\sign\Desktop>powershell
Windows PowerShell
Copyright (C) Microsoft Corporation. All rights reserved.

Try the new cross-platform PowerShell https://aka.ms/pscore6

PS C:\Users\sign\Desktop> reg query "HKLM\SOFTWARE\microsoft\windows nt\currentversion\winlogon"

HKEY_LOCAL_MACHINE\SOFTWARE\microsoft\windows nt\currentversion\winlogon
    AutoRestartShell    REG_DWORD    0x1
    Background    REG_SZ    0 0 0
    CachedLogonsCount    REG_SZ    10
    DebugServerCommand    REG_SZ    no
    DisableBackButton    REG_DWORD    0x1
    EnableSIHostIntegration    REG_DWORD    0x1
    ForceUnlockLogon    REG_DWORD    0x0
    LegalNoticeCaption    REG_SZ    
    LegalNoticeText    REG_SZ    
    PasswordExpiryWarning    REG_DWORD    0x5
    PowerdownAfterShutdown    REG_SZ    0
    PreCreateKnownFolders    REG_SZ    {A520A1A4-1780-4FF6-BD18-167343C5AF16}
    ReportBootOk    REG_SZ    1
    Shell    REG_SZ    explorer.exe
    ShellCritical    REG_DWORD    0x0
    ShellInfrastructure    REG

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `AllSignsPoint2Pwnage.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/AllSignsPoint2Pwnage.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
