---
id: challenge-objective-2-recover-the-tolkien-ring-3c6e5f
name: OBJECTIVE 2 - Recover the Tolkien Ring
description: Help detect this kind of malicious activity in the future by writing some Suricata rules. Work with Dusty Giftwrap in the Tolkien Ring to get some hints.
category: misc
triggers: [objective 2 - recover the tolkien ring, networking, sans holiday hack challenge 2022, objective, recover, tolkien, ring]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: beta-j-sans-holiday-hack-challenge-2022-4bb820160d31
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# OBJECTIVE 2 - Recover the Tolkien Ring

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `beta-j-sans-holiday-hack-challenge-2022-4bb820160d31.json` (`TECH-C0860C7CE74956E8`)
**Source validation:** `imported`

## When to use

- OBJECTIVE 2 - Recover the Tolkien Ring
- networking
- SANS Holiday Hack Challenge 2022

## Steps

### 1. PROCEDURE :

Q1 First, please create a Suricata rule to catch DNS lookups for adv.epostoday.uk. Whenever there's a match, the alert message (msg) should read Known bad DNS lookup, possible Dridex infection. A1 Q2 STINC thanks you for your work with that DNS record! In this PCAP, it points to {target_ip}. Develop a Suricata rule that alerts whenever the infected IP address {target_ip} communicates with internal systems over HTTP. When there's a match, the message (msg) should read Investigate suspicious Documented artifact: alert dns $HOME_NET any -> any any (msg:”Known bad DNS lookup, possible Dridex infection”;dns.query;content:”adv.epostoday.uk”;sid:1;)

### 2. PROCEDURE : (command 2)

Q1 First, please create a Suricata rule to catch DNS lookups for adv.epostoday.uk. Whenever there's a match, the alert message (msg) should read Known bad DNS lookup, possible Dridex infection. A1 Q2 STINC thanks you for your work with that DNS record! In this PCAP, it points to {target_ip}. Develop a Suricata rule that alerts whenever the infected IP address {target_ip} communicates with internal systems over HTTP. When there's a match, the message (msg) should read Investigate suspicious Documented artifact: alert http [{target_ip}] any -> any any (msg:”Investigate suspicious connections, possible Dridex infection”;sid:2;) alert http any any -> [{target_ip}] any (msg:”Investigate suspicious connections, possible Dridex infection”;sid:3;)

### 3. PROCEDURE : (command 3)

Q1 First, please create a Suricata rule to catch DNS lookups for adv.epostoday.uk. Whenever there's a match, the alert message (msg) should read Known bad DNS lookup, possible Dridex infection. A1 Q2 STINC thanks you for your work with that DNS record! In this PCAP, it points to {target_ip}. Develop a Suricata rule that alerts whenever the infected IP address {target_ip} communicates with internal systems over HTTP. When there's a match, the message (msg) should read Investigate suspicious Documented artifact: alert tls any any -> any any (msg:”Investigate bad certificates, possible Dridex infection”; tls.issuerdn:”CN=heardbellith.Icanwepeh.nagoya”; sid:4;)

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
