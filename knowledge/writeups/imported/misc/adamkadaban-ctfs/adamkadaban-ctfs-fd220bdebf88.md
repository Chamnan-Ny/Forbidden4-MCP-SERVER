# IP

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-41248D5ADE41CD68`
> Repository: Adamkadaban/CTFs
> Original path: 3.Boxes/TryHackMe/Steal Mountain/README.md
> Source: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/3.Boxes/TryHackMe/Steal%20Mountain/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `networking`
**Platform:** TryHackMe
**Difficulty:** 

## Description

We can generate a payload with generate --mtls and can start a listener with mtls. My payload is called DIRTY_DATA.exe All we have to do is change nc.exe to the name of our payload and remove the arguments from nc.exe (since sliver payloads have the ip and port to call back to built-in) This will make it easier for us to upload scripts like that of PowerUp.ps1

## Concept

We can generate a payload with generate --mtls and can start a listener with mtls. My payload is called DIRTY_DATA.exe All we have to do is change nc.exe to the name of our payload and remove the arguments from nc.exe (since sliver payloads have the ip and port to call back to built-in) This will make it easier for us to upload scripts like that of PowerUp.ps1

## Objective

Reproduce the documented solution for IP and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PowerUp

## Tools

nmap, netcat, python, file, radare2

## Phases

### analysis: PowerUp

To run ps1 scripts, we have to get into powershell. To ensure we can also run scripts, we run powershell -ep bypass to bypass the execution policy if it exists We can then run Import-Module .\PowerUp.ps1 and Invoke-AllChecks Several services have an Unquoted Service Path vulnerability, but only one (AdvancedSystemCareService9) has permissions for us to restart it We can go back into cmd and run sc qc AdvancedSystemCareService9 Here, we can see that the service is run as LocalSystem, which means

Documented artifact:
SERVICE_NAME: AdvancedSystemCareService9
        TYPE               : 110  WIN32_OWN_PROCESS (interactive)
        START_TYPE         : 2   AUTO_START
        ERROR_CONTROL      : 1   NORMAL
        BINARY_PATH_NAME   : C:\Program Files (x86)\IObit\Advanced SystemCare\ASCService.exe
        LOAD_ORDER_GROUP   : System Reserved
        TAG                : 1
        DISPLAY_NAME       : Advanced SystemCare Service 9
        DEPENDENCIES       : 
        SERVICE_START_NAME : LocalSystem

## Source

- Repository: `Adamkadaban/CTFs`
- Path: `3.Boxes/TryHackMe/Steal Mountain/README.md`
- Commit: `ea683463e77d8867fb31dae4cb4fa6dd3da68852`
- URL: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/3.Boxes/TryHackMe/Steal%20Mountain/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
