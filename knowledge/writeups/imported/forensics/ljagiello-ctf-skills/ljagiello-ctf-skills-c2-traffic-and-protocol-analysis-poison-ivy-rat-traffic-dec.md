# C2 Traffic and Protocol Analysis - Poison Ivy RAT Traffic Decryption (Trend Micro CTF 2015)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1A8820F51B538EAA`
> Repository: ljagiello/ctf-skills
> Original path: ctf-malware/c2-and-protocols.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-malware/c2-and-protocols.md#poison-ivy-rat-traffic-decryption-trend-micro-ctf-2015
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** CTF Skills
**Difficulty:** 

## Description

PCAP contains Poison Ivy RAT (Remote Access Trojan) traffic. Poison Ivy uses Camellia cipher with the key derived from an attacker-supplied password (null-padded to key length). The default password is "admin".

## Concept

Apply the documented Poison Ivy RAT Traffic Decryption (Trend Micro CTF 2015) technique when a challenge shows the same pattern.

## Objective

Apply the documented Poison Ivy RAT Traffic Decryption (Trend Micro CTF 2015) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- PCAP contains Poison Ivy RAT (Remote Access Trojan) traffic. Poison Ivy uses Camellia cipher with the key derived from an attacker-supplied password (null-padded to key length). Th
- Poison Ivy RAT Traffic Decryption (Trend Micro CTF 2015)

## Tools

python, file, pycryptodome

## Phases

### analysis: Recognize Poison Ivy RAT Traffic Decryption (Trend Micro CTF 2015)

PCAP contains Poison Ivy RAT (Remote Access Trojan) traffic. Poison Ivy uses Camellia cipher with the key derived from an attacker-supplied password (null-padded to key length). The default password is "admin".

### exploitation: Poison Ivy RAT Traffic Decryption (Trend Micro CTF 2015)

Apply the documented poison ivy rat traffic decryption (trend micro ctf 2015) technique with challenge-specific parameters and inspect the result.

```bash
# Decrypt using MITRE's ChopShop framework + FireEye Poison Ivy module
chopshop -f capture.pcap -s ./output/ "poisonivy_23x -c -w admin"
```

### analysis: Poison Ivy RAT Traffic Decryption (Trend Micro CTF 2015) (implementation 2)

Apply the documented poison ivy rat traffic decryption (trend micro ctf 2015) technique with challenge-specific parameters and inspect the result.

```python
from Crypto.Cipher import Camellia

password = b"admin"
key = password.ljust(32, b'\x00')[:32]  # null-pad to 256 bits
cipher = Camellia.new(key, Camellia.MODE_ECB)
plaintext = cipher.decrypt(encrypted_data)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-malware/c2-and-protocols.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-malware/c2-and-protocols.md#poison-ivy-rat-traffic-decryption-trend-micro-ctf-2015

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
