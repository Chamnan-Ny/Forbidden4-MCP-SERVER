# IPv6 Basic theory

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-18FA4A6D05E381DC`
> Repository: shishirsub10/hacktricks
> Original path: generic-methodologies-and-resources/pentesting-network/pentesting-ipv6.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/generic-methodologies-and-resources/pentesting-network/pentesting-ipv6.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `domain_investigation`
**Platform:** Unknown
**Difficulty:** 

## Description

Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @hacktricks_live. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos.

## Concept

Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @hacktricks_live. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos.

## Objective

Reproduce the documented solution for IPv6 Basic theory and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Practical Usage of IPv6 in Network Commands
- Way 2: Using Multicast
- Exploring Subdomains

## Phases

### analysis: Practical Usage of IPv6 in Network Commands

To interact with IPv6 networks, you can use various commands: Ping Link-Local Addresses: Check the presence of local devices using ping6. Neighbor Discovery: Use ip neigh to view devices discovered at the link layer. alive6: An alternative tool for discovering devices on the same network. Below are some command examples: IPv6 addresses can be derived from a device's MAC address for local communication. Here's a simplified guide on how to derive the Link-local IPv6 address from a known MAC addres

```bash
ping6 –I eth0 -c 5 ff02::1 > /dev/null 2>&1
ip neigh | grep ^fe80

# Alternatively, use alive6 for neighbor discovery
alive6 eth0
```

### analysis: Way 2: Using Multicast

1. Send a ping to the multicast address ff02::1 to discover IPv6 addresses on the local network.

```bash
service ufw stop # Stop the firewall
ping6 -I  ff02::1 # Send a ping to multicast address
ip -6 neigh # Display the neighbor table
```

### analysis: Exploring Subdomains

A method to find subdomains that are potentially linked to IPv6 addresses involves leveraging search engines. For instance, employing a query pattern like ipv6.* can be effective. Specifically, the following search command can be used in Google:

```bash
site:ipv6./
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `generic-methodologies-and-resources/pentesting-network/pentesting-ipv6.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/generic-methodologies-and-resources/pentesting-network/pentesting-ipv6.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
