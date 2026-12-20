---
id: challenge-takeover-919be4
name: TakeOver
description: Welcome to my another writeup! In this TryHackMe TakeOver room, you'll learn: Subdomain enumeration, virtual host enumeration, inspecting SSL certificate in the browser! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆
category: osint
triggers: [takeover, domain_investigation, tryhackme]
tools: [nmap, ffuf, curl]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-9c5e20c23cc3
source_type: challenge
version: 1.0.0
level: technique
depends_on: [osint-category-overview]
references: [skill:osint-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# TakeOver

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-9c5e20c23cc3.json` (`TECH-E765FC3CEDBA14B4`)
**Source validation:** `imported`

## When to use

- TakeOver
- domain_investigation
- TryHackMe

## Steps

### 1. Service Enumeration

As usual, scan the machine for open ports via rustscan! Rustscan: According to rustscan result, we have 3 ports are opened:

**Expected:** ┌[root♥siunam]-(~/ctf/thm/ctf/TakeOver)-[2023.01.22|12:02:55(HKT)] └> export RHOSTS={target_ip} ┌[root♥siunam]-(~/ctf/thm/ctf/TakeOver)-[2023.01.22|12:03:01(HKT)] └> rustscan --ulimit 5000 -b 4500 -t 2000 --range 1-65535 $RHOSTS -- -sC -sV -oN rustscan/rustscan.txt [...] PORT STATE SERVICE REASON VERSION 22/tcp open ssh syn-ack ttl 63 OpenSSH 8.2p1 Ubuntu 4ubuntu0.4 (Ubuntu Linux; protocol 2.0) | ssh-hostkey: | 3072 dd29a70c05691ff6260ad928cd40f020 (RSA) | ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABgQD

### 2. HTTP on Port 80

Adding a new host to /etc/hosts: Home page: When we go to /, it redirects me to the HTTPS one.

```bash
┌[root♥siunam]-(~/ctf/thm/ctf/TakeOver)-[2023.01.22|12:03:39(HKT)]
└> echo "$RHOSTS futurevera.thm" >> /etc/hosts
```

### 3. HTTP on Port 80 (command 2)

Adding a new host to /etc/hosts: Home page: When we go to /, it redirects me to the HTTPS one.

```bash
┌[root♥siunam]-(~/ctf/thm/ctf/TakeOver)-[2023.01.22|12:05:30(HKT)]
└> curl -v http://futurevera.thm/
*   Trying {target_ip}:80...
* Connected to futurevera.thm ({target_ip}) port 80 (#0)
GET / HTTP/1.1
Host: futurevera.thm
User-Agent: curl/7.87.0
Accept: */*
>
* Mark bundle as not supporting multiuse
< HTTP/1.1 302 Found
< Date: Sun, 22 Jan 2023 04:05:31 GMT
< Server: Apache/2.4.41 (Ubuntu)
< Location: https://futurevera.thm/
< Content-Length: 0
< Content-Type: text/html; charset=UTF-8
<
```

### 4. HTTPS on Port 443

Home page: Accept the SSL self signed certificate: It seems like this website is a Bootstrap template page. In the rustscan + nmap scanning result, we found this: Hmm... No "Subject Alt Names"? (A common method to enumerate subdomains) Speaking of subdomain, let's fuzz subdomains via ffuf in HTTP port: Found 2 subdomains in HTTP port: portal, payroll Let's add those 2 subdomains to /etc/hosts: Umm... Those 2 subdomains only availiable via internal VPN... Now, we can fuzz subdomains in HTTPS port

```bash
| ssl-cert: Subject: commonName=futurevera.thm/organizationName=Futurevera/stateOrProvinceName=Oregon/countryName=US/localityName=Portland/organizationalUnitName=Thm
| Issuer: commonName=futurevera.thm/organizationName=Futurevera/stateOrProvinceName=Oregon/countryName=US/localityName=Portland/organizationalUnitName=Thm
```

**Expected:** ┌[root♥siunam]-(~/ctf/thm/ctf/TakeOver)-[2023.01.22|13:22:12(HKT)] └> ffuf -w /usr/share/seclists/Discovery/DNS/bitquark-subdomains-top100000.txt -u http://futurevera.thm/ -H "Host: FUZZ.futurevera.thm" -fw 1 -t 100 [...] portal [Status: 200, Size: 69, Words: 9, Lines: 2, Duration: 4620ms] payroll [Status: 200, Size: 70, Words: 9, Lines: 2, Duration: 240ms] ... ┌[root♥siunam]-(~/ctf/thm/ctf/TakeOver)-[2023.01.22|13:34:23(HKT)] └> ffuf -w wordlist.txt -u https://$RHOSTS/ -H "Host: FUZZ.futurevera

### 5. HTTPS on Port 443 (command 2)

Home page: Accept the SSL self signed certificate: It seems like this website is a Bootstrap template page. In the rustscan + nmap scanning result, we found this: Hmm... No "Subject Alt Names"? (A common method to enumerate subdomains) Speaking of subdomain, let's fuzz subdomains via ffuf in HTTP port: Found 2 subdomains in HTTP port: portal, payroll Let's add those 2 subdomains to /etc/hosts: Umm... Those 2 subdomains only availiable via internal VPN... Now, we can fuzz subdomains in HTTPS port

```bash
┌[root♥siunam]-(~/ctf/thm/ctf/TakeOver)-[2023.01.22|13:24:02(HKT)]
└> nano /etc/hosts
{target_ip} futurevera.thm portal.futurevera.thm payroll.futurevera.thm
```

**Expected:** ┌[root♥siunam]-(~/ctf/thm/ctf/TakeOver)-[2023.01.22|13:22:12(HKT)] └> ffuf -w /usr/share/seclists/Discovery/DNS/bitquark-subdomains-top100000.txt -u http://futurevera.thm/ -H "Host: FUZZ.futurevera.thm" -fw 1 -t 100 [...] portal [Status: 200, Size: 69, Words: 9, Lines: 2, Duration: 4620ms] payroll [Status: 200, Size: 70, Words: 9, Lines: 2, Duration: 240ms] ... ┌[root♥siunam]-(~/ctf/thm/ctf/TakeOver)-[2023.01.22|13:34:23(HKT)] └> ffuf -w wordlist.txt -u https://$RHOSTS/ -H "Host: FUZZ.futurevera

### 6. HTTPS on Port 443 (command 3)

Home page: Accept the SSL self signed certificate: It seems like this website is a Bootstrap template page. In the rustscan + nmap scanning result, we found this: Hmm... No "Subject Alt Names"? (A common method to enumerate subdomains) Speaking of subdomain, let's fuzz subdomains via ffuf in HTTP port: Found 2 subdomains in HTTP port: portal, payroll Let's add those 2 subdomains to /etc/hosts: Umm... Those 2 subdomains only availiable via internal VPN... Now, we can fuzz subdomains in HTTPS port

```bash
┌[root♥siunam]-(~/ctf/thm/ctf/TakeOver)-[2023.01.22|13:24:56(HKT)]
└> curl http://portal.futurevera.thm/
 portal.futurevera.thm is only availiable via internal VPN 
┌[root♥siunam]-(~/ctf/thm/ctf/TakeOver)-[2023.01.22|13:25:00(HKT)]
└> curl http://payroll.futurevera.thm/
 payroll.futurevera.thm is only availiable via internal VPN
```

**Expected:** ┌[root♥siunam]-(~/ctf/thm/ctf/TakeOver)-[2023.01.22|13:22:12(HKT)] └> ffuf -w /usr/share/seclists/Discovery/DNS/bitquark-subdomains-top100000.txt -u http://futurevera.thm/ -H "Host: FUZZ.futurevera.thm" -fw 1 -t 100 [...] portal [Status: 200, Size: 69, Words: 9, Lines: 2, Duration: 4620ms] payroll [Status: 200, Size: 70, Words: 9, Lines: 2, Duration: 240ms] ... ┌[root♥siunam]-(~/ctf/thm/ctf/TakeOver)-[2023.01.22|13:34:23(HKT)] └> ffuf -w wordlist.txt -u https://$RHOSTS/ -H "Host: FUZZ.futurevera

## Placeholders to review

`HKT`, `RHOSTS`, `GET`, `GMT`, `VPN`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
