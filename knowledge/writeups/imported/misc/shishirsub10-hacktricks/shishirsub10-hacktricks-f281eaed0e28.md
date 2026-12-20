# Cisco SNMP

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8CB076FDC6F9794B`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/pentesting-snmp/cisco-snmp.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-snmp/cisco-snmp.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

SNMP functions over UDP with ports 161/UDP for general messages and 162/UDP for trap messages. This protocol relies on community strings, serving as passwords that enable communication between SNMP agents and servers. These strings are pivotal for they determine access levels, specifically read-only (RO) or read-write (RW) permissions. A notable attack vector for pentesters is the brute-forcing of community strings, aiming to infiltrate network devices. A practical tool for executing such brute-force attacks is onesixtyone, which necessitates a list of potential community strings and the IP addresses of the targets:

## Concept

SNMP functions over UDP with ports 161/UDP for general messages and 162/UDP for trap messages. This protocol relies on community strings, serving as passwords that enable communication between SNMP agents and servers. These strings are pivotal for they determine access levels, specifically read-only (RO) or read-write (RW) permissions. A notable attack vector for pentesters is the brute-forcing of community strings, aiming to infiltrate network devices. A practical tool for executing such brute-force attacks is onesixtyone, which necessitates a list of potential community strings and the IP addresses of the targets:

## Objective

Reproduce the documented solution for Cisco SNMP and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Pentesting Cisco Networks
- snmp_enum

## Tools

strings

## Phases

### analysis: Pentesting Cisco Networks

SNMP functions over UDP with ports 161/UDP for general messages and 162/UDP for trap messages. This protocol relies on community strings, serving as passwords that enable communication between SNMP agents and servers. These strings are pivotal for they determine access levels, specifically read-only (RO) or read-write (RW) permissions. A notable attack vector for pentesters is the brute-forcing of community strings, aiming to infiltrate network devices. A practical tool for executing such brute-

```bash
onesixtyone -c communitystrings -i targets
```

### enumeration: `snmp_enum`

Another Metasploit module, snmp_enum, specializes in gathering detailed hardware information. It operates with either type of community string and requires the target's IP address for successful execution:

```bash
msf6 auxiliary(scanner/snmp/snmp_enum) > set COMMUNITY public
msf6 auxiliary(scanner/snmp/snmp_enum) > set RHOSTS {target_ip}
msf6 auxiliary(scanner/snmp/snmp_enum) > exploit
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/pentesting-snmp/cisco-snmp.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-snmp/cisco-snmp.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
