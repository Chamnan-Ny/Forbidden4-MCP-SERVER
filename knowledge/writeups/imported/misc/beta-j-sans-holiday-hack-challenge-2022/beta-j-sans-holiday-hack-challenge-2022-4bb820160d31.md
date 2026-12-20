# OBJECTIVE 2 - Recover the Tolkien Ring

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C0860C7CE74956E8`
> Repository: beta-j/SANS-Holiday-Hack-Challenge-2022
> Original path: OBJECTIVE 2 - Recover the Tolkien Ring/OBJECTIVE_2C-Suricata_Regatta.md
> Source: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2022/blob/1eb9a8a538585b40527f5a3646aab6b6a6a3e079/OBJECTIVE%202%20-%20Recover%20the%20Tolkien%20Ring/OBJECTIVE_2C-Suricata_Regatta.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `networking`
**Platform:** SANS Holiday Hack Challenge 2022
**Difficulty:** 

## Description

Help detect this kind of malicious activity in the future by writing some Suricata rules. Work with Dusty Giftwrap in the Tolkien Ring to get some hints.

## Concept

Help detect this kind of malicious activity in the future by writing some Suricata rules. Work with Dusty Giftwrap in the Tolkien Ring to get some hints.

## Objective

Reproduce the documented solution for OBJECTIVE 2 - Recover the Tolkien Ring and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PROCEDURE :
- PROCEDURE : (command 2)
- PROCEDURE : (command 3)

## Phases

### analysis: PROCEDURE :

Q1 First, please create a Suricata rule to catch DNS lookups for adv.epostoday.uk. Whenever there's a match, the alert message (msg) should read Known bad DNS lookup, possible Dridex infection. A1 Q2 STINC thanks you for your work with that DNS record! In this PCAP, it points to {target_ip}. Develop a Suricata rule that alerts whenever the infected IP address {target_ip} communicates with internal systems over HTTP. When there's a match, the message (msg) should read Investigate suspicious

Documented artifact:
alert dns $HOME_NET any -> any any (msg:”Known bad DNS lookup, possible Dridex infection”;dns.query;content:”adv.epostoday.uk”;sid:1;)

### analysis: PROCEDURE : (command 2)

Q1 First, please create a Suricata rule to catch DNS lookups for adv.epostoday.uk. Whenever there's a match, the alert message (msg) should read Known bad DNS lookup, possible Dridex infection. A1 Q2 STINC thanks you for your work with that DNS record! In this PCAP, it points to {target_ip}. Develop a Suricata rule that alerts whenever the infected IP address {target_ip} communicates with internal systems over HTTP. When there's a match, the message (msg) should read Investigate suspicious

Documented artifact:
alert http [{target_ip}] any -> any any (msg:”Investigate suspicious connections, possible Dridex infection”;sid:2;)
alert http any any -> [{target_ip}] any (msg:”Investigate suspicious connections, possible Dridex infection”;sid:3;)

### analysis: PROCEDURE : (command 3)

Q1 First, please create a Suricata rule to catch DNS lookups for adv.epostoday.uk. Whenever there's a match, the alert message (msg) should read Known bad DNS lookup, possible Dridex infection. A1 Q2 STINC thanks you for your work with that DNS record! In this PCAP, it points to {target_ip}. Develop a Suricata rule that alerts whenever the infected IP address {target_ip} communicates with internal systems over HTTP. When there's a match, the message (msg) should read Investigate suspicious

Documented artifact:
alert tls any any -> any any (msg:”Investigate bad certificates, possible Dridex infection”; tls.issuerdn:”CN=heardbellith.Icanwepeh.nagoya”; sid:4;)

## Source

- Repository: `beta-j/SANS-Holiday-Hack-Challenge-2022`
- Path: `OBJECTIVE 2 - Recover the Tolkien Ring/OBJECTIVE_2C-Suricata_Regatta.md`
- Commit: `1eb9a8a538585b40527f5a3646aab6b6a6a3e079`
- URL: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2022/blob/1eb9a8a538585b40527f5a3646aab6b6a6a3e079/OBJECTIVE%202%20-%20Recover%20the%20Tolkien%20Ring/OBJECTIVE_2C-Suricata_Regatta.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
