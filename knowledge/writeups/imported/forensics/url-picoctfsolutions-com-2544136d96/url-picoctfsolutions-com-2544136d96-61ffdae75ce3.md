# FindAndOpen picoCTF 2023 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-04960FF0FE9B2CC8`
> Repository: url/picoctfsolutions-com-2544136d96
> Original path: https://picoctfsolutions.com/picoctf-2023-findandopen
> Source: https://picoctfsolutions.com/picoctf-2023-findandopen
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** picoCTF
**Difficulty:** 

## Description

A PCAP plus a password-protected ZIP arrive together. Use strings/binwalk to extract a partial flag from the network trace, then apply it as the ZIP password. Setup Find dump.pcap on CyLab Security Academy Download dump.pcap and the accompanying ZIP archive into a local working directory. Get the files from the challenge page on CyLab Security Academy (formerly play.picoctf.org). Have strings (or Wireshark), a Base64 decoder, and unzip available.

## Concept

A PCAP plus a password-protected ZIP arrive together. Use strings/binwalk to extract a partial flag from the network trace, then apply it as the ZIP password. Setup Find dump.pcap on CyLab Security Academy Download dump.pcap and the accompanying ZIP archive into a local working directory. Get the files from the challenge page on CyLab Security Academy (formerly play.picoctf.org). Have strings (or Wireshark), a Base64 decoder, and unzip available.

## Objective

Reproduce the documented solution for FindAndOpen picoCTF 2023 Solution and recover the flag.

## Prerequisites

- Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, strings, file, binwalk, wireshark, tshark, tcpdump, hashcat, john, cyberchef

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. For the protocol-aware side of PCAP triage (Follow TCP Stream, Export Objects, decoding HTTP/FTP), see Wireshark and PCAP analysis for CTF . Base64 is one of dozens of encodings you will recognize on sight after reading CTF encodings cheat sheet . Binwalk and other byte-level forensics tools are covered in the Introduction to Steganography Tools post. 1. Step 1Extract the hintObservationThe challenge pairs a

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-2544136d96`
- Path: `https://picoctfsolutions.com/picoctf-2023-findandopen`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2023-findandopen

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
