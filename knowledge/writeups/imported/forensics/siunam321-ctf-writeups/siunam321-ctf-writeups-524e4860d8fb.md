# Web of Lies

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DEB26346202214E0`
> Repository: siunam321/CTF-Writeups
> Original path: RITSEC-CTF-2023/Forensics/Web-of-Lies/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/RITSEC-CTF-2023/Forensics/Web-of-Lies/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** RITSEC CTF 2023
**Difficulty:** 

## Description

We found more weird traffic. We're concerned he's connected to a web of underground criminals.

## Concept

We found more weird traffic. We're concerned he's connected to a web of underground criminals.

## Objective

Reproduce the documented solution for Web of Lies and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag
- Find the flag (command 2)

## Tools

file, wireshark

## Phases

### flag_recovery: Find the flag

In this challenge, we can download a file: It's a packet capture file! We can open it via WireShark: In "Statistcs" -> "Protocol Hierarchy", we can view which protocol is being captured: As you can see, it has some HTTP packets. Let's "Follow HTTP Stream"! Hmm... "Flag's not here". In WireShark, we can export all the HTTP object via: Then cat all of them: Umm... All of them are not the real flag... After fumbling around, I still don't know what can I do with those packets...

```bash
┌[siunam♥earth]-(~/ctf/RITSEC-CTF-2023/Forensics/Web-of-Lies)-[2023.04.02|13:34:41(HKT)]
└> file weboflies.pcapng
weboflies.pcapng: pcapng capture file - version 1.0
```

**Expected:** ┌[siunam♥earth]-(~/ctf/RITSEC-CTF-2023/Forensics/Web-of-Lies/http)-[2023.04.02|13:42:59(HKT)]
└> cat *              
Flag Not Found
[...]
Flag's not here
[...]

### flag_recovery: Find the flag (command 2)

In this challenge, we can download a file: It's a packet capture file! We can open it via WireShark: In "Statistcs" -> "Protocol Hierarchy", we can view which protocol is being captured: As you can see, it has some HTTP packets. Let's "Follow HTTP Stream"! Hmm... "Flag's not here". In WireShark, we can export all the HTTP object via: Then cat all of them: Umm... All of them are not the real flag... After fumbling around, I still don't know what can I do with those packets...

```bash
┌[siunam♥earth]-(~/ctf/RITSEC-CTF-2023/Forensics/Web-of-Lies)-[2023.04.02|13:34:42(HKT)]
└> wireshark weboflies.pcapng
```

**Expected:** ┌[siunam♥earth]-(~/ctf/RITSEC-CTF-2023/Forensics/Web-of-Lies/http)-[2023.04.02|13:42:59(HKT)]
└> cat *              
Flag Not Found
[...]
Flag's not here
[...]

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `RITSEC-CTF-2023/Forensics/Web-of-Lies/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/RITSEC-CTF-2023/Forensics/Web-of-Lies/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
