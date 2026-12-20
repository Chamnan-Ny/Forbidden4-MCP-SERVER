---
id: challenge-network-traffic-analysis-9e59b6
name: network traffic analysis
description: Brim is an application to search and analyze super-structured data. Filters _path=="http" "example.com" id.resp_p==80 | cut ts, host, id.resp_p, uri | sort ts Find UserAgent in HTTP requests user_agent | cut _path,id.orig_h,id.resp_h,method,host,user_agent
category: pwn
triggers: [network traffic analysis, general, unknown, network, traffic, analysis]
tools: [file, wireshark, tcpdump]
artifacts: [.pcap, .conf, .log]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-bdee802a146c
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# network traffic analysis

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-bdee802a146c.json` (`TECH-673AD3702D6DE5E7`)
**Source validation:** `imported`

## When to use

- network traffic analysis
- general
- Unknown

## Steps

### 1. Brim

Brim is an application to search and analyze super-structured data. Filters _path=="http" "example.com" id.resp_p==80 | cut ts, host, id.resp_p, uri | sort ts Find UserAgent in HTTP requests user_agent | cut _path,id.orig_h,id.resp_h,method,host,user_agent

```bash
brim sample.pcap
```

### 2. Snort

Snort is a network intrusion detection system (NIDS) and intrusion prevention system (NIPS). Modify rules We can edit /etc/snort/rules/local.rules or our custom local.rules in another directory. sudo vim /etc/snort/rules/local.rules Below is the example rules. ICMP alert icmp any any <> any any (msg:"ICMP Packet Found"; sid:1000001; rev:1;) Drop drop tcp any any -> any any (sid:1000005;)

```bash
# Validate the configuration
# -c: Identify the config file
# -T: Test the configuration
sudo snort -c /etc/snort/snort.conf -T

# Sniffer mode
# -d: Dump packet data
# -e: Link-layer header grabbing
# -v: Verbose mode
sudo snort -dev
# -X: Full packet dump mode
sudo snort -X

# Logger mode
# -l: Logger mode
sudo snort -dev -l .
# -K ASCII: ASCII mode
sudo snort -dev -K ASCII -l .

# IDS/IPS mode
# -A full: full alert mode
sudo snort -c /etc/snort/snort.conf -A full
# Using local rules
sudo snort -c /etc/snort/rules/local.rules -A full
# -q: Quiet mode
# --daq: Data aquisition
# -i: Listen on interface 
sudo snort -c local.rules -q --daq afpacket -i eth0:eth1 -A full
# Wait until packets receiving, the file will be dumped.

# Read generated logs
sudo snort -r snort.log.xxxxxxxx
# Filters
sudo snort -r snort.log.xxxxxxxx -X
sudo snort -r snort.log.xxxxxxxx tcp
sudo snort -r snort.log.xxxxxxxx 'udp and port 53'

# Investigate pcap file
# -n: The first N packets
sudo snort -c /etc/snort/snort.conf -q -r example.pcap -A full -n 10
# --pcap-list: Multiple pcap files
sudo snort -c /etc/snort/snort.conf -q --pcap-list="example.pcap example2.pcap" -A full -n 10
```

## Placeholders to review

`IDS`, `IPS`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
