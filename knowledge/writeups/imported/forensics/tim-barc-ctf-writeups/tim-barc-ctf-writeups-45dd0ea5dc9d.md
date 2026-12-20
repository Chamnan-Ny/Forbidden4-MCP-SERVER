# cyber defenders kerberoasted lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-44127C3A36973DD2`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_kerberoasted_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_kerberoasted_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `registry_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

Kerberoasted Lab Platform: CyberDefenders Category: Threat Hunting Difficulty: Medium Tools Used:

## Concept

Kerberoasted Lab Platform: CyberDefenders Category: Threat Hunting Difficulty: Medium Tools Used:

## Objective

Reproduce the documented solution for cyber defenders kerberoasted lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- ELK
- HMAC.

## Tools

john

## Phases

### analysis: ELK

Summary: This lab involved detecting and analysing a Kerberoasting attack. The investigation began with identifying what encryption was used by Kerberos, which identified an outdated algorithm vulnerable to Kerberoasting. Subsequent analysis of Kerberos TGS events revealed that the user johndoe requested tickets for two services in quick succession, leading to the discovery that the SQLService account had been compromised. Tracing authentication events exposed the threat actor’s entry point from

**Expected:** event.code : 4768

### analysis: HMAC.

Answer: RC4-HMAC What is the username of the account that sequentially requested Ticket Granting Service (TGS) for two distinct application services within a short timeframe? TGS (Ticket Granting Service) requests are logged with Event ID 4769. Using the following query: • We can hunt for these events, making sure to focus on the winlog.event_data.ServiceName and winlog.event_data.TargetUserName fields. Going through the results, we can see user “john doe” request a TGS for the FileShareService

**Expected:** event.code : 4769
...
event.code: 4624 and @timestamp > "2023-10-16T07:37:34.740Z"
...
event.code: 4624 and winlog.event_data.TargetUserName : "SQLService"
...
event.code : "7045"
...
event.provider : "Microsoft-Windows-Sysmon" AND event.code : "13"
AND winlog.event_data.TargetObject : *Terminal Server*
...
event.code : 4624 AND winlog.event_data.LogonType : 10
...
event.provider : "Microsoft-Windows-Sysmon" AND event.code : "20"
...
event.provider : "Microsoft-Windows-Sysmon" AND event.code : "19"

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_kerberoasted_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_kerberoasted_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
