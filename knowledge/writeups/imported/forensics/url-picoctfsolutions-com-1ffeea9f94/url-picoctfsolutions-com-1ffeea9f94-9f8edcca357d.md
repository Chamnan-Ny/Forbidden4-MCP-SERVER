# WebNet0 picoCTF 2019 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-ACDE72264BA4A99D`
> Repository: url/picoctfsolutions-com-1ffeea9f94
> Original path: https://picoctfsolutions.com/picoctf-2019-webnet0
> Source: https://picoctfsolutions.com/picoctf-2019-webnet0
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** picoCTF
**Difficulty:** 

## Description

We found a packet capture and a key file. Decrypt the TLS traffic and recover the flag. Download both the pcap and the key. Setup Download the pcap file and the RSA private key file from the challenge page. Open Wireshark.

## Concept

We found a packet capture and a key file. Decrypt the TLS traffic and recover the flag. Download both the pcap and the key. Setup Download the pcap file and the RSA private key file from the challenge page. Open Wireshark.

## Objective

Reproduce the documented solution for WebNet0 picoCTF 2019 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, strings, file, wireshark, tshark

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Load the RSA key into WiresharkObservationThe challenge ships an RSA private key alongside the pcap. That key is there to decrypt the TLS traffic, which Wireshark will do once you point its TLS preferences at it.In Wireshark, go to Edit > Preferences > Protocols > TLS (formerly SSL). Under RSA Keys, add the downloaded key file. Then close and re-open the pcap so Wireshark applies the decryption key.W

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-1ffeea9f94`
- Path: `https://picoctfsolutions.com/picoctf-2019-webnet0`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2019-webnet0

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
