---
id: challenge-networking-93d2ee
name: networking
description: ICMP Check the status of network connections between nodes. 1. Start Tcpdump To start analyzing, start tcpdump. Here we use eth0 interface. sudo tcpdump -i eth0 icmp For Wireshark sudo tcpdump -i eth0 icmp -w /tmp/tcpdump.pcap 2. Send Packets to Target For example, send 5 packets to target. sudo ping -c 5 3. Check Results of Tcpdump To check the details, use Wireshark. wireshark /tmp/tcpdump.pcap
category: pwn
triggers: [networking, general, unknown]
tools: [wireshark, tcpdump]
artifacts: [.pcap, .conf]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-5e9c98ceb7bf
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# networking

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-5e9c98ceb7bf.json` (`TECH-8D7CB0B5FAB82ED8`)
**Source validation:** `imported`

## When to use

- networking
- general
- Unknown

## Steps

### 1. DNS Resolver

Check the condition of the name resolution If you cannot ping the target website, the DNS resolver is not working. To change the DNS resolver, update the original nameserver to the new one in /etc/resolv.conf. For example: Below are some representative DNS servers. Google - {target_ip} & {target_ip} Quad9 - {target_ip} & {target_ip} OpenDNS - {target_ip} & {target_ip} Cloudflare - {target_ip} & {target_ip} After updating /etc/resolv.conf, restart the name resolution service.

```bash
ping example.com
```

### 2. DNS Resolver (command 2)

Check the condition of the name resolution If you cannot ping the target website, the DNS resolver is not working. To change the DNS resolver, update the original nameserver to the new one in /etc/resolv.conf. For example: Below are some representative DNS servers. Google - {target_ip} & {target_ip} Quad9 - {target_ip} & {target_ip} OpenDNS - {target_ip} & {target_ip} Cloudflare - {target_ip} & {target_ip} After updating /etc/resolv.conf, restart the name resolution service.

```bash
...
# nameserver x.x.x.x
nameserver {target_ip}
...
```

### 3. DNS Resolver (command 3)

Check the condition of the name resolution If you cannot ping the target website, the DNS resolver is not working. To change the DNS resolver, update the original nameserver to the new one in /etc/resolv.conf. For example: Below are some representative DNS servers. Google - {target_ip} & {target_ip} Quad9 - {target_ip} & {target_ip} OpenDNS - {target_ip} & {target_ip} Cloudflare - {target_ip} & {target_ip} After updating /etc/resolv.conf, restart the name resolution service.

```bash
sudo systemctl restart systemd-resolved.service
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
