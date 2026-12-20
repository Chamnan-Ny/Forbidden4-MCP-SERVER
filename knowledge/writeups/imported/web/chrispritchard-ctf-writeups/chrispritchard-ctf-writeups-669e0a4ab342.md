# Red Team Capstone Challenge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BEE2217A1320EDBC`
> Repository: ChrisPritchard/ctf-writeups
> Original path: tryhackme-rooms/red-team-capstone-challenge/report.md
> Source: https://github.com/ChrisPritchard/ctf-writeups/blob/44f7d6b618d32e84c253de469c92d5eaefad8602/tryhackme-rooms/red-team-capstone-challenge/report.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** TryHackMe
**Difficulty:** 

## Description

This report covers the complete compromise of the Reserve Bank of Trimento's network, as part of a red team engagement. The system was compromised and proof submitted via this interface, on Try Hack Me's platform: https://tryhackme.com/room/redteamcapstonechallenge Note, that this portal will only remain accessible during the period the network is made available for non-business users on the Try Hack Me platform.

## Concept

This report covers the complete compromise of the Reserve Bank of Trimento's network, as part of a red team engagement. The system was compromised and proof submitted via this interface, on Try Hack Me's platform: https://tryhackme.com/room/redteamcapstonechallenge Note, that this portal will only remain accessible during the period the network is made available for non-business users on the Try Hack Me platform.

## Objective

The objective was to penetrate the corporate network, use that to access the banking network, then finally access the internal Swift banking interface and demonstrate impact via authorising a transaction between two accounts. By doing this, The Reserve will be able to find further issues in their perimeter, and perhaps make informed decisions like separating the corporate network from their banking network for improved security.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Stage 1: OSINT of the external interfaces, and getting a foothold
- Combining the pieces to gain a foothold.
- Stage 2: Compromising the CORP Domain

## Tools

nmap, ffuf, burpsuite, wget, python, strings, file, hashcat, hydra, git, docker, impacket, evil-winrm

## Phases

### exploitation: Stage 1: OSINT of the external interfaces, and getting a foothold

On top of the access to the network, a password_base_list.txt and password_policy.txt were provided. The policy stated: While the base list was a short set of strings like TheReserve, Reserve, Password etc. Additionally, the client provided guidance that only the following special characters are permitted: !@#$%^.

**Expected:** The password policy for TheReserve is the following:

* At least 8 characters long
* At least 1 number
* At least 1 special character

### exploitation: Combining the pieces to gain a foothold.

With a set of usernames and an approach to generate passwords, step 1 was trying to find some valid credentials. To create the word list, the tool Mentalist was used: this is an application that allows you to construct a formula for generating passwords, and then will create a wordlist from your options. The password base list was added, then an 'Append' rule adding the numbers 0-9, then finally another append rule with the valid special characters. After clicking process and saving the wordlist

**Expected:** [25][smtp] host: {target_ip}   login: laura.wood@corp.thereserve.loc   password: <REDACTED_SECRET>
[25][smtp] host: {target_ip}   login: mohammad.ahmed@corp.thereserve.loc   password: <REDACTED_SECRET>

### analysis: Stage 2: Compromising the CORP Domain

The corpUsername.ovpn only provided access to the .21 and .22 machines, which meant any further enumeration for example against the DC at .102 would be impossible as the attack machine would not be able to reach it. Furthermore, the WRK1 and WRK2 machines had Microsoft Defender active so dropping any sort of enumeration tools on them would be blocked, and there was no way to disable this as the low privilege users. To proceed, the client.exe binary from reverse_ssh was copied over to the WRK1 ma

**Expected:** reg save hklm\sam sam
reg save hklm\system system
reg save hklm\security security
...
.....
[*] _SC_SYNC
(Unknown User):[REDACTED]
[*] Cleaning up...

## Source

- Repository: `ChrisPritchard/ctf-writeups`
- Path: `tryhackme-rooms/red-team-capstone-challenge/report.md`
- Commit: `44f7d6b618d32e84c253de469c92d5eaefad8602`
- URL: https://github.com/ChrisPritchard/ctf-writeups/blob/44f7d6b618d32e84c253de469c92d5eaefad8602/tryhackme-rooms/red-team-capstone-challenge/report.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
