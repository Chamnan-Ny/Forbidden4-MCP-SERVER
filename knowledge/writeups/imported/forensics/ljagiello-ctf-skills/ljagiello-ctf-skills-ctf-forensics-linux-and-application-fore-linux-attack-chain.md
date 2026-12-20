# CTF Forensics - Linux and Application Forensics - Linux Attack Chain Forensics

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E7AAB39FB2E41C1F`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/linux-forensics.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/linux-forensics.md#linux-attack-chain-forensics
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Making the Naughty List): Full attack timeline from logs + PCAP + malware.

## Concept

Apply the documented Linux Attack Chain Forensics technique when a challenge shows the same pattern.

## Objective

Apply the documented Linux Attack Chain Forensics technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (Making the Naughty List): Full attack timeline from logs + PCAP + malware.
- Linux Attack Chain Forensics

## Tools

tshark

## Phases

### analysis: Recognize Linux Attack Chain Forensics

(Making the Naughty List): Full attack timeline from logs + PCAP + malware.

### exploitation: Linux Attack Chain Forensics

Apply the documented linux attack chain forensics technique with challenge-specific parameters and inspect the result.

```bash
# SSH session commands
grep -A2 "session opened" /var/log/auth.log

# User command history
cat /home/*/.bash_history

# Downloaded malware
find /usr/bin -newer /var/log/auth.log -name "ms*"

# Network exfiltration
tshark -r capture.pcap -Y "tftp" -T fields -e tftp.source_file
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/linux-forensics.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/linux-forensics.md#linux-attack-chain-forensics

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
