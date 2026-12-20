# admin panel

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B5D52178178C52C5`
> Repository: PlatyPew/picoctf-2018-writeup
> Original path: Forensics/admin panel/README.md
> Source: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/Forensics/admin%20panel/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

We captured some traffic logging into the admin panel, can you find the password?

## Concept

We captured some traffic logging into the admin panel, can you find the password?

## Objective

Reproduce the documented solution for admin panel and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

wireshark

## Phases

### exploitation: Solution

open data.pcap in wireshark and look through the data by following the packets, on tcp.stream 5 the plaintext password and username will be shown

Documented artifact:
POST /login HTTP/1.1
Host: {target_ip}
User-Agent: Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:59.0) Gecko/20100101 Firefox/59.0
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8
Accept-Language: en-US,en;q=0.5
Accept-Encoding: gzip, deflate
Referer: http://{target_ip}/
Content-Type: application/x-www-form-urlencoded
Content-Length: 53
Connection: keep-alive
Upgrade-Insecure-Requests: 1

user=admin&password=<REDACTED_SECRET>

## Source

- Repository: `PlatyPew/picoctf-2018-writeup`
- Path: `Forensics/admin panel/README.md`
- Commit: `ad54bf8c5fc919c35f93be749184c78db6deb7ef`
- URL: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/Forensics/admin%20panel/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
