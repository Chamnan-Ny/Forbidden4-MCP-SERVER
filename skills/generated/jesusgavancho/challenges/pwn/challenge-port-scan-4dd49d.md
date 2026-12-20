---
id: challenge-port-scan-4dd49d
name: port scan
description: Nmap is still the most commonly used tool when scanning ports of the target system. But in recent years, some other tools, such as masscan or rustscan, are also becoming popular because the tools scan faster than nmap. It's recommened to do as stealth scan (SYN scan) by adding the option -sS. Also it's prefered to add -T2 flag for being polite.
category: pwn
triggers: [port scan, general, unknown, port, scan]
tools: [nmap, curl, docker]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-exploit-notes-2b55fa3db934
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# port scan

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-2b55fa3db934.json` (`TECH-5308E0D0D3D6A5FC`)
**Source validation:** `imported`

## When to use

- port scan
- general
- Unknown

## Steps

### 1. Nmap

Nmap is still the most commonly used tool when scanning ports of the target system. But in recent years, some other tools, such as masscan or rustscan, are also becoming popular because the tools scan faster than nmap. It's recommened to do as stealth scan (SYN scan) by adding the option -sS. Also it's prefered to add -T2 flag for being polite.

```bash
# -sS: SYN Scan
# -sV: Service/Version detection
# -sC: Default NSE (script)
# -T2: Timing template.
# -p-: Scan all ports
sudo nmap -sSVC -p-  -T2
sudo nmap -sSVC -p 1-65535 
# -p 1000-1500: Scan ports from 1000 to 1500
sudo nmap -sSVC -p 1000-1500 

# If port scanning on CTF not real organization, use `--min-rate` for increase scan speed.
# --min-rate: Send packets no slower than  per second
sudo nmap -sSVC -p-  --min-rate 1000

# -A: All detection
sudo nmap -sS -A
```

### 2. UDP Scan

Sometimes you need the UDP scan.

```bash
nmap -sU --top-ports 25 
nmap -sU --top-ports 50 --open
```

### 3. Using Proxychains

First start Tor service. To execute the nmap with proxychains, add the proxychains command before the nmap command.

```bash
sudo service tor start
sudo service tor status
```

### 4. Using Proxychains (command 2)

First start Tor service. To execute the nmap with proxychains, add the proxychains command before the nmap command.

```bash
sudo proxychains nmap -sS
```

### 5. Port Knocking

Port knocking is a method of establishing a connection to a networked computer that has no open ports. After that, check if ports opened.

```bash
for i in   ;do nmap -Pn -p $i --host-timeout 201 --max-retries 0 ;done

# or we can use `curl` command for knocking ports.
# -m: max time in seconds
curl : -m 1
curl : -m 1
curl : -m 1
```

### 6. Port Knocking (command 2)

Port knocking is a method of establishing a connection to a networked computer that has no open ports. After that, check if ports opened.

```bash
nmap
```

### 7. Massscan

Masscan is a TCP port scanner. It is faster than nmap.

```bash
masscan /16
masscan /24

# -p: Ports
masscan /16 -p 80,443
masscan /16 -p 22-80
masscan /16 -p 0-65535
# --top-ports
masscan /16 --top-ports 100
```

### 8. RustScan

RustScan is the modern port scanner. It is faster than nmap. We can also use the Nmap arguments as below.

```bash
# -a: Addresses
# --ulimit: Limit system resource amounts
rustscan -a , --ulimit 5000
rustscan -a 'hosts.txt' --ulimit 5000

# CIDR
rustscan -a {target_ip}/30

# -p: Ports
rustscan -a  -p 22,80

# Using Docker image (recommended way by the RustScan official)
# -u 0: Run as root
# -it: Interactive mode
# --rm: Remove the container after finishing to execute
docker run -u 0 -it --rm --name rustscan rustscan/rustscan:2.1.1 -a  -- -sSVC
```

### 9. RustScan (command 2)

RustScan is the modern port scanner. It is faster than nmap. We can also use the Nmap arguments as below.

```bash
rustscan -a  -- -sSVC
rustscan -a  -- -sS -A
```

## Placeholders to review

`SYN`, `NSE`, `CIDR`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
