# SAML Overview

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4F0451E0E9EDB7C7`
> Repository: shishirsub10/hacktricks
> Original path: pentesting-web/saml-attacks/saml-basics.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/pentesting-web/saml-attacks/saml-basics.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @carlospolopm. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos.

## Concept

Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @carlospolopm. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos.

## Objective

Reproduce the documented solution for SAML Overview and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic Structure of XML Signature

## Phases

### analysis: Basic Structure of XML Signature

An XML Signature consists of essential elements as shown: Each Reference element signifies a specific resource being signed, identifiable by the URI attribute.

Documented artifact:

  
    
    
    
       
       
       
    
    ...

**Expected:** shown: Each Reference element signifies a specific resource being signed, identifiable by the URI attribute.

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `pentesting-web/saml-attacks/saml-basics.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/pentesting-web/saml-attacks/saml-basics.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
