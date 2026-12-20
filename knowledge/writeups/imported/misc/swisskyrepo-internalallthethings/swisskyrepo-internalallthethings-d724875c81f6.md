# Roasting - Kerberoasting

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6A4777465A5698B3`
> Repository: swisskyrepo/InternalAllTheThings
> Original path: docs/active-directory/ad-roasting-kerberoasting.md
> Source: https://github.com/swisskyrepo/InternalAllTheThings/blob/203bb0c0b290bf7c9158c32d43523b8d66f292c1/docs/active-directory/ad-roasting-kerberoasting.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

If an attacker knows of an account for which pre-authentication isn’t required (i.e. an ASREProastable account), as well as one (or multiple) service accounts to target, a Kerberoast attack can be attempted without having to control any Active Directory account (since pre-authentication won’t be required).

## Concept

If an attacker knows of an account for which pre-authentication isn’t required (i.e. an ASREProastable account), as well as one (or multiple) service accounts to target, a Kerberoast attack can be attempted without having to control any Active Directory account (since pre-authentication won’t be required).

## Objective

Reproduce the documented solution for Roasting - Kerberoasting and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Kerberoasting Without Pre-Authentication

## Tools

hashcat, john, impacket

## Phases

### analysis: Kerberoasting Without Pre-Authentication

If an attacker knows of an account for which pre-authentication isn’t required (i.e. an ASREProastable account), as well as one (or multiple) service accounts to target, a Kerberoast attack can be attempted without having to control any Active Directory account (since pre-authentication won’t be required).

```bash
netexec ldap {target_ip} -u username -p '' --no-preauth-targets users.txt --kerberoasting output.txt
```

## Source

- Repository: `swisskyrepo/InternalAllTheThings`
- Path: `docs/active-directory/ad-roasting-kerberoasting.md`
- Commit: `203bb0c0b290bf7c9158c32d43523b8d66f292c1`
- URL: https://github.com/swisskyrepo/InternalAllTheThings/blob/203bb0c0b290bf7c9158c32d43523b8d66f292c1/docs/active-directory/ad-roasting-kerberoasting.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
