# The Insider Threat

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C612CBAEE5BF02E2`
> Repository: AnouarVision/ctf-writeups
> Original path: ITSCyberGame/InPresenza_2026_Padova/QuartiDiFinale/Misc/TheInsiderThreat/writeup-en.md
> Source: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/ITSCyberGame/InPresenza_2026_Padova/QuartiDiFinale/Misc/TheInsiderThreat/writeup-en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

On the night of 15 March 2024, DataVault Inc. (Milan) suffered a massive data exfiltration of roughly 2.3 TB of customer data. The CISO suspects an insider threat. A forensic database datavault_incident.db was provided containing seven days of logs (9–15 March 2024) organized into six tables: employees: registry of 50 employees auth_logs: authentication logs vpn_logs: VPN sessions database_queries: queries run against production DB file_transfers: file transfer records security_alerts: SIEM/DLP/EDR alerts Goal: identify the perpetrator and reconstruct the timestamp and method of the exfiltration. Flag format: <REDACTED_FLAG>

## Concept

Auth logs for 15 March: The sess_malicious session is conclusive: Source IP {target_ip} (Romania): never seen previously in the 7-day window. User-agent curl/7.68.0: programmatic access, not a browser. MFA not verified (mfa_verified = 0): the only session in the period without MFA. VPN logs show a matching connection: bytes_sent ≈ 2.456 GB outbound, matching the exfiltrated volume.

## Objective

Reproduce the documented solution for The Insider Threat and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Initial reconnaissance
- 2. Analysis of the malicious session
- 2. Analysis of the malicious session (command 2)
- 3. Database queries — kill chain

## Tools

curl, python, file

## Phases

### recon: 1. Initial reconnaissance

First, inspect the largest transfers in file_transfers: Two clearly anomalous records appear: Suspicious traits: External destination IP hardcoded ({target_ip}) — other transfers have destination_ip = NULL. proxy_used = 0: corporate proxy bypassed. Night hours (03:47–03:52). Massive sizes: 1250.5 + 980.3 ≈ 2230.8 MB (~2.3 TB). employee_id = 9 corresponds to Matteo Marino, Database Administrator, Engineering, Milan, access_level = 4.

Documented artifact:
SELECT * FROM file_transfers ORDER BY file_size_mb DESC LIMIT 10;

### analysis: 2. Analysis of the malicious session

Auth logs for 15 March: The sess_malicious session is conclusive: Source IP {target_ip} (Romania): never seen previously in the 7-day window. User-agent curl/7.68.0: programmatic access, not a browser. MFA not verified (mfa_verified = 0): the only session in the period without MFA. VPN logs show a matching connection: bytes_sent ≈ 2.456 GB outbound, matching the exfiltrated volume.

Documented artifact:
SELECT * FROM auth_logs WHERE employee_id=9 AND timestamp LIKE '2024-03-15%';

**Expected:** show a matching connection: bytes_sent ≈ 2.

### analysis: 2. Analysis of the malicious session (command 2)

Auth logs for 15 March: The sess_malicious session is conclusive: Source IP {target_ip} (Romania): never seen previously in the 7-day window. User-agent curl/7.68.0: programmatic access, not a browser. MFA not verified (mfa_verified = 0): the only session in the period without MFA. VPN logs show a matching connection: bytes_sent ≈ 2.456 GB outbound, matching the exfiltrated volume.

Documented artifact:
SELECT * FROM vpn_logs WHERE employee_id=9 AND connect_time LIKE '2024-03-15%';

**Expected:** show a matching connection: bytes_sent ≈ 2.

### analysis: 3. Database queries — kill chain

Examining database activity around the window: Classic pattern: reconnaissance SELECT followed by full DUMP. The approved_by field is NULL for these queries, indicating no out-of-band approval.

Documented artifact:
SELECT * FROM database_queries WHERE employee_id=9 AND timestamp LIKE '2024-03-15 0%' ORDER BY timestamp;

### exploitation: 5. Exploit / reconstruction

The helper script the_insider_threat.py in the challenge folder contains the Python used to compute the flag from datavault_incident.db. Run it as follows: The script prints the flag to stdout.

```bash
python3 the_insider_threat.py datavault_incident.db
```

### flag_recovery: Flag

Decoding: matteo_marino: Database Administrator, employee_id 9 20240315: 15 March 2024 0352: timestamp of the last file transfer completed (customer_files_archive.tar.gz, 03:52:10) api: protocol used for exfiltration 98: last octet of destination IP ({target_ip})

Documented artifact:
flag{...}

## Source

- Repository: `AnouarVision/ctf-writeups`
- Path: `ITSCyberGame/InPresenza_2026_Padova/QuartiDiFinale/Misc/TheInsiderThreat/writeup-en.md`
- Commit: `dff6609cbff33e8f116a5157790641860c4357a0`
- URL: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/ITSCyberGame/InPresenza_2026_Padova/QuartiDiFinale/Misc/TheInsiderThreat/writeup-en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
