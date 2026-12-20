# linux exploit suggester 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8682111E2BF1D3D2`
> Repository: migueltc13/TryHackMe
> Original path: write-ups/level2/Linux PrivEsc/tools/kernel-exploits/linux-exploit-suggester-2/README.md
> Source: https://github.com/migueltc13/TryHackMe/blob/8fb919cacbb383a53c34f8f3dc20c5e82af2760a/write-ups/level2/Linux%20PrivEsc/tools/kernel-exploits/linux-exploit-suggester-2/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Linux Exploit Suggester 2 ========================= Next-generation exploit suggester based on Linux_Exploit_Suggester Key Improvements Include: More exploits! (Last updated: March 27, 2019) Option to download exploit code directly from Exploit DB Accurate wildcard matching. This expands the scope of searchable exploits. Output colorization for easy viewing. And more to come! This script is extremely useful for quickly finding privilege escalation vulnerabilities both in on-site and exam environments. Usage ============== When run without arguments, the script performs a 'uname -r' to grab the Linux operating system release version, and returns a list of possible exploits. Links to CVEs and applicable exploit POCs are included. Keep in mind that a patched/back-ported patch may fool this script. Use the -k flag to manually enter a wildcard for the kernel/operating system release version.

## Concept

Linux Exploit Suggester 2 ========================= Next-generation exploit suggester based on Linux_Exploit_Suggester Key Improvements Include: More exploits! (Last updated: March 27, 2019) Option to download exploit code directly from Exploit DB Accurate wildcard matching. This expands the scope of searchable exploits. Output colorization for easy viewing. And more to come! This script is extremely useful for quickly finding privilege escalation vulnerabilities both in on-site and exam environments. Usage ============== When run without arguments, the script performs a 'uname -r' to grab the Linux operating system release version, and returns a list of possible exploits. Links to CVEs and applicable exploit POCs are included. Keep in mind that a patched/back-ported patch may fool this script. Use the -k flag to manually enter a wildcard for the kernel/operating system release version.

## Objective

Reproduce the documented solution for linux exploit suggester 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
./linux-exploit-suggester.pl

  Local Kernel: 4.4.0
  Searching among 73 exploits...

  Possible Exploits
  [1] af_packet
      CVE-2016-8655
      Source: http://www.exploit-db.com/exploits/40871
  [2] dirty_cow
      CVE-2016-5195
      Source: http://www.exploit-db.com/exploits/40616
  [3] exploit_x
      CVE-2018-14665
      Source: http://www.exploit-db.com/exploits/45697
  [4] get_rekt
      CVE-2017-16695
      Source: http://www.exploit-db.com/exploits/45010
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
./linux-exploit-suggester.pl -k 3
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
./linux-exploit-suggester.pl -d

  Exploit Download
  (Download all: 'a' / Individually: '2,4,5' / Exit: ^c)
  Select exploits to download: a

  Downloading https://www.exploit-db.com/raw/40871 -> exploit_af_packet
  Downloading https://www.exploit-db.com/raw/40616 -> exploit_dirty_cow
  Downloading https://www.exploit-db.com/raw/45697 -> exploit_exploit_x
  Downloading https://www.exploit-db.com/raw/45010 -> exploit_get_rekt
```

## Source

- Repository: `migueltc13/TryHackMe`
- Path: `write-ups/level2/Linux PrivEsc/tools/kernel-exploits/linux-exploit-suggester-2/README.md`
- Commit: `8fb919cacbb383a53c34f8f3dc20c5e82af2760a`
- URL: https://github.com/migueltc13/TryHackMe/blob/8fb919cacbb383a53c34f8f3dc20c5e82af2760a/write-ups/level2/Linux%20PrivEsc/tools/kernel-exploits/linux-exploit-suggester-2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
