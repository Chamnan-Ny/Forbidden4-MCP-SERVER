# cyber defenders malacrypt lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-544DCE988C57C782`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_malacrypt_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_malacrypt_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

MalaCrypt Lab Platform: CyberDefenders Category: Malware Analysis Difficulty: Medium Tools Used: PEStudio, Floss, Strings, CyberChef, ProcMon, Cutter, Capa, VirusTotal Summary: This lab involved investigating a malware sample and focused on practising basic to intermediate static and dynamic analysis of a PE file. It required collecting basic information about the sample, including its architecture, original filename, suspicious libraries, and strings. The dynamic analysis component involved executing the sample and using tools such as ProcMon to observe malware behaviour, including registry activity and image load events. Basic reverse engineering was also performed on the sample through the use of a disassembler; in this case, a combination of Capa and Cutter was used to effectively analyse suspicious code within the file. I recommend giving this lab a shot if you are relatively new to

## Concept

MalaCrypt Lab Platform: CyberDefenders Category: Malware Analysis Difficulty: Medium Tools Used: PEStudio, Floss, Strings, CyberChef, ProcMon, Cutter, Capa, VirusTotal Summary: This lab involved investigating a malware sample and focused on practising basic to intermediate static and dynamic analysis of a PE file. It required collecting basic information about the sample, including its architecture, original filename, suspicious libraries, and strings. The dynamic analysis component involved executing the sample and using tools such as ProcMon to observe malware behaviour, including registry activity and image load events. Basic reverse engineering was also performed on the sample through the use of a disassembler; in this case, a combination of Capa and Cutter was used to effectively analyse suspicious code within the file. I recommend giving this lab a shot if you are relatively new to

## Objective

Reproduce the documented solution for cyber defenders malacrypt lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

strings, file, cyberchef

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** floss

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
strings .\malware.exe > strings.txt
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** capa -vv malware.exe

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_malacrypt_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_malacrypt_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
