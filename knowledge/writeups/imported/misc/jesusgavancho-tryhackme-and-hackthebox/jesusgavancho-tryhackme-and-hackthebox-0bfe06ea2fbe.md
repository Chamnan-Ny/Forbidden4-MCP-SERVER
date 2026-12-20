# Active Directory Basics

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A5DB0BE12F7EF3DF`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Active Directory Basics.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Active%20Directory%20Basics.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Active Directory is the directory service for Windows Domain Networks. It is used by many of today's top companies and is a vital skill to comprehend when attacking Windows. It is recommended to have knowledge of basic network services, Windows, networking, and Powershell. The detail of specific uses and objects will be limited as this is only a general overview of Active Directory. For more information on a specific topic look for the corresponding room or do your own research on the topic. What is Active Directory? - Active Directory is a collection of machines and servers connected inside of domains, that are a collective part of a bigger forest of domains, that make up the Active Directo

## Concept

Active Directory is the directory service for Windows Domain Networks. It is used by many of today's top companies and is a vital skill to comprehend when attacking Windows. It is recommended to have knowledge of basic network services, Windows, networking, and Powershell. The detail of specific uses and objects will be limited as this is only a general overview of Active Directory. For more information on a specific topic look for the corresponding room or do your own research on the topic. What is Active Directory? - Active Directory is a collection of machines and servers connected inside of domains, that are a collective part of a bigger forest of domains, that make up the Active Directo

## Objective

Reproduce the documented solution for Active Directory Basics and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Hands-On Lab
- Hands-On Lab (command 2)
- Hands-On Lab (command 3)

## Phases

### analysis: Hands-On Lab

Now that we have talked about Active Directory and understand the theory of it, let's take a hands-on look. I recommend having basic knowledge in Powershell before trying this lab. We'll be taking a look at the internals of Active Directory by using PowerShell commands to view machines, computers, users, and groups. Lab Setup - ﻿1.) Deploy the Machine 2.) SSH or RDP into the machine (or use the browser-based instance) Username: Administrator Password: <REDACTED_SECRET> Domain: CONTROLLER.local PowerV

Documented artifact:
xfreerdp /u:Administrator /p:'password123@' /v:{target_ip} /size:90%

### analysis: Hands-On Lab (command 2)

Now that we have talked about Active Directory and understand the theory of it, let's take a hands-on look. I recommend having basic knowledge in Powershell before trying this lab. We'll be taking a look at the internals of Active Directory by using PowerShell commands to view machines, computers, users, and groups. Lab Setup - ﻿1.) Deploy the Machine 2.) SSH or RDP into the machine (or use the browser-based instance) Username: Administrator Password: <REDACTED_SECRET> Domain: CONTROLLER.local PowerV

Documented artifact:
C:\Users\Administrator>cd Downloads

C:\Users\Administrator\Downloads>powershell -ep bypass
Windows PowerShell
Copyright (C) Microsoft Corporation. All rights reserved.

PS C:\Users\Administrator\Downloads> . .\PowerView.ps1

### analysis: Hands-On Lab (command 3)

Now that we have talked about Active Directory and understand the theory of it, let's take a hands-on look. I recommend having basic knowledge in Powershell before trying this lab. We'll be taking a look at the internals of Active Directory by using PowerShell commands to view machines, computers, users, and groups. Lab Setup - ﻿1.) Deploy the Machine 2.) SSH or RDP into the machine (or use the browser-based instance) Username: Administrator Password: <REDACTED_SECRET> Domain: CONTROLLER.local PowerV

Documented artifact:
PS C:\Users\Administrator\Downloads> Get-NetComputer -fulldata | select operatingsystem

operatingsystem
---------------
Windows Server 2019 Standard
Windows 10 Enterprise Evaluation
Windows 10 Enterprise Evaluation

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Active Directory Basics.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Active%20Directory%20Basics.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
