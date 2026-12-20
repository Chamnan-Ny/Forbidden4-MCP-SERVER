# Wireshark doo dooo do doo...

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-939CA13AABC15EA8`
> Repository: Dvd848/CTFs
> Original path: 2021_picoCTF/Wireshark_doo_dooo_do_doo.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_picoCTF/Wireshark_doo_dooo_do_doo.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** picoCTF
**Difficulty:** 

## Description

Can you find the flag? A network capture was attached.

## Concept

Can you find the flag? A network capture was attached.

## Objective

Reproduce the documented solution for Wireshark doo dooo do doo... and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)

## Tools

wireshark, tshark, cyberchef

## Phases

### exploitation: Solution

We get a network capture with mainly HTTP traffic: Scanning through the streams, we see this at stream #5: Looks like a simple encryption of the flag. Perhaps ROT13? The flag: <REDACTED_FLAG>

```bash
┌──(user@kali)-[/media/sf_CTFs/pico/Wireshark_doo_dooo_do_doo]
└─$ tshark -qz io,phs -r shark1.pcapng

===================================================================
Protocol Hierarchy Statistics
Filter:

eth                                      frames:987 bytes:1524814
  ip                                     frames:985 bytes:1524716
    tcp                                  frames:985 bytes:1524716
      http                               frames:288 bytes:1158734
        tcp.segments                     frames:142 bytes:1078777
        mime_multipart                   frames:142 bytes:78526
          tcp.segments                   frames:142 bytes:78526
        data-text-lines                  frames:2 bytes:695
      tls                                frames:43 bytes:75441
        tcp.segments                     frames:2 bytes:6576
  arp                                    frames:2 bytes:98
===================================================================
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/pico/Wireshark_doo_dooo_do_doo]
└─$ tshark -r shark1.pcapng -qz follow,tcp,ascii,5

===================================================================
Follow: tcp,ascii
Filter: tcp.stream eq 5
Node 0: {target_ip}:64093
Node 1: {target_ip}:80
447
GET / HTTP/1.1
Host: {target_ip}
Connection: keep-alive
Cache-Control: max-age=0
Upgrade-Insecure-Requests: 1
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/84.0.4147.105 Safari/537.36
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9
Accept-Encoding: gzip, deflate
Accept-Language: en-US,en;q=0.9

        330
HTTP/1.1 200 OK
Date: Mon, 10 Aug 2020 01:51:45 GMT
Server: Apache/2.4.29 (Ubuntu)
Last-Modified: Fri, 07 Aug 2020 00:45:02 GMT
ETag: "2f-5ac3eea4fcf01"
Accept-Ranges: bytes
Content-Length: 47
Keep-Alive: timeout=5, max=100
Connection: Keep-Alive
Content-Type: text/h

### exploitation: Solution (command 2)

We get a network capture with mainly HTTP traffic: Scanning through the streams, we see this at stream #5: Looks like a simple encryption of the flag. Perhaps ROT13? The flag: <REDACTED_FLAG>

```bash
┌──(user@kali)-[/media/sf_CTFs/pico/Wireshark_doo_dooo_do_doo]
└─$ node
const chef = require("/home/user/utils/CyberChef/");
undefined
chef.ROT13("Gur synt vf <REDACTED_FLAG>");
The flag is <REDACTED_FLAG>
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/pico/Wireshark_doo_dooo_do_doo]
└─$ tshark -r shark1.pcapng -qz follow,tcp,ascii,5

===================================================================
Follow: tcp,ascii
Filter: tcp.stream eq 5
Node 0: {target_ip}:64093
Node 1: {target_ip}:80
447
GET / HTTP/1.1
Host: {target_ip}
Connection: keep-alive
Cache-Control: max-age=0
Upgrade-Insecure-Requests: 1
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/84.0.4147.105 Safari/537.36
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9
Accept-Encoding: gzip, deflate
Accept-Language: en-US,en;q=0.9

        330
HTTP/1.1 200 OK
Date: Mon, 10 Aug 2020 01:51:45 GMT
Server: Apache/2.4.29 (Ubuntu)
Last-Modified: Fri, 07 Aug 2020 00:45:02 GMT
ETag: "2f-5ac3eea4fcf01"
Accept-Ranges: bytes
Content-Length: 47
Keep-Alive: timeout=5, max=100
Connection: Keep-Alive
Content-Type: text/h

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_picoCTF/Wireshark_doo_dooo_do_doo.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_picoCTF/Wireshark_doo_dooo_do_doo.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
