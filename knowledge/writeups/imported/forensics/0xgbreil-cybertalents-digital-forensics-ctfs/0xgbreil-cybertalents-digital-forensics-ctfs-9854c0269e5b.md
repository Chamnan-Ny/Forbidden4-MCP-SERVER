# Anonymous Challenge Description

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6675782A61B3D831`
> Repository: 0xgbreil/CyberTalents-Digital-Forensics-CTFs
> Original path: Easy/Anonymous/Anonymous.md
> Source: https://github.com/0xgbreil/CyberTalents-Digital-Forensics-CTFs/blob/9d86307210ceedcbd20c3f3e20398169e619e8bf/Easy/Anonymous/Anonymous.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** CyberTalents Digital Forensics CTFs
**Difficulty:** 

## Description

Open the PCAP file using *Wireshark*, and you will notice that there are many different protocols.

## Concept

Open the PCAP file using *Wireshark*, and you will notice that there are many different protocols.

## Objective

Reproduce the documented solution for Anonymous Challenge Description and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Viewing the Packet Content
- Another Way
- Final Flag

## Tools

strings, file, wireshark, cyberchef

## Phases

### analysis: Viewing the Packet Content

We will view the packet content using Follow → FTP Stream. We can see the FTP authentication process, then a flag file, and finally some text encoded in Base64.

```bash
ZmxhZ3thbm9ueW1vdXNfdDBfdGgzX2VuZH0=
```

### analysis: Another Way

There is another way to do this by using the strings command on the PCAP file. It will show the encoded text.

```bash
strings anonymous.pcap
```

**Expected:** show the encoded text.

### flag_recovery: Final Flag

The Flag is :

```bash
<REDACTED_FLAG>
```

## Source

- Repository: `0xgbreil/CyberTalents-Digital-Forensics-CTFs`
- Path: `Easy/Anonymous/Anonymous.md`
- Commit: `9d86307210ceedcbd20c3f3e20398169e619e8bf`
- URL: https://github.com/0xgbreil/CyberTalents-Digital-Forensics-CTFs/blob/9d86307210ceedcbd20c3f3e20398169e619e8bf/Easy/Anonymous/Anonymous.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
