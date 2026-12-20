# Walkthrough

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3729850A49DBF357`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Machines/Easy/Arctic/Walkthrough.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Easy/Arctic/Walkthrough.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF 11
**Difficulty:** 

## Description

1,Recon It is clear that service Microsoft Windows RPC and FMTP is opened. Firstly, when we check the service of port 8500, we would redirect to this page Then we can find the interesting page /CFIDE/administrator It gives us the version of this service: ADOBE COLDFUSION 8 That means we can try to search the exploit of that from exploit-db. Adobe ColdFusion 8 - Remote Command Execution (RCE) That looks like a perfect one for us to get the shell. Then when we run the exploit script and we can get the shell as tolis 2, shell as SYSTEM Given the complete lack of hotfixes, this is likely vulnerable to an exploit. I can use the sysinfo results to run Windows Exploit Suggester. I’ll also need to install the Python xlrd library with python -m pip install xlrd. PS:This is a python2 program. I did some googling around for exploit code and found this GitHub from egre55 that included an exploit for

## Concept

1,Recon It is clear that service Microsoft Windows RPC and FMTP is opened. Firstly, when we check the service of port 8500, we would redirect to this page Then we can find the interesting page /CFIDE/administrator It gives us the version of this service: ADOBE COLDFUSION 8 That means we can try to search the exploit of that from exploit-db. Adobe ColdFusion 8 - Remote Command Execution (RCE) That looks like a perfect one for us to get the shell. Then when we run the exploit script and we can get the shell as tolis 2, shell as SYSTEM Given the complete lack of hotfixes, this is likely vulnerable to an exploit. I can use the sysinfo results to run Windows Exploit Suggester. I’ll also need to install the Python xlrd library with python -m pip install xlrd. PS:This is a python2 program. I did some googling around for exploit code and found this GitHub from egre55 that included an exploit for

## Objective

Reproduce the documented solution for Walkthrough and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

netcat, python, file, radare2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** PORT      STATE SERVICE VERSION
135/tcp   open  msrpc   Microsoft Windows RPC
8500/tcp  open  fmtp?
49154/tcp open  msrpc   Microsoft Windows RPC
Service Info: OS: Windows; CPE: cpe:/o:microsoft:windows

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
Host Name:                 ARCTIC
OS Name:                   Microsoft Windows Server 2008 R2 Standard 
OS Version:                6.1.7600 N/A Build 7600
OS Manufacturer:           Microsoft Corporation
OS Configuration:          Standalone Server
OS Build Type:             Multiprocessor Free
Registered Owner:          Windows User

System Type:               x64-based PC

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** [*] initiating winsploit version 3.3...
[*] database file detected as xls or xlsx based on extension
[*] attempting to read from the systeminfo input file
[+] systeminfo input file read successfully (ascii)
[*] querying database file for potential vulnerabilities
[*] comparing the 0 hotfix(es) against the 197 potential bulletins(s) with a database of 137 known exploits
[*] there are now 197 remaining vulns
[+] [E] exploitdb PoC, [M] Metasploit module, [*] missing bulletin
[+] windows version identified as 'Windows 2008 R2 64-bit'
[*] 
[M] MS13-009: Cumulative Security Update for Internet Explorer (2792100) - Critical
[M] MS13-005: Vulnerability in Windows Kernel-Mode Driver Could Allow Elevation of Privilege (2778930) - Important
[E] MS12-037: Cumulative Security Update for Internet Explorer (2699988) - Critical
[*]   http://www.exploit-db.com/exploits/35273/ -- Internet Explorer 8 - Fixed Col Span ID Full ASLR, DEP & EMET 5., PoC
[*]   http://www.exploit-db.com/exploits/34815/ -- Internet Explorer 8 - Fixed Col Span ID Full ASLR, DEP & EMET 5.0 Bypass (MS12-037), PoC
[*] 
[E] MS11-011: Vulnerabilities in Windows Kernel Could Allow Elevation of Privilege (2393802) - Important
[M] M

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
MS10-047
MS10-059
MS10-061
MS10-073
MS11-011
MS13-005

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Machines/Easy/Arctic/Walkthrough.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Easy/Arctic/Walkthrough.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
