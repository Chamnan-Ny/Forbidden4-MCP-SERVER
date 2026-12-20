# OpenPirate

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4BF090A75B1299B8`
> Repository: HeroCTF/HeroCTF_v5
> Original path: OSINT/OpenPirate/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/OSINT/OpenPirate/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `domain_investigation`
**Platform:** HeroCTF V 5
**Difficulty:** 

## Description

A pirate runs a website that sells counterfeit goods, it is available under the name heroctf.pirate. However, we can't get our hands on it, can you help us? Your goal is to find a way to access this website. Format : <REDACTED_FLAG> Author : xanhacks

## Concept

A pirate runs a website that sells counterfeit goods, it is available under the name heroctf.pirate. However, we can't get our hands on it, can you help us? Your goal is to find a way to access this website. Format : <REDACTED_FLAG> Author : xanhacks

## Objective

Reproduce the documented solution for OpenPirate and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Using nslookup

## Tools

nslookup

## Phases

### analysis: Using nslookup

You can resolve the heroctf.pirate IP address using one of OpenNIC's DNS servers. You can find the list on their website. Then, you can visit http://{target_ip} to obtain the flag.

```bash
nslookup
server {target_ip} # ns1.fr
Default server: {target_ip}
Address: {target_ip}#53
heroctf.pirate
;; communications error to {target_ip}#53: timed out
Server:         {target_ip}
Address:        {target_ip}#53

Name:   heroctf.pirate
Address: {target_ip}
```

## Source

- Repository: `HeroCTF/HeroCTF_v5`
- Path: `OSINT/OpenPirate/README.md`
- Commit: `2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0`
- URL: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/OSINT/OpenPirate/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
