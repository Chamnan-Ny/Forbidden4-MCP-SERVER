# Shocker - Linux (Easy)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-64421F81A790C60E`
> Repository: darth-web/HackTheBox
> Original path: Shocker/Readme.md
> Source: https://github.com/darth-web/HackTheBox/blob/6b3727180d967815cad4c88509526ae037cb87e2/Shocker/Readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

This box exploits the Shellshock) vulnerability, as evident in its name - a Bash vulnerability allowing attackers to execute commands with higher privileges. Shellshock, AKA CVE-2014-6271 is a Remote Command Execution attack vector affecting versions of Bash. It exploits the fact that Bash incorrectly executes trailing commands when importing a function definition in an Environment Variable. The below is a brief Proof of Concept (PoC) for Shellshock:

## Concept

This box exploits the Shellshock) vulnerability, as evident in its name - a Bash vulnerability allowing attackers to execute commands with higher privileges. Shellshock, AKA CVE-2014-6271 is a Remote Command Execution attack vector affecting versions of Bash. It exploits the fact that Bash incorrectly executes trailing commands when importing a function definition in an Environment Variable. The below is a brief Proof of Concept (PoC) for Shellshock:

## Objective

Reproduce the documented solution for Shocker - Linux (Easy) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration

## Tools

nmap, gobuster, feroxbuster, python, file

## Phases

### enumeration: Enumeration

I began Enumeration with an Nmap scan to find open ports and used the following command(s) to launch my scan. After identifying open ports and version numbers, I attempt to directory bruteforce.

```bash
sudo nmap -sV -sC $machine_IP

- This indicated that the host was not responding and I retried the scan with the -Pn flag

sudo nmap -sV -sC $machine_IP -Pn

-sV - Version Scan
-sC - Script Scan
-Pn - Disable host discovery & Only port scan
```

## Source

- Repository: `darth-web/HackTheBox`
- Path: `Shocker/Readme.md`
- Commit: `6b3727180d967815cad4c88509526ae037cb87e2`
- URL: https://github.com/darth-web/HackTheBox/blob/6b3727180d967815cad4c88509526ae037cb87e2/Shocker/Readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
