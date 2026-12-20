# OBJECTIVE 21 - Camera Access

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0BE15B16F6553046`
> Repository: beta-j/SANS-Holiday-Hack-Challenge-2023
> Original path: OBJECTIVE 21 - Camera Access .md
> Source: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2023/blob/ca1bcfe001b310f6186a0b959ae05824e829dd6e/OBJECTIVE%2021%20-%20Camera%20Access%20.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** SANS Holiday Hack Challenge 2023
**Difficulty:** 

## Description

_Completed by 2.29% of challenge participants_

## Concept

_Completed by 2.29% of challenge participants_

## Objective

_Completed by 2.29% of challenge participants_

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PROCEDURE :
- PROCEDURE : (command 2)

## Tools

strings, file, wireshark, docker

## Phases

### analysis: PROCEDURE :

This challenge starts at Zenith SGS on Space Island. The vending machine provides us with a docker image and the middle console introduces us to GateXOR the aligator who gives us a Wireguard configuration which we can use to connect to the sever. We can copy the client-side configuration to /etc/wireguard/wg0.conf and fire up wireguard VPN with wg-quick up wg0. Now if we run the NanoSat MO Base Station Tool we can enter the following URI to bring up a list of providers: maltcp://{target_ip}:1024/na

```bash
docker cp 2bf63a2df16a:/root/output.txt /home/kali`
```

**Expected:** gives us a Wireguard configuration which we can use to connect to the sever.

### analysis: PROCEDURE : (command 2)

This challenge starts at Zenith SGS on Space Island. The vending machine provides us with a docker image and the middle console introduces us to GateXOR the aligator who gives us a Wireguard configuration which we can use to connect to the sever. We can copy the client-side configuration to /etc/wireguard/wg0.conf and fire up wireguard VPN with wg-quick up wg0. Now if we run the NanoSat MO Base Station Tool we can enter the following URI to bring up a list of providers: maltcp://{target_ip}:1024/na

```bash
base64 -d output.txt > image2.jpg
```

**Expected:** gives us a Wireguard configuration which we can use to connect to the sever.

## Source

- Repository: `beta-j/SANS-Holiday-Hack-Challenge-2023`
- Path: `OBJECTIVE 21 - Camera Access .md`
- Commit: `ca1bcfe001b310f6186a0b959ae05824e829dd6e`
- URL: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2023/blob/ca1bcfe001b310f6186a0b959ae05824e829dd6e/OBJECTIVE%2021%20-%20Camera%20Access%20.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
