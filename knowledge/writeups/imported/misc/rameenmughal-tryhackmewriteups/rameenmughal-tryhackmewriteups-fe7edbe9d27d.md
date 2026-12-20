# Ice

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D8032B9DEEC4537D`
> Repository: RameenMughal/TryHackMeWriteups
> Original path: Penetration Testing/Ice.md
> Source: https://github.com/RameenMughal/TryHackMeWriteups/blob/3b3c5f288d76cc331ff7270f1f010863868a9580/Penetration%20Testing/Ice.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Connect to the TryHackMe network! Please note that this machine does not respond to ping (ICMP) and may take a few minutes to boot up. You can check how to connect through the OpenVPN room. Write the command: sudo openvpn

## Concept

Connect to the TryHackMe network! Please note that this machine does not respond to ping (ICMP) and may take a few minutes to boot up. You can check how to connect through the OpenVPN room. Write the command: sudo openvpn

## Objective

Reproduce the documented solution for Ice and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Post-Exploitation

## Tools

nmap

## Phases

### exploitation: Post-Exploitation

1. Before we start our post-exploitation, let's revisit the help menu one last time in the meterpreter shell. We'll answer the following questions using that menu. 2. What command allows us to dump all of the password hashes stored on the system? hashdump 3. While more useful when interacting with a machine being used, what command allows us to watch the remote user's desktop in real time? screenshare 4. How about if we wanted to record from a microphone attached to the system? record_mic 5. To

## Source

- Repository: `RameenMughal/TryHackMeWriteups`
- Path: `Penetration Testing/Ice.md`
- Commit: `3b3c5f288d76cc331ff7270f1f010863868a9580`
- URL: https://github.com/RameenMughal/TryHackMeWriteups/blob/3b3c5f288d76cc331ff7270f1f010863868a9580/Penetration%20Testing/Ice.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
