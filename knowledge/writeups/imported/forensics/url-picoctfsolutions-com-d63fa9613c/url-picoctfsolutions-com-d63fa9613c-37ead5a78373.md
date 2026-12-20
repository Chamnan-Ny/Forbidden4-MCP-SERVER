# shark on wire 2 picoCTF 2019 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C17526AF26C44FCB`
> Repository: url/picoctfsolutions-com-d63fa9613c
> Original path: https://picoctfsolutions.com/picoctf-2019-shark-on-wire-2
> Source: https://picoctfsolutions.com/picoctf-2019-shark-on-wire-2
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** picoCTF
**Difficulty:** 

## Description

Find what is being sent across the network. The flag is encoded in the UDP source port numbers sent by a specific host. Setup Download the pcap file and open it in Wireshark.

## Concept

Find what is being sent across the network. The flag is encoded in the UDP source port numbers sent by a specific host. Setup Download the pcap file and open it in Wireshark.

## Objective

Reproduce the documented solution for shark on wire 2 picoCTF 2019 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, strings, file, wireshark, tshark, tcpdump

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Isolate UDP traffic from the relevant source hostObservationThe description says the flag is encoded in UDP source port numbers from one specific host. So filter Wireshark to UDP and look for the source IP whose ports change with every packet, rather than following a normal ephemeral-port pattern.Open the pcap in Wireshark. Filter for UDP traffic and look at the source port numbers. One source IP (e.

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-d63fa9613c`
- Path: `https://picoctfsolutions.com/picoctf-2019-shark-on-wire-2`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2019-shark-on-wire-2

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
