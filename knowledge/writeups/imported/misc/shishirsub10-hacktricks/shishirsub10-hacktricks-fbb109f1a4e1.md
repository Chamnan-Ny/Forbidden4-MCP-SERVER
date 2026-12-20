# ad information in printers

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B80E90CC2A043DDF`
> Repository: shishirsub10/hacktricks
> Original path: windows-hardening/active-directory-methodology/ad-information-in-printers.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/windows-hardening/active-directory-methodology/ad-information-in-printers.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @carlospolopm. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos. There are several blogs in the Internet which highlight the dangers of leaving printers configured with LDAP with default/weak logon credentials.\ This is because an attacker could trick the printer to authenticate against a rouge LDAP server (typically a nc -vv -l -p 444 is enough) and to capture the printer credentials on clear-text. Also, several printers will contains logs w

## Concept

Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @carlospolopm. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos. There are several blogs in the Internet which highlight the dangers of leaving printers configured with LDAP with default/weak logon credentials.\ This is because an attacker could trick the printer to authenticate against a rouge LDAP server (typically a nc -vv -l -p 444 is enough) and to capture the printer credentials on clear-text. Also, several printers will contains logs w

## Objective

Reproduce the documented solution for ad information in printers and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Method 1: Netcat Listener
- Method 2: Full LDAP Server with Slapd

## Tools

netcat

## Phases

### analysis: Method 1: Netcat Listener

A simple netcat listener might suffice: However, this method's success varies.

```bash
sudo nc -k -v -l -p 386
```

### analysis: Method 2: Full LDAP Server with Slapd

A more reliable approach involves setting up a full LDAP server because the printer performs a null bind followed by a query before attempting credential binding. 1. LDAP Server Setup: The guide follows steps from this source. 2. Key Steps: Install OpenLDAP. Configure admin password. Import basic schemas. Set domain name on LDAP DB. Configure LDAP TLS. 3. LDAP Service Execution: Once set up, the LDAP service can be run using:

```bash
slapd -d 2
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `windows-hardening/active-directory-methodology/ad-information-in-printers.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/windows-hardening/active-directory-methodology/ad-information-in-printers.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
