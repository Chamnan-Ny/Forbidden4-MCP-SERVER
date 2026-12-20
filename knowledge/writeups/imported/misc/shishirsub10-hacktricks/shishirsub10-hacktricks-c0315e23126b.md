# Basic Information

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-858C4525D3972521`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/pentesting-modbus.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-modbus.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @carlospolopm. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos. {% embed url="https://websec.nl/" %}

## Concept

Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @carlospolopm. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos. {% embed url="https://websec.nl/" %}

## Objective

Reproduce the documented solution for Basic Information and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

nmap

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** PORT    STATE SERVICE
502/tcp open  modbus

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
nmap --script modbus-discover -p 502 
msf> use auxiliary/scanner/scada/modbusdetect
msf> use auxiliary/scanner/scada/modbus_findunitid
```

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
nmap -sV --script "http-vmware-path-vuln or vmware-version" -p  
msf> use auxiliary/scanner/vmware/esx_fingerprint
msf> use auxiliary/scanner/http/ms15_034_http_sys_memory_dump
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
msf> auxiliary/scanner/vmware/vmware_http_login
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/pentesting-modbus.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-modbus.md
- Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-web/vmware-esx-vcenter....md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
