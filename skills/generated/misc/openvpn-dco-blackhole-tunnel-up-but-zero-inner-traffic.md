---
id: openvpn-dco-blackhole-tunnel-up-but-zero-inner-traffic
name: OpenVPN DCO blackhole: tunnel up but zero inner traffic
description: OpenVPN with the kernel DCO path can complete the TLS handshake, assign a tun IP, install pushed routes, and still drop every inner packet. Interface counters stay near handshake size and tcpdump shows outbound SYNs with no replies. Disabling DCO restores the userspace data path.
category: misc
triggers: [vpn connected but no traffic, push_reply applied but inner hosts dead, dco enabled client, openvpn, dco, blackhole, tunnel, but, zero, inner]
tools: [openvpn, ip, tcpdump, ping, nc]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 50
network: true
validation: tested
source_playbook: openvpn-dco-silent-datapath-failure
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# OpenVPN DCO blackhole: tunnel up but zero inner traffic

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `openvpn-dco-silent-datapath-failure.json` (`TECH-39CF6715E5394DCD`)
**Source validation:** `tested`

## When to use

- VPN connected but no traffic
- PUSH_REPLY applied but inner hosts dead
- DCO enabled client

## Steps

### 1. Repoint supplied profile to the live endpoint

A supplied .ovpn may embed a stale hostname. Replace every connection block remote with the current target IP, keeping port/proto.

```bash
sed -i -e 's/^remote .* 1194 udp/remote {target_ip} 1194 udp/' -e 's/^remote .* 8443 tcp/remote {target_ip} 8443 tcp/' profile.ovpn
```

**Expected:** All connection blocks point at the live target.

### 2. Connect with DCO disabled

Force the userspace data path before blaming the lab network.

```bash
openvpn --config profile.ovpn --disable-dco --verb 3
```

**Expected:** tun device up, pushed routes installed, and ICMP replies from the internal gateway.

### 3. Verify the data path and scan correctly

Confirm bidirectional traffic with tcpdump. If a full SYN scan reports filtered while a connect test succeeds, use -sT.

```bash
tcpdump -ni {tun_if} 'tcp or icmp'
nc -vz -w 3 {host_ip} 445
nmap -Pn -n -sT -p 445,135,3389 {host_ip}
```

**Expected:** SYN/SYN-ACK pairs visible and connect scan reports open ports.

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
