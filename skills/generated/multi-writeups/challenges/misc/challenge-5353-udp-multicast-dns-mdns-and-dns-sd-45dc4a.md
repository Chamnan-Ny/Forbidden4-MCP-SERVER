---
id: challenge-5353-udp-multicast-dns-mdns-and-dns-sd-45dc4a
name: 5353/UDP Multicast DNS (mDNS) and DNS-SD
description: Multicast DNS (mDNS) enables DNS-like operations within local networks without needing a traditional DNS server. It operates on UDP port 5353 and allows devices to discover each other and their services, commonly seen in various IoT devices. DNS Service Discovery (DNS-SD), often used alongside mDNS, aids in identifying services available on the network through standard DNS queries.
category: misc
triggers: [5353 udp multicast dns mdns and dns-sd, ai_prompt_injection, unknown, udp, multicast, dns, mdns, dns-sd]
tools: [nmap, python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-549309384285
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# 5353/UDP Multicast DNS (mDNS) and DNS-SD

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-549309384285.json` (`TECH-22072580764D2941`)
**Source validation:** `imported`

## When to use

- 5353/UDP Multicast DNS (mDNS) and DNS-SD
- ai_prompt_injection
- Unknown

## Steps

### 1. **Basic Information**

Multicast DNS (mDNS) enables DNS-like operations within local networks without needing a traditional DNS server. It operates on UDP port 5353 and allows devices to discover each other and their services, commonly seen in various IoT devices. DNS Service Discovery (DNS-SD), often used alongside mDNS, aids in identifying services available on the network through standard DNS queries.

**Expected:** PORT STATE SERVICE 5353/udp open zeroconf

### 2. **nmap Usage**

A useful command for scanning the local network for mDNS services is: This command helps identify open mDNS ports and the services advertised over them.

```bash
nmap -Pn -sUC -p5353 [target IP address]
```

### 3. **Network Enumeration with Pholus**

To actively send mDNS requests and capture traffic, the Pholus tool can be utilized as follows:

```bash
sudo python3 pholus3.py [network interface] -rq -stimeout 10
```

### 4. **Exploiting mDNS Probing**

An attack vector involves sending spoofed responses to mDNS probes, suggesting that all potential names are already in use, thus hindering new devices from selecting a unique name. This can be executed using: This technique effectively blocks new devices from registering their services on the network. In summary, understanding the workings of mDNS and DNS-SD is crucial for network management and security. Tools like nmap and Pholus offer valuable insights into local network services, while aware

```bash
sudo python pholus.py [network interface] -afre -stimeout 1000
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
