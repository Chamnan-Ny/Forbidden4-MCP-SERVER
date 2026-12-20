# Twilight Zone Transfer

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E448140E9B8287E7`
> Repository: Gems52/deadface-ctf-2026-writeups
> Original path: writeups/traffic-analysis/twilight-zone-transfer.md
> Source: https://github.com/Gems52/deadface-ctf-2026-writeups/blob/ea9f891a7b86244656e60ddbad81cf3c8d8fe231/writeups/traffic-analysis/twilight-zone-transfer.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `networking`
**Platform:** Unknown
**Difficulty:** 

## Description

A misconfigured DNS server allowed an unauthorized AXFR zone transfer (a bulk export of every DNS record for an entire domain). The attacker pulled the whole zone in one request, and the answer is hidden somewhere in those records. What is an AXFR zone transfer? Normally, DNS servers answer one question at a time ("what's the IP for www.example.com?"). AXFR is a special bulk request that says "give me every record you know about this entire domain at once". This is meant to be used only between a domain's own primary and secondary name servers; if a DNS server allows anyone to request it, that is a serious misconfiguration, because it leaks the server's entire internal map of hostnames.

## Concept

A misconfigured DNS server allowed an unauthorized AXFR zone transfer (a bulk export of every DNS record for an entire domain). The attacker pulled the whole zone in one request, and the answer is hidden somewhere in those records. What is an AXFR zone transfer? Normally, DNS servers answer one question at a time ("what's the IP for www.example.com?"). AXFR is a special bulk request that says "give me every record you know about this entire domain at once". This is meant to be used only between a domain's own primary and secondary name servers; if a DNS server allows anyone to request it, that is a serious misconfiguration, because it leaks the server's entire internal map of hostnames.

## Objective

Reproduce the documented solution for Twilight Zone Transfer and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 3: Spot the flag record
- Flag

## Tools

python, git

## Phases

### flag_recovery: Step 3: Spot the flag record

One of the two TXT records was a normal SPF record (used for email anti-spoofing). The other one stood out immediately: The entire reassembled stream was also scanned for printable text to check there wasn't anything else hidden anywhere in the raw bytes of the transfer (IP addresses, record ordering, any stray text); nothing else of interest turned up, confirming this TXT record was the intended flag.

Documented artifact:
_flag.deadface-cc.net   TXT   -> "<REDACTED_FLAG>"

### flag_recovery: Flag

← Back to index

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `Gems52/deadface-ctf-2026-writeups`
- Path: `writeups/traffic-analysis/twilight-zone-transfer.md`
- Commit: `ea9f891a7b86244656e60ddbad81cf3c8d8fe231`
- URL: https://github.com/Gems52/deadface-ctf-2026-writeups/blob/ea9f891a7b86244656e60ddbad81cf3c8d8fe231/writeups/traffic-analysis/twilight-zone-transfer.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
