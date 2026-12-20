# Ghost in the Wire

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-72D3A43AC7087916`
> Repository: ushoxa/HI-Cyber-Con-2026-CTF
> Original path: Forensics/Ghost in the Wire/Ghost in the Wire.md
> Source: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Forensics/Ghost%20in%20the%20Wire/Ghost%20in%20the%20Wire.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** HI Cyber Con 2026 CTF
**Difficulty:** 

## Description

1. Open the capture: it contains only ICMP echo requests. They all share the same ICMP identifier (4919 = 0x1337) and the same TTL, so filtering on those fields alone doesn't separate anything. 2. Split the traffic by source/destination pair: 3. Sort the second flow by ICMP sequence number and concatenate the single-byte payloads: h i C T F { 1 c m p _ 3 x f 1 l _ d 3 t 3 c t 3 d } The trick is that each exfil packet looks like a tiny ping. The covert stream only becomes visible once you group by endpoints and notice that its payload length is exactly 1.

## Concept

1. Open the capture: it contains only ICMP echo requests. They all share the same ICMP identifier (4919 = 0x1337) and the same TTL, so filtering on those fields alone doesn't separate anything. 2. Split the traffic by source/destination pair: 3. Sort the second flow by ICMP sequence number and concatenate the single-byte payloads: h i C T F { 1 c m p _ 3 x f 1 l _ d 3 t 3 c t 3 d } The trick is that each exfil packet looks like a tiny ping. The covert stream only becomes visible once you group by endpoints and notice that its payload length is exactly 1.

## Objective

Reproduce the documented solution for Ghost in the Wire and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file

## Phases

### exploitation: Solution

1. Open the capture: it contains only ICMP echo requests. They all share the same ICMP identifier (4919 = 0x1337) and the same TTL, so filtering on those fields alone doesn't separate anything. 2. Split the traffic by source/destination pair: 3. Sort the second flow by ICMP sequence number and concatenate the single-byte payloads: h i C T F { 1 c m p _ 3 x f 1 l _ d 3 t 3 c t 3 d } The trick is that each exfil packet looks like a tiny ping. The covert stream only becomes visible once you group b

## Source

- Repository: `ushoxa/HI-Cyber-Con-2026-CTF`
- Path: `Forensics/Ghost in the Wire/Ghost in the Wire.md`
- Commit: `5a244e972dd80965ae1d786de3661c334351a04e`
- URL: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Forensics/Ghost%20in%20the%20Wire/Ghost%20in%20the%20Wire.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
