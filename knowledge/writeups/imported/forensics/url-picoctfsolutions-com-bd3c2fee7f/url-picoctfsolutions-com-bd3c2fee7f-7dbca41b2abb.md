# Wireshark doo dooo do doo... picoCTF 2021 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8C88E1AE5DDD332A`
> Repository: url/picoctfsolutions-com-bd3c2fee7f
> Original path: https://picoctfsolutions.com/picoctf-2021-wireshark-doo-dooo-do-doo
> Source: https://picoctfsolutions.com/picoctf-2021-wireshark-doo-dooo-do-doo
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** picoCTF
**Difficulty:** 

## Description

Analyze shark1.pcapng to find the flag. Setup Download shark1.pcapng. bash

## Concept

Analyze shark1.pcapng to find the flag. Setup Download shark1.pcapng. bash

## Objective

Reproduce the documented solution for Wireshark doo dooo do doo... picoCTF 2021 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

wget, python, strings, file, wireshark, tshark

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Find the right TCP streamObservationThe capture holds multiple TCP streams across hundreds of packets. Wireshark's display filters and Follow TCP Stream isolate and reassemble the one conversation carrying the flag.Open shark1.pcapng in Wireshark. Filter to narrow the search before scrolling: by DNS hostname (dns.qry.name contains '...'), by HTTP host, or by raw text content. Then sort streams by len

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-bd3c2fee7f`
- Path: `https://picoctfsolutions.com/picoctf-2021-wireshark-doo-dooo-do-doo`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2021-wireshark-doo-dooo-do-doo

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
