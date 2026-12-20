# C2 Traffic and Protocol Analysis - Cobalt Strike Beacon Analysis in PCAP (FireShell CTF 2020)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-73F4B429393C961E`
> Repository: ljagiello/ctf-skills
> Original path: ctf-malware/c2-and-protocols.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-malware/c2-and-protocols.md#cobalt-strike-beacon-analysis-in-pcap-fireshell-ctf-2020
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Detect and decode Cobalt Strike beacon traffic from network captures.

## Concept

Apply the documented Cobalt Strike Beacon Analysis in PCAP (FireShell CTF 2020) technique when a challenge shows the same pattern.

## Objective

Apply the documented Cobalt Strike Beacon Analysis in PCAP (FireShell CTF 2020) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Detect and decode Cobalt Strike beacon traffic from network captures.
- Cobalt Strike Beacon Analysis in PCAP (FireShell CTF 2020)

## Tools

python, wireshark, tshark

## Phases

### analysis: Recognize Cobalt Strike Beacon Analysis in PCAP (FireShell CTF 2020)

Detect and decode Cobalt Strike beacon traffic from network captures.

### exploitation: Cobalt Strike Beacon Analysis in PCAP (FireShell CTF 2020)

Apply the documented cobalt strike beacon analysis in pcap (fireshell ctf 2020) technique with challenge-specific parameters and inspect the result.

```bash
# Cobalt Strike beacon indicators in PCAP:
# - HTTP GET/POST to /submit.php, /pixel, /__utm.gif, /ca, /dpixel (default URIs)
# - Cookie contains base64-encoded metadata
# - Regular check-in intervals (default: 60s sleep)
# - User-Agent matches common Malleable C2 profiles

# Wireshark filters for CS traffic:
# http.request.uri contains "submit.php" or http.request.uri contains "__utm"
# http.cookie contains base64 pattern

# Decode beacon config from captured DLL/shellcode:
# pip install dissect.cobaltstrike
python3 -c "
from dissect.cobaltstrike import BeaconConfig
dump_path = 'beacon.bin'
config = BeaconConfig.from_path(dump_path, all_xor_keys=True)
print(config)
# Shows: C2 server, sleep time, jitter, URI paths, user-agent, watermark
"

# Extract beacon from PCAP:
tshark -r capture.pcap -Y "http.response" -T fields -e http.file_data | xxd -r -p > payload.bin
# Then analyze with dissect.cobaltstrike or CobaltStrikeParser
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-malware/c2-and-protocols.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-malware/c2-and-protocols.md#cobalt-strike-beacon-analysis-in-pcap-fireshell-ctf-2020

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
