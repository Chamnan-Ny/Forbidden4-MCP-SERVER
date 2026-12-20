# Flash CTF – White Night

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9E0ACC7EAC2EBB8B`
> Repository: url/metactf-com-7f72af47a1
> Original path: https://metactf.com/blog/flash-ctf-white-night/
> Source: https://metactf.com/blog/flash-ctf-white-night/
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `log_analysis`
**Platform:** Flash CTF White Night.html
**Difficulty:** 

## Description

Upon investigating the provided artifacts, we discovered that the ithelper account was newly created, and its PowerShell history revealed malicious activities including downloading network scanning tools and clearing event logs. To determine when this account was created, we performed registry forensics on the SAM file. The ithelper account was created at 09-01-2026 07:42:02. => [1/5]: 07:42:02 Timeline analysis using $MFT and $J around this time revealed numerous files with the pattern C:\Windows\ being created. These files are not random. According to this article https://www.synacktiv.com/publications/traces-of-windows-remote-command-execution, the creation of these files indicates the us

## Concept

Upon investigating the provided artifacts, we discovered that the ithelper account was newly created, and its PowerShell history revealed malicious activities including downloading network scanning tools and clearing event logs. To determine when this account was created, we performed registry forensics on the SAM file. The ithelper account was created at 09-01-2026 07:42:02. => [1/5]: 07:42:02 Timeline analysis using $MFT and $J around this time revealed numerous files with the pattern C:\Windows\ being created. These files are not random. According to this article https://www.synacktiv.com/publications/traces-of-windows-remote-command-execution, the creation of these files indicates the us

## Objective

Reproduce the documented solution for Flash CTF – White Night and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file

## Phases

### exploitation: Solution

Upon investigating the provided artifacts, we discovered that the ithelper account was newly created, and its PowerShell history revealed malicious activities including downloading network scanning tools and clearing event logs. To determine when this account was created, we performed registry forensics on the SAM file. The ithelper account was created at 09-01-2026 07:42:02. => [1/5]: 07:42:02 Timeline analysis using $MFT and $J around this time revealed numerous files with the pattern C:\Windo

**Expected:** revealed malicious activities including downloading network scanning tools and clearing event logs.

## Source

- Repository: `url/metactf-com-7f72af47a1`
- Path: `https://metactf.com/blog/flash-ctf-white-night/`
- Commit: ``
- URL: https://metactf.com/blog/flash-ctf-white-night/

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
