# bflag - Digital Forensics Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B4B14E2B8FE2BB86`
> Repository: 0xgbreil/CyberTalents-Digital-Forensics-CTFs
> Original path: Easy/bflag/bflag.md
> Source: https://github.com/0xgbreil/CyberTalents-Digital-Forensics-CTFs/blob/9d86307210ceedcbd20c3f3e20398169e619e8bf/Easy/bflag/bflag.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** CyberTalents Digital Forensics CTFs
**Difficulty:** 

## Description

All of us started from the bottom. Now it’s your turn.

## Concept

Before opening the capture in Wireshark, I checked the file type to confirm that it was a PCAP file.

## Objective

Reproduce the documented solution for bflag - Digital Forensics Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Downloading the PCAP
- Checking for Strings
- Analyzing the Traffic

## Tools

wget, strings, file, wireshark

## Phases

### analysis: Downloading the PCAP

The challenge provides a PCAP file. It can be downloaded using:

```bash
wget https://dr-hubchallenges.s3.us-west-2.amazonaws.com/network/bflag.pcapng
```

### analysis: Checking for Strings

I also used the strings command to check for any readable information inside the capture: Nothing useful was found in the output, so the next step was to analyze the traffic using Wireshark.

```bash
strings bflag.pcap
```

**Expected:** output, so the next step was to analyze the traffic using Wireshark.

### analysis: Analyzing the Traffic

After opening the PCAP in Wireshark, I found an interesting HTTP request with the following path: Following the HTTP stream revealed a JSON response containing the following quote: This information appears to be related to the challenge and can be used to continue the analysis.

**Expected:** /special-analyze_packet_for_fun
...
Sometimes I push the door close button on people running towards the elevator. I just need my own elevator sometimes. My sanctuary.

## Source

- Repository: `0xgbreil/CyberTalents-Digital-Forensics-CTFs`
- Path: `Easy/bflag/bflag.md`
- Commit: `9d86307210ceedcbd20c3f3e20398169e619e8bf`
- URL: https://github.com/0xgbreil/CyberTalents-Digital-Forensics-CTFs/blob/9d86307210ceedcbd20c3f3e20398169e619e8bf/Easy/bflag/bflag.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
