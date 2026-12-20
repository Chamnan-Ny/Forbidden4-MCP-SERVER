# TakeOver

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E765FC3CEDBA14B4`
> Repository: siunam321/CTF-Writeups
> Original path: TryHackMe/TakeOver/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/TryHackMe/TakeOver/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `domain_investigation`
**Platform:** TryHackMe
**Difficulty:** 

## Description

Welcome to my another writeup! In this TryHackMe TakeOver room, you'll learn: Subdomain enumeration, virtual host enumeration, inspecting SSL certificate in the browser! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆

## Concept

Welcome to my another writeup! In this TryHackMe TakeOver room, you'll learn: Subdomain enumeration, virtual host enumeration, inspecting SSL certificate in the browser! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆

## Objective

Reproduce the documented solution for TakeOver and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Service Enumeration
- HTTP on Port 80
- HTTP on Port 80 (command 2)
- HTTPS on Port 443

## Tools

nmap, ffuf, curl

## Phases

### enumeration: Service Enumeration

As usual, scan the machine for open ports via rustscan! Rustscan: According to rustscan result, we have 3 ports are opened:

**Expected:** ┌[root♥siunam]-(~/ctf/thm/ctf/TakeOver)-[2023.01.22|12:02:55(HKT)]
└> export RHOSTS={target_ip}  
┌[root♥siunam]-(~/ctf/thm/ctf/TakeOver)-[2023.01.22|12:03:01(HKT)]
└> rustscan --ulimit 5000 -b 4500 -t 2000 --range 1-65535 $RHOSTS -- -sC -sV -oN rustscan/rustscan.txt
[...]
PORT    STATE SERVICE  REASON         VERSION
22/tcp  open  ssh      syn-ack ttl 63 OpenSSH 8.2p1 Ubuntu 4ubuntu0.4 (Ubuntu Linux; protocol 2.0)
| ssh-hostkey: 
|   3072 dd29a70c05691ff6260ad928cd40f020 (RSA)
| ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABgQDJYXIbsuzRQDZhDmxc3ysgKo1zGHLwFIgTVOUzY7mUBk6pvX9WRlNRq/QE/I2AcViSdL99H7XGs2AE1yQBvE5z2abvIvRhAnViXcTMTMg0jwXuEN8FJMMK7PLFZTI+BoUmHH+aNKKGEOtpqM8IlBcujC9fkHsfcTuEUOsf1oB4rh56MRXgk1BI0G0HZ1tATZ0oka+JdQo3q092bjnhB78Jt636GfRSlRtFeW9XWsLX9/inRe1xw0r6l7QkN3Q0eTohHLEhQBoEVoxJ2duc/Nx/BZDWK101eI9OW4wG3Mt169HE4QuU0G7XhkskQZnmDhqjtmrqrQ3TEsX9PrGVc6UHrdqj7ylLhshz1sYqPj6xb1uANZk5FExEQe9D3vbS5Z0Nrnopo4jMokCii8t/ZY8iHn3aWcPlnf3mT7vLOcbKt8Q/bUyxptOfoTwb+4qx5rwC9uPK5yH74XhQ165R7wBwywmzW3

### analysis: HTTP on Port 80

Adding a new host to /etc/hosts: Home page: When we go to /, it redirects me to the HTTPS one.

```bash
┌[root♥siunam]-(~/ctf/thm/ctf/TakeOver)-[2023.01.22|12:03:39(HKT)]
└> echo "$RHOSTS futurevera.thm" >> /etc/hosts
```

### analysis: HTTP on Port 80 (command 2)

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

### analysis: HTTPS on Port 443

Home page: Accept the SSL self signed certificate: It seems like this website is a Bootstrap template page. In the rustscan + nmap scanning result, we found this: Hmm... No "Subject Alt Names"? (A common method to enumerate subdomains) Speaking of subdomain, let's fuzz subdomains via ffuf in HTTP port: Found 2 subdomains in HTTP port: portal, payroll Let's add those 2 subdomains to /etc/hosts: Umm... Those 2 subdomains only availiable via internal VPN... Now, we can fuzz subdomains in HTTPS port

```bash
| ssl-cert: Subject: commonName=futurevera.thm/organizationName=Futurevera/stateOrProvinceName=Oregon/countryName=US/localityName=Portland/organizationalUnitName=Thm
| Issuer: commonName=futurevera.thm/organizationName=Futurevera/stateOrProvinceName=Oregon/countryName=US/localityName=Portland/organizationalUnitName=Thm
```

**Expected:** ┌[root♥siunam]-(~/ctf/thm/ctf/TakeOver)-[2023.01.22|13:22:12(HKT)]
└> ffuf -w /usr/share/seclists/Discovery/DNS/bitquark-subdomains-top100000.txt -u http://futurevera.thm/ -H "Host: FUZZ.futurevera.thm" -fw 1 -t 100
[...]
portal                  [Status: 200, Size: 69, Words: 9, Lines: 2, Duration: 4620ms]
payroll                 [Status: 200, Size: 70, Words: 9, Lines: 2, Duration: 240ms]
...
┌[root♥siunam]-(~/ctf/thm/ctf/TakeOver)-[2023.01.22|13:34:23(HKT)]
└> ffuf -w wordlist.txt -u https://$RHOSTS/ -H "Host: FUZZ.futurevera.thm" -fs 4605 -t 100 
[...]
blog                    [Status: 200, Size: 3838, Words: 1326, Lines: 81, Duration: 267ms]
support                 [Status: 200, Size: 1522, Words: 367, Lines: 34, Duration: 251ms]
blog                    [Status: 200, Size: 3838, Words: 1326, Lines: 81, Duration: 245ms]
Blog                    [Status: 200, Size: 3838, Words: 1326, Lines: 81, Duration: 247ms]
support                 [Status: 200, Size: 1522, Words: 367, Lines: 34, Duration: 242ms]
blog                    [Status: 200, Size: 3838, Words: 1326, Lines: 81, Duration: 240ms]
support                 [Status: 200, Size: 1522, Words: 367, Lines: 34, Duration: 284ms]
supp

### analysis: HTTPS on Port 443 (command 2)

Home page: Accept the SSL self signed certificate: It seems like this website is a Bootstrap template page. In the rustscan + nmap scanning result, we found this: Hmm... No "Subject Alt Names"? (A common method to enumerate subdomains) Speaking of subdomain, let's fuzz subdomains via ffuf in HTTP port: Found 2 subdomains in HTTP port: portal, payroll Let's add those 2 subdomains to /etc/hosts: Umm... Those 2 subdomains only availiable via internal VPN... Now, we can fuzz subdomains in HTTPS port

```bash
┌[root♥siunam]-(~/ctf/thm/ctf/TakeOver)-[2023.01.22|13:24:02(HKT)]
└> nano /etc/hosts
{target_ip} futurevera.thm portal.futurevera.thm payroll.futurevera.thm
```

**Expected:** ┌[root♥siunam]-(~/ctf/thm/ctf/TakeOver)-[2023.01.22|13:22:12(HKT)]
└> ffuf -w /usr/share/seclists/Discovery/DNS/bitquark-subdomains-top100000.txt -u http://futurevera.thm/ -H "Host: FUZZ.futurevera.thm" -fw 1 -t 100
[...]
portal                  [Status: 200, Size: 69, Words: 9, Lines: 2, Duration: 4620ms]
payroll                 [Status: 200, Size: 70, Words: 9, Lines: 2, Duration: 240ms]
...
┌[root♥siunam]-(~/ctf/thm/ctf/TakeOver)-[2023.01.22|13:34:23(HKT)]
└> ffuf -w wordlist.txt -u https://$RHOSTS/ -H "Host: FUZZ.futurevera.thm" -fs 4605 -t 100 
[...]
blog                    [Status: 200, Size: 3838, Words: 1326, Lines: 81, Duration: 267ms]
support                 [Status: 200, Size: 1522, Words: 367, Lines: 34, Duration: 251ms]
blog                    [Status: 200, Size: 3838, Words: 1326, Lines: 81, Duration: 245ms]
Blog                    [Status: 200, Size: 3838, Words: 1326, Lines: 81, Duration: 247ms]
support                 [Status: 200, Size: 1522, Words: 367, Lines: 34, Duration: 242ms]
blog                    [Status: 200, Size: 3838, Words: 1326, Lines: 81, Duration: 240ms]
support                 [Status: 200, Size: 1522, Words: 367, Lines: 34, Duration: 284ms]
supp

### analysis: HTTPS on Port 443 (command 3)

Home page: Accept the SSL self signed certificate: It seems like this website is a Bootstrap template page. In the rustscan + nmap scanning result, we found this: Hmm... No "Subject Alt Names"? (A common method to enumerate subdomains) Speaking of subdomain, let's fuzz subdomains via ffuf in HTTP port: Found 2 subdomains in HTTP port: portal, payroll Let's add those 2 subdomains to /etc/hosts: Umm... Those 2 subdomains only availiable via internal VPN... Now, we can fuzz subdomains in HTTPS port

```bash
┌[root♥siunam]-(~/ctf/thm/ctf/TakeOver)-[2023.01.22|13:24:56(HKT)]
└> curl http://portal.futurevera.thm/
 portal.futurevera.thm is only availiable via internal VPN 
