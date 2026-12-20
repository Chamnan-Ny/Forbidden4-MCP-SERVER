# WIP: Sunset: Dawn 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-96DFB2DF0BA099CB`
> Repository: ChrisPritchard/ctf-writeups
> Original path: vulnhub/wip-sunset-dawn-2.md
> Source: https://github.com/ChrisPritchard/ctf-writeups/blob/44f7d6b618d32e84c253de469c92d5eaefad8602/vulnhub/wip-sunset-dawn-2.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `networking`
**Platform:** Unknown
**Difficulty:** 

## Description

Doing a nmap scan revealed 80 and two non-standard ports: A deep scan, nikto etc didn't reveal anything of interest. The website contained a standard banner, and a download like: I downloaded the dawn.zip, which contained a windows executable dawn.exe plus a readme.txt containing:

## Concept

Doing a nmap scan revealed 80 and two non-standard ports: A deep scan, nikto etc didn't reveal anything of interest. The website contained a standard banner, and a download like: I downloaded the dawn.zip, which contained a windows executable dawn.exe plus a readme.txt containing:

## Objective

Reproduce the documented solution for WIP: Sunset: Dawn 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Recon
- Recon (command 2)
- Recon (command 3)

## Tools

nmap, nikto

## Phases

### recon: Recon

Doing a nmap scan revealed 80 and two non-standard ports: A deep scan, nikto etc didn't reveal anything of interest. The website contained a standard banner, and a download like: I downloaded the dawn.zip, which contained a windows executable dawn.exe plus a readme.txt containing:

```bash
nmap -p- {target_ip}
Starting Nmap 7.80 ( https://nmap.org ) at 2020-03-18 17:37 EDT
mass_dns: warning: Unable to determine any DNS servers. Reverse DNS is disabled. Try using --system-dns or specify valid servers with --dns-servers
Nmap scan report for {target_ip}
Host is up (0.0021s latency).
Not shown: 65532 closed ports
PORT     STATE SERVICE
80/tcp   open  http
1435/tcp open  ibm-cics
1985/tcp open  hsrp

Nmap done: 1 IP address (1 host up) scanned in 7.70 seconds
```

**Expected:** revealed 80 and two non-standard ports: A deep scan, nikto etc didn't reveal anything of interest.

### recon: Recon (command 2)

Doing a nmap scan revealed 80 and two non-standard ports: A deep scan, nikto etc didn't reveal anything of interest. The website contained a standard banner, and a download like: I downloaded the dawn.zip, which contained a windows executable dawn.exe plus a readme.txt containing:

Documented artifact:
Website currently under construction, try again later.

In case you are suffering from any kind of inconvenience with your device provided by the corporation please contact with IT support as soon as possible, however, if you are not affiliated by any means with "Non-Existent Corporation and Associates" (NECA) LEAVE THIS SITE RIGHT NOW.
News:

    Due the last breach that the organization has suffered from and yet no explanation for such attempt of disruption was compiled; NECA has come to a solution, which was to close all services and unite them in once, therefore, creating the "Dawn" server. It can be downloaded from here. A client is currently under development.
    The camera feeds have been successfully installed.
    The personal has been updated. 

Things we need to implement:

    IDS and WAF software.
    A brand new blue team, capable of detecting and repelling malicious actors.

**Expected:** revealed 80 and two non-standard ports: A deep scan, nikto etc didn't reveal anything of interest.

### recon: Recon (command 3)

Doing a nmap scan revealed 80 and two non-standard ports: A deep scan, nikto etc didn't reveal anything of interest. The website contained a standard banner, and a download like: I downloaded the dawn.zip, which contained a windows executable dawn.exe plus a readme.txt containing:

Documented artifact:
DAWN Multi Server - Version 1.1

Important:

Due the lack of implementation of the Dawn client, many issues may be experienced, such as the message not being delivered. In order to make sure the connection is finished and the message well received, send a NULL-byte at the ending of your message. 
Also, the service may crash after several requests.

Sorry for the inconvenience!

**Expected:** revealed 80 and two non-standard ports: A deep scan, nikto etc didn't reveal anything of interest.

## Source

- Repository: `ChrisPritchard/ctf-writeups`
- Path: `vulnhub/wip-sunset-dawn-2.md`
- Commit: `44f7d6b618d32e84c253de469c92d5eaefad8602`
- URL: https://github.com/ChrisPritchard/ctf-writeups/blob/44f7d6b618d32e84c253de469c92d5eaefad8602/vulnhub/wip-sunset-dawn-2.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
