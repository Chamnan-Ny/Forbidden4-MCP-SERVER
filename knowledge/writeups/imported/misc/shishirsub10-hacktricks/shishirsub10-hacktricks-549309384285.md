# 5353/UDP Multicast DNS (mDNS) and DNS-SD

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-22072580764D2941`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/5353-udp-multicast-dns-mdns.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/5353-udp-multicast-dns-mdns.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Multicast DNS (mDNS) enables DNS-like operations within local networks without needing a traditional DNS server. It operates on UDP port 5353 and allows devices to discover each other and their services, commonly seen in various IoT devices. DNS Service Discovery (DNS-SD), often used alongside mDNS, aids in identifying services available on the network through standard DNS queries.

## Concept

Multicast DNS (mDNS) enables DNS-like operations within local networks without needing a traditional DNS server. It operates on UDP port 5353 and allows devices to discover each other and their services, commonly seen in various IoT devices. DNS Service Discovery (DNS-SD), often used alongside mDNS, aids in identifying services available on the network through standard DNS queries.

## Objective

Reproduce the documented solution for 5353/UDP Multicast DNS (mDNS) and DNS-SD and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic Information
- nmap Usage
- Network Enumeration with Pholus
- Exploiting mDNS Probing

## Tools

nmap, python

## Phases

### analysis: **Basic Information**

Multicast DNS (mDNS) enables DNS-like operations within local networks without needing a traditional DNS server. It operates on UDP port 5353 and allows devices to discover each other and their services, commonly seen in various IoT devices. DNS Service Discovery (DNS-SD), often used alongside mDNS, aids in identifying services available on the network through standard DNS queries.

**Expected:** PORT     STATE SERVICE
5353/udp open  zeroconf

### analysis: **nmap Usage**

A useful command for scanning the local network for mDNS services is: This command helps identify open mDNS ports and the services advertised over them.

```bash
nmap -Pn -sUC -p5353 [target IP address]
```

### enumeration: **Network Enumeration with Pholus**

To actively send mDNS requests and capture traffic, the Pholus tool can be utilized as follows:

```bash
sudo python3 pholus3.py [network interface] -rq -stimeout 10
```

### exploitation: **Exploiting mDNS Probing**

An attack vector involves sending spoofed responses to mDNS probes, suggesting that all potential names are already in use, thus hindering new devices from selecting a unique name. This can be executed using: This technique effectively blocks new devices from registering their services on the network. In summary, understanding the workings of mDNS and DNS-SD is crucial for network management and security. Tools like nmap and Pholus offer valuable insights into local network services, while aware

```bash
sudo python pholus.py [network interface] -afre -stimeout 1000
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/5353-udp-multicast-dns-mdns.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/5353-udp-multicast-dns-mdns.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
