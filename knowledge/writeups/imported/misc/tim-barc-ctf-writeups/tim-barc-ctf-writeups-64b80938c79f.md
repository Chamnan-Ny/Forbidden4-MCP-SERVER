# cyber defenders agenttesla lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1AC4F131AF2663C2`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_agenttesla_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_agenttesla_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

AgentTesla Lab Platform: CyberDefenders Category: Malware Analysis Difficulty: Medium Tools Used: Detect It Easy (DiE), AutoIT Extractor, PE-sieve, Process Explorer, CFF Explorer, dnSpy, CyberChef, ProcMon Summary: This lab involved investigating Agent Tesla, a Remote Access Trojan (RAT) and info- stealer malware written in .NET that has been active since 2014. Through the use of several tools, we unpack the malware, observe its behaviour at runtime, extract key IOCs, and examine functionality including its keylogger functions. It is not a deep dive into the sample, only covering a small subset of the malware’s capabilities, nonetheless, it is still a great lab for practicing your malware analysis abilities. Scenario: As a malware analyst at CyberResponse Inc., you are tasked with investigating a piece of malware that has been reported to steal sensitive information like passwords, keyst

## Concept

AgentTesla Lab Platform: CyberDefenders Category: Malware Analysis Difficulty: Medium Tools Used: Detect It Easy (DiE), AutoIT Extractor, PE-sieve, Process Explorer, CFF Explorer, dnSpy, CyberChef, ProcMon Summary: This lab involved investigating Agent Tesla, a Remote Access Trojan (RAT) and info- stealer malware written in .NET that has been active since 2014. Through the use of several tools, we unpack the malware, observe its behaviour at runtime, extract key IOCs, and examine functionality including its keylogger functions. It is not a deep dive into the sample, only covering a small subset of the malware’s capabilities, nonetheless, it is still a great lab for practicing your malware analysis abilities. Scenario: As a malware analyst at CyberResponse Inc., you are tasked with investigating a piece of malware that has been reported to steal sensitive information like passwords, keyst

## Objective

Reproduce the documented solution for cyber defenders agenttesla lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- TLDR:

## Tools

strings, file, cyberchef

## Phases

### analysis: TLDR:

Unpack the malware using the UPX utility. Once unpacked, use AutoIT Extractor to dump the resources contained within the file. From the previous analysis using DiE, we know that this file is packed using UPX. Therefore, let’s start by unpacking this binary using the UPX utility: • To continue analysing the unpacked malware, we can use a tool called AutoIT Extractor, which is used to view and extract resources in AutoIT compiled executables like this sample. Once the file has been extracted, we c

Documented artifact:
Get-FileHash -Algorithm MD5 -Path .\ageless.bin

**Expected:** .\upx.exe -d "DHL008976.exe"
...
.\pe-sieve.exe /pid

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_agenttesla_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_agenttesla_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
