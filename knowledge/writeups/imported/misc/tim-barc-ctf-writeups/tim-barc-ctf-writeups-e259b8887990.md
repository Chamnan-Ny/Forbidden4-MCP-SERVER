# cyber defenders t1110 003 lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-49B9E1F3234B4C8A`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_t1110_003_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_t1110_003_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

T1110-003 Lab Platform: CyberDefenders Category: Threat Hunting Difficulty: Easy Tools Used:

## Concept

T1110-003 Lab Platform: CyberDefenders Category: Threat Hunting Difficulty: Easy Tools Used:

## Objective

Reproduce the documented solution for cyber defenders t1110 003 lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- VNC (5900/TCP)

## Phases

### analysis: VNC (5900/TCP)

• In addition to management services, adversaries may "target single sign-on (SSO) and cloud- based applications utilizing federated authentication protocols," as well as externally facing email applications, such as Office 365. [2] In default environments, LDAP and Kerberos connection attempts are less likely to trigger events over SMB, which creates Windows "logon failure" event ID 4625. Who was the last logged-in user? Each time a user successfully authenticates on a Windows host, it generate

**Expected:** event.code : 4624
...
event.code : 4624 AND winlog.event_data.LogonType : 2
...
event.code : 4625
...
event.code : 261
...
event.code : 4624 AND winlog.event_data.IpAddress : {target_ip} AND
winlog.event_data.LogonType : 3
...
event.code : 4625 AND winlog.event_data.IpAddress : {target_ip} AND
winlog.event_data.LogonType : 3
...
event.code : 4624 AND winlog.event_data.IpAddress : {target_ip} AND
winlog.event_data.LogonType : 3

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_t1110_003_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_t1110_003_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