┌[root♥siunam]-(~/ctf/thm/ctf/TakeOver)-[2023.01.22|13:25:00(HKT)]
└> curl http://payroll.futurevera.thm/
 payroll.futurevera.thm is only availiable via internal VPN
```

**Expected:** ┌[root♥siunam]-(~/ctf/thm/ctf/TakeOver)-[2023.01.22|13:22:12(HKT)]
└> ffuf -w /usr/share/seclists/Discovery/DNS/bitquark-subdomains-top100000.txt -u http://futurevera.thm/ -H "Host: FUZZ.futurevera.thm" -fw 1 -t 100
[...]
portal                  [Status: 200, Size: 69, Words: 9, Lines: 2, Duration: 4620ms]
payroll                 [Status: 200, Size: 70, Words: 9, Lines: 2, Duration: 240ms]
...
┌[root♥siunam]-(~/ctf/thm/ctf/TakeOver)-[2023.01.22|13:34:23(HKT)]
└> ffuf -w wordlist.txt -u https://$RHOSTS/ -H "Host: FUZZ.futurevera.thm" -fs 4605 -t 100 
[...]
blog                    [Status: 200, Size: 3838, Words: 1326, Lines: 81, Duration: 267ms]
support                 [Status: 200, Size: 1522, Words: 367, Lines: 34, Duration: 251ms]
blog                    [Status: 200, Size: 3838, Words: 1326, Lines: 81, Duration: 245ms]
Blog                    [Status: 200, Size: 3838, Words: 1326, Lines: 81, Duration: 247ms]
support                 [Status: 200, Size: 1522, Words: 367, Lines: 34, Duration: 242ms]
blog                    [Status: 200, Size: 3838, Words: 1326, Lines: 81, Duration: 240ms]
support                 [Status: 200, Size: 1522, Words: 367, Lines: 34, Duration: 284ms]
supp

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `TryHackMe/TakeOver/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/TryHackMe/TakeOver/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
