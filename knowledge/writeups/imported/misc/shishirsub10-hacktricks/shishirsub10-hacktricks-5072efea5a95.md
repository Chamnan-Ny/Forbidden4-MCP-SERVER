# 1521,1522-1529 - Pentesting Oracle TNS Listener

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E141DEDBC23AFE76`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/1521-1522-1529-pentesting-oracle-listener/README.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/1521-1522-1529-pentesting-oracle-listener/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

1. Version Enumeration: Identify version information to search for known vulnerabilities. 2. TNS Listener Bruteforce: Sometimes necessary to establish communication. 3. SID Name Enumeration/Bruteforce: Discover database names (SID). 4. Credential Bruteforce: Attempt to access discovered SID. 5. Code Execution: Attempt to run code on the system. In order to user MSF oracle modules you need to install some dependencies: Installation

## Concept

1. Version Enumeration: Identify version information to search for known vulnerabilities. 2. TNS Listener Bruteforce: Sometimes necessary to establish communication. 3. SID Name Enumeration/Bruteforce: Discover database names (SID). 4. Credential Bruteforce: Attempt to access discovered SID. 5. Code Execution: Attempt to run code on the system. In order to user MSF oracle modules you need to install some dependencies: Installation

## Objective

Reproduce the documented solution for 1521,1522-1529 - Pentesting Oracle TNS Listener and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic Information
- HackTricks Automatic Commands

## Tools

nmap

## Phases

### analysis: Basic Information

Oracle database (Oracle DB) is a relational database management system (RDBMS) from the Oracle Corporation (from here). When enumerating Oracle the first step is to talk to the TNS-Listener that usually resides on the default port (1521/TCP, -you may also get secondary listeners on 1522–1529-).

**Expected:** 1521/tcp open  oracle-tns    Oracle TNS Listener {target_ip}.0 (for 32-bit Windows)
1748/tcp open  oracle-tns    Oracle TNS Listener

### analysis: HackTricks Automatic Commands

Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @carlospolopm. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks C

Documented artifact:
Protocol_Name: Oracle    #Protocol Abbreviation if there is one.
Port_Number:  1521     #Comma separated if there is more than one.
Protocol_Description: Oracle TNS Listener         #Protocol Abbreviation Spelled out

Entry_1:
  Name: Notes
  Description: Notes for Oracle
  Note: |
    Oracle database (Oracle DB) is a relational database management system (RDBMS) from the Oracle Corporation

    #great oracle enumeration tool
    navigate to https://github.com/quentinhardy/odat/releases/
    download the latest
    tar -xvf odat-linux-libc2.12-x86_64.tar.gz
    cd odat-libc2.12-x86_64/
    ./odat-libc2.12-x86_64 all -s {target_ip}

    for more details check https://github.com/quentinhardy/odat/wiki

    https://book.hacktricks.xyz/pentesting/1521-1522-1529-pentesting-oracle-listener

Entry_2:
  Name: Nmap
  Description: Nmap with Oracle Scripts
  Command: nmap --script "oracle-tns-version" -p 1521 -T4 -sV {IP}

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/1521-1522-1529-pentesting-oracle-listener/README.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/1521-1522-1529-pentesting-oracle-listener/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
