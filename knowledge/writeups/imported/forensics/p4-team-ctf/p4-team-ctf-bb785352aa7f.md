# Forensics 100 (forensics, 100p, ? solved)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6EFD9CD4462BC963`
> Repository: p4-team/ctf
> Original path: 2019-09-07-trendmicro-quals/forensics_100/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2019-09-07-trendmicro-quals/forensics_100/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** 2019 09 07 Trendmicro Quals
**Difficulty:** 

## Description

Public 2019 09 07 trendmicro quals write-up for Forensics 100 (forensics, 100p, ? solved).

## Concept

Public 2019 09 07 trendmicro quals write-up for Forensics 100 (forensics, 100p, ? solved).

## Objective

Reproduce the documented solution for Forensics 100 (forensics, 100p, ? solved) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python, wireshark

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
Knock Knock
Who's there?
Flag Seeker
Go seek to a different place

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** GET /data HTTP/1.1
Host: {target_ip}
User-Agent: Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:68.0) Gecko/20100101 Firefox/68.0
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8
Accept-Language: en-US,en;q=0.5
Accept-Encoding: gzip, deflate
DNT: 1
Connection: keep-alive
Upgrade-Insecure-Requests: 1

HTTP/1.1 200 OK
Date: Tue, 16 Jul 2019 13:07:59 GMT
Server: Apache/2.4.27 (Debian)
Last-Modified: Tue, 16 Jul 2019 12:59:09 GMT
ETag: "b427d-58dcbf14ab2b2"
Accept-Ranges: bytes
Content-Length: 737917
Keep-Alive: timeout=5, max=100
Connection: Keep-Alive

PAYLOAD

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
"".join(map(chr,[84,77,67,84,70,123,75,110,48,99,107,74,117,53,116,111,78,116,104,51,114,49,103,104,116,100,48,48,114,125]))
```

## Source

- Repository: `p4-team/ctf`
- Path: `2019-09-07-trendmicro-quals/forensics_100/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2019-09-07-trendmicro-quals/forensics_100/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
