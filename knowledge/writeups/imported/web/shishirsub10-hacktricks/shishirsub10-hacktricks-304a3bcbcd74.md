# Basic Information

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EED91921430463EF`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/7-tcp-udp-pentesting-echo.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/7-tcp-udp-pentesting-echo.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @carlospolopm. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos. Try Hard Security Group {% embed url="https://discord.gg/tryhardsecurity" %}

## Concept

Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @carlospolopm. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos. Try Hard Security Group {% embed url="https://discord.gg/tryhardsecurity" %}

## Objective

Reproduce the documented solution for Basic Information and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

netcat

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** PORT   STATE SERVICE
7/udp  open  echo
7/tcp  open  echo

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
nc -uvn  7
Hello echo    #This is wat you send
Hello echo    #This is the response
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/7-tcp-udp-pentesting-echo.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/7-tcp-udp-pentesting-echo.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
