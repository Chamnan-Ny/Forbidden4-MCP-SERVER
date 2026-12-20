# Rogue Tower picoCTF 2026 Solution - picoctf 2026 rogue tower

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4FEA08DF9A9CD6F8`
> Repository: url/picoctfsolutions-com-3b128a4230
> Original path: https://picoctfsolutions.com/picoctf-2026-rogue-tower
> Source: https://picoctfsolutions.com/picoctf-2026-rogue-tower
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A suspicious cell tower has been detected. Despite the cellular framing, the capture is ordinary HTTP traffic: a compromised handset beacons to a rogue 'tower' over HTTP, leaking its IMSI in a User-Agent header and exfiltrating the flag as base64 in the request bodies. The flag is XOR-encrypted with a key derived from that IMSI, recovered with a known-plaintext attack.

## Concept

A suspicious cell tower has been detected. Despite the cellular framing, the capture is ordinary HTTP traffic: a compromised handset beacons to a rogue 'tower' over HTTP, leaking its IMSI in a User-Agent header and exfiltrating the flag as base64 in the request bodies. The flag is XOR-encrypted with a key derived from that IMSI, recovered with a known-plaintext attack.

## Objective

Apply the documented picoctf 2026 rogue tower technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A suspicious cell tower has been detected. Despite the cellular framing, the capture is ordinary HTTP traffic: a compromised handset beacons to a rogue 'tower' over HTTP, leaking i
- picoctf 2026 rogue tower

## Tools

wireshark, tshark

## Phases

### analysis: Recognize picoctf 2026 rogue tower

A suspicious cell tower has been detected. Despite the cellular framing, the capture is ordinary HTTP traffic: a compromised handset beacons to a rogue 'tower' over HTTP, leaking its IMSI in a User-Agent header and exfiltrating the flag as base64 in the request bodies. The flag is XOR-encrypted with a key derived from that IMSI, recovered with a known-plaintext attack.

### exploitation: picoctf 2026 rogue tower

Apply the documented picoctf 2026 rogue tower technique with challenge-specific parameters and inspect the result.

**Expected:** tshark
 -r
 rogue_tower.pcap
 -Y
 http
 -T
 fields
 -e
 http.host
 -e
 http.user_agent
 -e
 http.request.uri

### analysis: picoctf 2026 rogue tower (implementation 2)

Apply the documented picoctf 2026 rogue tower technique with challenge-specific parameters and inspect the result.

**Expected:** wireshark
 rogue_tower.pcap

## Source

- Repository: `url/picoctfsolutions-com-3b128a4230`
- Path: `https://picoctfsolutions.com/picoctf-2026-rogue-tower`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2026-rogue-tower

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
