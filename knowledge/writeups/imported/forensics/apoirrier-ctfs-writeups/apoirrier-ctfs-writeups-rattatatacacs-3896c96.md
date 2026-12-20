# RattataTACACS

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E145121DD414EA43`
> Repository: apoirrier/CTFs-writeups
> Original path: SharkyCTF2020/Network/RattataTACACS.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/SharkyCTF2020/Network/RattataTACACS.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** SharkyCTF 2020
**Difficulty:** 

## Description

Using tshark we first have a look at all protocols in file. There are 8 outputs. For those who do not know, the lines

## Concept

Reproduce the documented solution for RattataTACACS and recover the flag.

## Objective

Reproduce the documented solution for RattataTACACS and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- Protocols
- Decryption of TACACS+ frames.

## Tools

file, wireshark, tshark

## Phases

### analysis: Protocols

Using tshark we first have a look at all protocols in file. There are 8 outputs. For those who do not know, the lines

```bash
tshark -r Chall.pcapng -T fields -e frame.protocols | sort | uniq
eth:ethertype:arp
eth:ethertype:ip:icmp:ip:udp
eth:ethertype:ip:tcp
eth:ethertype:ip:tcp:tacplus
eth:ethertype:ip:udp:tftp
eth:ethertype:ip:udp:tftp:data
eth:ethertype:loop:data
eth:llc:cdp
```

**Expected:** eth:ethertype:ip:tcp:tacplus

### exploitation: Decryption of TACACS+ frames.

The TACACS+ streams are obtained with the following command There are two streams. Let's have a look in them. For that, we need to be able to decrypt them. The UDP exchanges between {target_ip} and {target_ip} could contain useful information. And indeed, following the TFTP streams (Analyze > Follow > UDP Stream in wireshark), we find tacacs-server host {target_ip} key 7 0325612F2835701E1D5D3F2033 in the odd streams. Using this website, we can crack the key and obtain the word of the image below. Go

```bash
tshark -r Chall.pcapng -T fields -e tcp.stream | sort | uniq

0
1
```

**Expected:** shown below.

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `SharkyCTF2020/Network/RattataTACACS.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/SharkyCTF2020/Network/RattataTACACS.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
