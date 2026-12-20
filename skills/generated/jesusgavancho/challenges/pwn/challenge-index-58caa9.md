---
id: challenge-index-58caa9
name: index (70b8b5)
description: AutoRecon FinalRecon recon-ng reconftw theHarvester
category: pwn
triggers: [index, general, unknown]
tools: [nmap, wget, whois, theharvester]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-exploit-notes-6dc0e9f70992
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

**Source:** `jesusgavancho-exploit-notes-6dc0e9f70992.json` (`TECH-FB89B40079E5B6BD`)
**Source validation:** `imported`

## When to use

- index
- general
- Unknown

## Steps

### 1. WHOIS

whois is used to find information about the registered users of the domain.

```bash
whois example.com
```

### 2. Subnet Scan

You need only the ping scan (skip port scan) by adding the option "-sP".

```bash
# /24 - {target_ip}
nmap -sP /24 -T2
# /16 - {target_ip}
nmap -sP /16 -T2
# /8 - {target_ip}
nmap -sP /8 -T2
```

### 3. Trace Route Packets

To track the route packets from our IP to target host, run the following command.

```bash
traceroute example.com
```

### 4. Exploit DB

You can search vulnerabilites written in Exploit-DB by using "searhsploit". If you found vulnerabilities of target, copy them to current directory. For example, Exploit-DB is a database of exploits. Find the exploit and download it. For example: Format the exploit code for UNIX.

```bash
searchsploit
```

### 5. Exploit DB (command 2)

You can search vulnerabilites written in Exploit-DB by using "searhsploit". If you found vulnerabilities of target, copy them to current directory. For example, Exploit-DB is a database of exploits. Find the exploit and download it. For example: Format the exploit code for UNIX.

```bash
searchsploit -m windows/remote/42031.py
# or
searchsploit -m 42031
```

### 6. Exploit DB (command 3)

You can search vulnerabilites written in Exploit-DB by using "searhsploit". If you found vulnerabilities of target, copy them to current directory. For example, Exploit-DB is a database of exploits. Find the exploit and download it. For example: Format the exploit code for UNIX.

```bash
wget https://www.exploit-db.com/raw/42966 -O exploit.py
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
