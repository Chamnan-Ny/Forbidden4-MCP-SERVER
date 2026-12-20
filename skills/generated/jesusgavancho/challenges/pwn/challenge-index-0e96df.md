---
id: challenge-index-0e96df
name: index (62401e)
description: Proxychains forces any TCP connection made by any given application to follow through proxy like TOR or any other SOCKS4, SOCKS5 or HTTP(S) proxy. configuration vim /etc/proxychains.conf If performing nmap for port scan through proxychains, comment out the following. Otherwise it will hang and crash. proxy_dns If you lost a configuration file, download from the repository. wget https://raw.githubusercontent.com/haad/proxychains/master/src/proxychains.conf -O /etc/proxychains.conf Now start the Tor service and run the following command to open the Firefox via proxychains.
category: pwn
triggers: [index, general, unknown]
tools: [nmap, wget, file]
artifacts: [.conf]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-f10a5775c291
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# index

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-f10a5775c291.json` (`TECH-0AF25DD98FA17239`)
**Source validation:** `imported`

## When to use

- index
- general
- Unknown

## Steps

### 1. Proxychains

Proxychains forces any TCP connection made by any given application to follow through proxy like TOR or any other SOCKS4, SOCKS5 or HTTP(S) proxy. configuration vim /etc/proxychains.conf If performing nmap for port scan through proxychains, comment out the following. Otherwise it will hang and crash. proxy_dns If you lost a configuration file, download from the repository. wget https://raw.githubusercontent.com/haad/proxychains/master/src/proxychains.conf -O /etc/proxychains.conf Now start the T

```bash
proxychains firefox
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
