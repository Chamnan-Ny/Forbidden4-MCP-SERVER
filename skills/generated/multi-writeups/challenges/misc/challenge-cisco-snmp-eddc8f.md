---
id: challenge-cisco-snmp-eddc8f
name: Cisco SNMP
description: SNMP functions over UDP with ports 161/UDP for general messages and 162/UDP for trap messages. This protocol relies on community strings, serving as passwords that enable communication between SNMP agents and servers. These strings are pivotal for they determine access levels, specifically read-only (RO) or read-write (RW) permissions. A notable attack vector for pentesters is the brute-forcing of community strings, aiming to infiltrate network devices. A practical tool for executing such brute-force attacks is onesixtyone, which necessitates a list of potential community strings and the IP ad
category: misc
triggers: [cisco snmp, general, unknown, cisco, snmp]
tools: [strings]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-f281eaed0e28
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Cisco SNMP

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-f281eaed0e28.json` (`TECH-8CB076FDC6F9794B`)
**Source validation:** `imported`

## When to use

- Cisco SNMP
- general
- Unknown

## Steps

### 1. Pentesting Cisco Networks

SNMP functions over UDP with ports 161/UDP for general messages and 162/UDP for trap messages. This protocol relies on community strings, serving as passwords that enable communication between SNMP agents and servers. These strings are pivotal for they determine access levels, specifically read-only (RO) or read-write (RW) permissions. A notable attack vector for pentesters is the brute-forcing of community strings, aiming to infiltrate network devices. A practical tool for executing such brute-

```bash
onesixtyone -c communitystrings -i targets
```

### 2. `snmp_enum`

Another Metasploit module, snmp_enum, specializes in gathering detailed hardware information. It operates with either type of community string and requires the target's IP address for successful execution:

```bash
msf6 auxiliary(scanner/snmp/snmp_enum) > set COMMUNITY public
msf6 auxiliary(scanner/snmp/snmp_enum) > set RHOSTS {target_ip}
msf6 auxiliary(scanner/snmp/snmp_enum) > exploit
```

## Placeholders to review

`COMMUNITY`, `RHOSTS`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
