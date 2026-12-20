---
id: challenge-objective-21-camera-access-322590
name: OBJECTIVE 21 - Camera Access
description: _Completed by 2.29% of challenge participants_
category: forensics
triggers: [objective 21 - camera access, network_forensics, sans holiday hack challenge 2023, objective, camera, access]
tools: [strings, file, wireshark, docker]
artifacts: [.conf, .txt, .jpg]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: beta-j-sans-holiday-hack-challenge-2023-da2431bb4e79
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# OBJECTIVE 21 - Camera Access

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `beta-j-sans-holiday-hack-challenge-2023-da2431bb4e79.json` (`TECH-0BE15B16F6553046`)
**Source validation:** `imported`

## When to use

- OBJECTIVE 21 - Camera Access
- network_forensics
- SANS Holiday Hack Challenge 2023

## Steps

### 1. PROCEDURE :

This challenge starts at Zenith SGS on Space Island. The vending machine provides us with a docker image and the middle console introduces us to GateXOR the aligator who gives us a Wireguard configuration which we can use to connect to the sever. We can copy the client-side configuration to /etc/wireguard/wg0.conf and fire up wireguard VPN with wg-quick up wg0. Now if we run the NanoSat MO Base Station Tool we can enter the following URI to bring up a list of providers: maltcp://{target_ip}:1024/na

```bash
docker cp 2bf63a2df16a:/root/output.txt /home/kali`
```

**Expected:** gives us a Wireguard configuration which we can use to connect to the sever.

### 2. PROCEDURE : (command 2)

This challenge starts at Zenith SGS on Space Island. The vending machine provides us with a docker image and the middle console introduces us to GateXOR the aligator who gives us a Wireguard configuration which we can use to connect to the sever. We can copy the client-side configuration to /etc/wireguard/wg0.conf and fire up wireguard VPN with wg-quick up wg0. Now if we run the NanoSat MO Base Station Tool we can enter the following URI to bring up a list of providers: maltcp://{target_ip}:1024/na

```bash
base64 -d output.txt > image2.jpg
```

**Expected:** gives us a Wireguard configuration which we can use to connect to the sever.

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
