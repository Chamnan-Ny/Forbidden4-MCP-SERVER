# Eavesdrop picoCTF 2022 Solution - picoctf 2022 eavesdrop

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E0091FABC5643FF1`
> Repository: url/picoctfsolutions-com-74f4fbe318
> Original path: https://picoctfsolutions.com/picoctf-2022-eavesdrop
> Source: https://picoctfsolutions.com/picoctf-2022-eavesdrop
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A packet capture contains an encrypted attachment plus a plaintext conversation describing how to decrypt it. Follow the TCP streams in Wireshark to find the decrypt command, extract the binary data, and run openssl des3 to reveal the flag.

## Concept

A packet capture contains an encrypted attachment plus a plaintext conversation describing how to decrypt it. Follow the TCP streams in Wireshark to find the decrypt command, extract the binary data, and run openssl des3 to reveal the flag.

## Objective

Apply the documented picoctf 2022 eavesdrop technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A packet capture contains an encrypted attachment plus a plaintext conversation describing how to decrypt it. Follow the TCP streams in Wireshark to find the decrypt command, extra
- picoctf 2022 eavesdrop

## Tools

file, wireshark, openssl

## Phases

### analysis: Recognize picoctf 2022 eavesdrop

A packet capture contains an encrypted attachment plus a plaintext conversation describing how to decrypt it. Follow the TCP streams in Wireshark to find the decrypt command, extract the binary data, and run openssl des3 to reveal the flag.

### exploitation: picoctf 2022 eavesdrop

Apply the documented picoctf 2022 eavesdrop technique with challenge-specific parameters and inspect the result.

**Expected:** # In Wireshark: follow TCP stream on port 9001 to read the decrypt command

### analysis: picoctf 2022 eavesdrop (implementation 2)

Apply the documented picoctf 2022 eavesdrop technique with challenge-specific parameters and inspect the result.

**Expected:** # Follow TCP stream on port 9002, show data as Hex, copy and paste into xxd

### analysis: picoctf 2022 eavesdrop (implementation 3)

Apply the documented picoctf 2022 eavesdrop technique with challenge-specific parameters and inspect the result.

**Expected:** xxd
 -r
 -p
 file.hex
 file.des3

## Source

- Repository: `url/picoctfsolutions-com-74f4fbe318`
- Path: `https://picoctfsolutions.com/picoctf-2022-eavesdrop`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2022-eavesdrop

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
