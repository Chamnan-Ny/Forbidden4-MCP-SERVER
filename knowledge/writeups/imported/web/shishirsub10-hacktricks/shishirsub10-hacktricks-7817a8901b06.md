# lfi2rce via temp file uploads

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-23EE63522CD8994E`
> Repository: shishirsub10/hacktricks
> Original path: pentesting-web/file-inclusion/lfi2rce-via-temp-file-uploads.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/pentesting-web/file-inclusion/lfi2rce-via-temp-file-uploads.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `lfi`
**Platform:** Unknown
**Difficulty:** 

## Description

Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @carlospolopm. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos. Check the full details of this technique in https://gynvael.coldwind.pl/download.php?f=PHP\_LFI\_rfc1867\_temporary\_files.pdf

## Concept

Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @carlospolopm. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos. Check the full details of this technique in https://gynvael.coldwind.pl/download.php?f=PHP\_LFI\_rfc1867\_temporary\_files.pdf

## Objective

Reproduce the documented solution for lfi2rce via temp file uploads and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation on Windows Systems

## Tools

file

## Phases

### exploitation: Exploitation on Windows Systems

On Windows, PHP generates temporary file names using the GetTempFileName function, resulting in a pattern like \.TMP. Notably: The default path is typically C:\Windows\Temp. The prefix is usually "php". The represents a unique hexadecimal value. Crucially, due to the function's limitation, only the lower 16 bits are used, allowing for a maximum of 65,535 unique names with constant path and prefix, making brute force feasible. Moreover, the exploitation process is simplified on Windows systems. A

Documented artifact:
http://site/vuln.php?inc=c:\windows\temp\php<<

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `pentesting-web/file-inclusion/lfi2rce-via-temp-file-uploads.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/pentesting-web/file-inclusion/lfi2rce-via-temp-file-uploads.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
