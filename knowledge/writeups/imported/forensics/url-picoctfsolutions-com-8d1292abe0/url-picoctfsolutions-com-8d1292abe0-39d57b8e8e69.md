# WebNet1 picoCTF 2019 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7579C58341729DB3`
> Repository: url/picoctfsolutions-com-8d1292abe0
> Original path: https://picoctfsolutions.com/picoctf-2019-webnet1
> Source: https://picoctfsolutions.com/picoctf-2019-webnet1
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** picoCTF
**Difficulty:** 

## Description

We found another packet capture and key file. The flag has moved - it is no longer in the HTTP headers. Download both the pcap and the key. Setup Download the pcap file and the RSA private key file from the challenge page. Open the capture in Wireshark (same setup as WebNet0).

## Concept

We found another packet capture and key file. The flag has moved - it is no longer in the HTTP headers. Download both the pcap and the key. Setup Download the pcap file and the RSA private key file from the challenge page. Open the capture in Wireshark (same setup as WebNet0).

## Objective

Reproduce the documented solution for WebNet1 picoCTF 2019 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, strings, file, steghide, wireshark, tshark

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Decrypt the TLS traffic using the keyObservationThe challenge provides an RSA private key alongside the pcap. So the capture holds encrypted TLS traffic that Wireshark can decrypt after the fact, given the server's key.Add the provided RSA key in Wireshark's TLS preferences (Edit > Preferences > Protocols > TLS > RSA keys list). Re-open the pcap. The encrypted traffic becomes readable HTTP. Follow th

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-8d1292abe0`
- Path: `https://picoctfsolutions.com/picoctf-2019-webnet1`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2019-webnet1

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
