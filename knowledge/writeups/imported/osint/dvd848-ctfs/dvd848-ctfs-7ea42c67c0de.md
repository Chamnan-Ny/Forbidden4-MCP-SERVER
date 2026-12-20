# Redis in the wild

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BBDFA94A153F3127`
> Repository: Dvd848/CTFs
> Original path: 2019_BSidesTLV/Redis_in_the_wild.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_BSidesTLV/Redis_in_the_wild.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `domain_investigation`
**Platform:** 2019 BSidesTLV
**Difficulty:** 

## Description

In order to evaluate your OSINT skills, we hid a server on the internet! All we share is the following things: Our server is located in Frankfurt and belongs to DigitalOcean. Our server has been indexed in shodan. Our server is running a Redis service that contains the flag by the key "flag" Your mission is to figure out and find our server, and then submit the flag!

## Concept

In order to evaluate your OSINT skills, we hid a server on the internet! All we share is the following things: Our server is located in Frankfurt and belongs to DigitalOcean. Our server has been indexed in shodan. Our server is running a Redis service that contains the flag by the key "flag" Your mission is to figure out and find our server, and then submit the flag!

## Objective

Reproduce the documented solution for Redis in the wild and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)

## Tools

netcat

## Phases

### exploitation: Solution

This one was pretty simple. Search Shodan for 'org:"DigitalOcean" city:Frankfurt Redis flag"'. The only result is: Connect to the server and request the flag:

Documented artifact:
{target_ip}

Property Name 	Value
area_code 	null
asn 	AS200130
city 	Frankfurt
country_code 	DE
country_code3 	DEU
country_name 	Germany
data.0._shodan.crawler 	545144fc95e7a7ef13ece5dbceb98ee386b37950
data.0._shodan.id 	null
data.0._shodan.module 	ssh
data.0._shodan.ptr 	True
data.0.cpe 	['cpe:/a:openbsd:openssh:7.6p1 Ubuntu-4ubuntu0.3']
data.0.data 	SSH-2.0-OpenSSH_7.6p1 Ubuntu-4ubuntu0.3 Key type: ssh-rsa Key: AAAAB3NzaC1yc2EAAAADAQABAAABAQC2d54zxb0xRv9HlqnMp1Qe/elxyhw9q7+jm/cEg2Fq+oQo hDKyrhRbXr+YOf/+QxeZdFNj6xHHRB9v+C2p9rArEI9k1QwTUgQFwhpqNGKLhDhdXWkxWoVmomRl elSVKK2pbq0URZlFscfgesZgUySoER8OXCJ2WS2mmY1CE0ho0u2MaATRk+7akTlGwn2RA/3x2gU0 wTPBOCQ8UyhHSEXiVbDWC0fXHkF8G6l18rXqKheHM913UY6AedHqhHpG0WRbOSt5p8J0pvDGOn5v teLhqfLz3WL6QBrQzzYSqLD9+qz6WJKIfUhkECLmPqwm4k5ZLly5ru2gA+v0aYls1HFB Fingerprint: 4e:9a:71:fc:a6:2b:4b:d5:ef:ec:cf:73:1d:02:e1:a2 Kex Algorithms: curve25519-sha256 curve25519-sha256@libssh.org ecdh-sha2-nistp256 ecdh-sha2-nistp384 ecdh-sha2-nistp521 diffie-hellman-group-exchange-sha256 diffie-hellman-group16-sha512 diffie-hellman-group18-sha512 diffie-hellman-group14-sha256 diffie-hellman-group14-sha1 Server Host Key Algorithms: ssh-rsa rsa-sha2-512 rsa-sha2-256 ecds

### exploitation: Solution (command 2)

This one was pretty simple. Search Shodan for 'org:"DigitalOcean" city:Frankfurt Redis flag"'. The only result is: Connect to the server and request the flag:

```bash
root@kali:/media/sf_CTFs/bsidestlv/Redis_in_the_wild# nc {target_ip} 6379
get flag
$26
<REDACTED_FLAG>
```

## Source

- Repository: `Dvd848/CTFs`
- Path: `2019_BSidesTLV/Redis_in_the_wild.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_BSidesTLV/Redis_in_the_wild.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
