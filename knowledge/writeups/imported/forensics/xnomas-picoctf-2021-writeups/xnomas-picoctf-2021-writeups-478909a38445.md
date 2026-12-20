# Wireshark doo dooo do doo...

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0068EA0710CD3E5F`
> Repository: xnomas/PicoCTF-2021-Writeups
> Original path: Wireshark_doo_dooo_do_doo/README.md
> Source: https://github.com/xnomas/PicoCTF-2021-Writeups/blob/efe24043674b05bc524142d193a3d70ab2c4f148/Wireshark_doo_dooo_do_doo/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

Since we received a .pcap file, I opened it up in wireshark. Lets have a look: I can see some http traffic. And since my tactic for wireshark in CTFs is to start with this filter: Or even better, with this filer: Damn! It's all kerberos encrypted traffic.. or is it? Scroll all the way down (with the 200 OK filter on): Great! Finally something normal! Now just do the following: And this pops out: Huzzah!

## Concept

Since we received a .pcap file, I opened it up in wireshark. Lets have a look: I can see some http traffic. And since my tactic for wireshark in CTFs is to start with this filter: Or even better, with this filer: Damn! It's all kerberos encrypted traffic.. or is it? Scroll all the way down (with the 200 OK filter on): Great! Finally something normal! Now just do the following: And this pops out: Huzzah!

## Objective

Reproduce the documented solution for Wireshark doo dooo do doo... and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Wireshark

## Tools

file, wireshark

## Phases

### analysis: Wireshark

Since we received a .pcap file, I opened it up in wireshark. Lets have a look: I can see some http traffic. And since my tactic for wireshark in CTFs is to start with this filter: Or even better, with this filer: Damn! It's all kerberos encrypted traffic.. or is it? Scroll all the way down (with the 200 OK filter on): Great! Finally something normal! Now just do the following: And this pops out: Huzzah!

Documented artifact:
http.response.code == 200

**Expected:** GET / HTTP/1.1
Host: {target_ip}
Connection: keep-alive
Cache-Control: max-age=0
Upgrade-Insecure-Requests: 1
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/84.0.4147.105 Safari/537.36
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9
Accept-Encoding: gzip, deflate
Accept-Language: en-US,en;q=0.9

HTTP/1.1 200 OK
Date: Mon, 10 Aug 2020 01:51:45 GMT
Server: Apache/2.4.29 (Ubuntu)
Last-Modified: Fri, 07 Aug 2020 00:45:02 GMT
ETag: "2f-5ac3eea4fcf01"
Accept-Ranges: bytes
Content-Length: 47
Keep-Alive: timeout=5, max=100
Connection: Keep-Alive
Content-Type: text/html

Gur synt vf <REDACTED_FLAG>

## Source

- Repository: `xnomas/PicoCTF-2021-Writeups`
- Path: `Wireshark_doo_dooo_do_doo/README.md`
- Commit: `efe24043674b05bc524142d193a3d70ab2c4f148`
- URL: https://github.com/xnomas/PicoCTF-2021-Writeups/blob/efe24043674b05bc524142d193a3d70ab2c4f148/Wireshark_doo_dooo_do_doo/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
