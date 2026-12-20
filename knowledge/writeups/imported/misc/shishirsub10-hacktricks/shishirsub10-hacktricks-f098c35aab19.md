# 8333,18333,38333,18444 - Pentesting Bitcoin

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3711C6023E4D2766`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/8333-18333-38333-18444-pentesting-bitcoin.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/8333-18333-38333-18444-pentesting-bitcoin.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

The port 8333 is used by Bitcoin nodes in the mainnet to communicate between them. The port 18333 is used Bitcoin nodes in the testnet to communicate between them. The port 38333 is used Bitcoin nodes in the signet to communicate between them. The port 18444 is used Bitcoin nodes in the regtest (local) to communicate between them. Default port: 8333, 18333, 38333, 18444

## Concept

The port 8333 is used by Bitcoin nodes in the mainnet to communicate between them. The port 18333 is used Bitcoin nodes in the testnet to communicate between them. The port 38333 is used Bitcoin nodes in the signet to communicate between them. The port 18444 is used Bitcoin nodes in the regtest (local) to communicate between them. Default port: 8333, 18333, 38333, 18444

## Objective

Reproduce the documented solution for 8333,18333,38333,18444 - Pentesting Bitcoin and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic Information
- Enumeration

## Tools

nmap

## Phases

### analysis: Basic Information

The port 8333 is used by Bitcoin nodes in the mainnet to communicate between them. The port 18333 is used Bitcoin nodes in the testnet to communicate between them. The port 38333 is used Bitcoin nodes in the signet to communicate between them. The port 18444 is used Bitcoin nodes in the regtest (local) to communicate between them. Default port: 8333, 18333, 38333, 18444

**Expected:** PORT      STATE SERVICE
8333/tcp open  bitcoin

### enumeration: Enumeration

Bitcoin nodes will give you some information if they think that you are another valid bitcoin node. Nmap have some script to extract this information: Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Do you work in a cybersecurity company? Do you want to see your company advertised in HackTricks? or do you want to have access to the latest version of the PEASS or download HackTricks in PDF? Check the SUBSCRIPTION PLANS! Discover The PEASS Family, our collection o

```bash
sudo nmap -p 8333 --script bitcoin-info --script bitcoin-getaddr {target_ip}
PORT     STATE SERVICE
8333/tcp open  bitcoin
| bitcoin-info:
|   Timestamp: 2022-04-08T22:33:58
|   Network: main
|   Version: 0.7.0
|   Node Id: 1bea074ea4f6eca3
|   Lastblock: 731027
|_  User Agent: /Satoshi:0.19.1/

sudo nmap -p 8333 --script bitcoin-getaddr {target_ip}
PORT     STATE SERVICE
8333/tcp open  bitcoin
| bitcoin-getaddr:
|   ip                                            timestamp
|   2a02:c7e:486a:2b00:3d26:db39:537f:59f2:8333   2022-03-25T07:30:45
|   2600:1f1c:2d3:2403:7b7d:c11c:ca61:f6e2:8333   2022-04-08T07:16:38
|   {target_ip}:8333                              2022-04-02T08:10:45
[...]
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/8333-18333-38333-18444-pentesting-bitcoin.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/8333-18333-38333-18444-pentesting-bitcoin.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
