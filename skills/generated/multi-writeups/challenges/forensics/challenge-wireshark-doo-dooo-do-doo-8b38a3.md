---
id: challenge-wireshark-doo-dooo-do-doo-8b38a3
name: Wireshark doo dooo do doo...
description: Since we received a .pcap file, I opened it up in wireshark. Lets have a look: I can see some http traffic. And since my tactic for wireshark in CTFs is to start with this filter: Or even better, with this filer: Damn! It's all kerberos encrypted traffic.. or is it? Scroll all the way down (with the 200 OK filter on): Great! Finally something normal! Now just do the following: And this pops out: Huzzah!
category: forensics
triggers: [wireshark doo dooo do doo..., network_forensics, unknown, wireshark, doo, dooo, doo...]
tools: [file, wireshark]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: xnomas-picoctf-2021-writeups-478909a38445
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Wireshark doo dooo do doo...

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `xnomas-picoctf-2021-writeups-478909a38445.json` (`TECH-0068EA0710CD3E5F`)
**Source validation:** `imported`

## When to use

- Wireshark doo dooo do doo...
- network_forensics
- Unknown

## Steps

### 1. Wireshark

Since we received a .pcap file, I opened it up in wireshark. Lets have a look: I can see some http traffic. And since my tactic for wireshark in CTFs is to start with this filter: Or even better, with this filer: Damn! It's all kerberos encrypted traffic.. or is it? Scroll all the way down (with the 200 OK filter on): Great! Finally something normal! Now just do the following: And this pops out: Huzzah! Documented artifact: http.response.code == 200

**Expected:** GET / HTTP/1.1 Host: {target_ip} Connection: keep-alive Cache-Control: max-age=0 Upgrade-Insecure-Requests: 1 User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/84.0.4147.105 Safari/537.36 Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9 Accept-Encoding: gzip, deflate Accept-Language: en-US,en;q=0.9 HTTP/1.1 200 OK Date: Mon, 10 Aug 2020 01:51:45 GMT Server: Apache

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
