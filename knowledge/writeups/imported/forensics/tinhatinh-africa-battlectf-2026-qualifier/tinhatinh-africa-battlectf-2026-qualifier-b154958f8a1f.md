# Operation BLACKHOLE 6 — DDoS duration from conversations

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F0D5D932CA0F355E`
> Repository: tinhatinh/Africa-battleCTF-2026-Qualifier
> Original path: BLACKHOLE6.md
> Source: https://github.com/tinhatinh/Africa-battleCTF-2026-Qualifier/blob/aaf323c4d1b8c20fee00776090db5c59ca3c59aa/BLACKHOLE6.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Africa BattleCTF 2026 Qualifier
**Difficulty:** 

## Description

Question 6 of the series: the duration of the attack in seconds. General triage is in operation-blackhole-1.

## Concept

The capture is 1060.814 s long, but most of it is background (SSDP, mDNS, NTP, ARP). The attack traffic concentrates on a single address pair and ends early: Relative Start = 0 marks the pair’s first captured packet, not necessarily the start of the incident. Duration = 83.2457 s measures the interval between this pair’s first and last captured packets.

## Objective

Reproduce the documented solution for Operation BLACKHOLE 6 — DDoS duration from conversations and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Analysis
- Solution
- Solution (command 2)
- Result

## Tools

file, wireshark, tshark

## Phases

### analysis: Analysis

The capture is 1060.814 s long, but most of it is background (SSDP, mDNS, NTP, ARP). The attack traffic concentrates on a single address pair and ends early: Relative Start = 0 marks the pair’s first captured packet, not necessarily the start of the incident. Duration = 83.2457 s measures the interval between this pair’s first and last captured packets.

**Expected:** {target_ip}   {target_ip}   3344 2407 kB   4012 429 kB   7356 2836 kB   0.000000000   83.2457

### exploitation: Solution

Step 1 - Take the conversations table as the reference. Duration for the .128 .1 pair in Statistics → Conversations (the same data tshark prints): Step 2 - Identify what occupies 79.154 → 83.2457. This is what decides between 79 and 83: Five ICMP echoes (type 8) with the same ident, spaced ~1.02 s apart, sent from the attacker to the target right after the flood stops. 83.245389592 - 0 = 83.2454 is close to the Duration value in Step 1. Step 3 - Take the integer duration. The address-pair interv

```bash
tshark -r CTF1.pcapng -q -z conv,ip | sed -n '6p'
```

**Expected:** {target_ip}        {target_ip}            3344 2407 kB      4012 429 kB       7356 2836 kB       0.000000000        83.2457
...
79.156784851        8       60542   1
80.173473554        8       60542   2
81.197433216        8       60542   3
82.221454444        8       60542   4
83.245389592        8       60542   5

### exploitation: Solution (command 2)

Step 1 - Take the conversations table as the reference. Duration for the .128 .1 pair in Statistics → Conversations (the same data tshark prints): Step 2 - Identify what occupies 79.154 → 83.2457. This is what decides between 79 and 83: Five ICMP echoes (type 8) with the same ident, spaced ~1.02 s apart, sent from the attacker to the target right after the flood stops. 83.245389592 - 0 = 83.2454 is close to the Duration value in Step 1. Step 3 - Take the integer duration. The address-pair interv

```bash
tshark -r CTF1.pcapng -Y 'ip.src=={target_ip} && icmp' \
  -T fields -e frame.time_relative -e icmp.type -e icmp.ident -e icmp.seq
```

**Expected:** {target_ip}        {target_ip}            3344 2407 kB      4012 429 kB       7356 2836 kB       0.000000000        83.2457
...
79.156784851        8       60542   1
80.173473554        8       60542   2
81.197433216        8       60542   3
82.221454444        8       60542   4
83.245389592        8       60542   5

### analysis: Result

Submitted on ctf.bugpwn.com and accepted. The 79.154 s measurement (HTTP flood only) is technically correct but is not how the author grades — see the note in the event README.md.

**Expected:** 83

## Source

- Repository: `tinhatinh/Africa-battleCTF-2026-Qualifier`
- Path: `BLACKHOLE6.md`
- Commit: `aaf323c4d1b8c20fee00776090db5c59ca3c59aa`
- URL: https://github.com/tinhatinh/Africa-battleCTF-2026-Qualifier/blob/aaf323c4d1b8c20fee00776090db5c59ca3c59aa/BLACKHOLE6.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
