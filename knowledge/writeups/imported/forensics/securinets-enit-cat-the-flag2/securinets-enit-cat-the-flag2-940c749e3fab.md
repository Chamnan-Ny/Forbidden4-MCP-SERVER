# Challenge 2: The Café Connection — Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3E85FBDADC9CEE17`
> Repository: securinets-enit/cat-the-flag2
> Original path: Forensics/challenge2_cafe_connection/WRITEUP.md
> Source: https://github.com/securinets-enit/cat-the-flag2/blob/22fb103b385190753c137f65dfa70cc1ebae7a4a/Forensics/challenge2_cafe_connection/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

The provided cafe_connection.zip is unlocked with the password from the pastebin: P4cK3t_N1nj4. Inside is cafe_connection.pcap with realistic café Wi‑Fi traffic (ARP, DNS, HTTP). The flag is encoded across HTTP response headers as the Content-Length values in chronological order from the server {target_ip}:80 to the client.

## Concept

The provided cafe_connection.zip is unlocked with the password from the pastebin: P4cK3t_N1nj4. Inside is cafe_connection.pcap with realistic café Wi‑Fi traffic (ARP, DNS, HTTP). The flag is encoded across HTTP response headers as the Content-Length values in chronological order from the server {target_ip}:80 to the client.

## Objective

Reproduce the documented solution for Challenge 2: The Café Connection — Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Steps
- Steps (command 2)

## Tools

wireshark, tshark

## Phases

### analysis: Steps

1. Unzip 4. Convert each Content-Length integer to ASCII using its decimal value → character. 5. Concatenate in order of time to recover the message.

```bash
unzip -P P4cK3t_N1nj4 cafe_connection.zip
```

### analysis: Steps (command 2)

1. Unzip 4. Convert each Content-Length integer to ASCII using its decimal value → character. 5. Concatenate in order of time to recover the message.

Documented artifact:
ip.src=={target_ip} && tcp.port==80 && http

## Source

- Repository: `securinets-enit/cat-the-flag2`
- Path: `Forensics/challenge2_cafe_connection/WRITEUP.md`
- Commit: `22fb103b385190753c137f65dfa70cc1ebae7a4a`
- URL: https://github.com/securinets-enit/cat-the-flag2/blob/22fb103b385190753c137f65dfa70cc1ebae7a4a/Forensics/challenge2_cafe_connection/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
