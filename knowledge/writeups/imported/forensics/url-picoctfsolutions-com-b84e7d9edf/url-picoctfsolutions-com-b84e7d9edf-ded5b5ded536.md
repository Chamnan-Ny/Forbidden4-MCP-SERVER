# shark on wire 1 picoCTF 2019 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-ABCCF48D06320DE0`
> Repository: url/picoctfsolutions-com-b84e7d9edf
> Original path: https://picoctfsolutions.com/picoctf-2019-shark-on-wire-1
> Source: https://picoctfsolutions.com/picoctf-2019-shark-on-wire-1
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** picoCTF
**Difficulty:** 

## Description

We found this packet capture. Recover the flag. Download capture.pcap. Setup Download capture.pcap from the challenge page. Open the file in Wireshark.

## Concept

We found this packet capture. Recover the flag. Download capture.pcap. Setup Download capture.pcap from the challenge page. Open the file in Wireshark.

## Objective

Reproduce the documented solution for shark on wire 1 picoCTF 2019 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

nmap, curl, netcat, python, strings, file, wireshark, tshark, tcpdump

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. The Networking Tools for CTF Challenges covers Wireshark and tshark (used here for pcap analysis) alongside netcat, curl, and nmap. 1. Step 1Filter to the relevant UDP streamObservationThe challenge is a bare packet capture with no other hints. Wireshark's Follow Stream on the UDP traffic is the way to find which conversation is hiding the flag.Apply the Wireshark display filter 'udp.stream eq 6' to isolate t

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-b84e7d9edf`
- Path: `https://picoctfsolutions.com/picoctf-2019-shark-on-wire-1`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2019-shark-on-wire-1

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
