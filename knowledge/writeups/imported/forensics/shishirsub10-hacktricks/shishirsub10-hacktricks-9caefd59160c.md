# Malware Analysis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5294BBBBCE65B2D1`
> Repository: shishirsub10/hacktricks
> Original path: forensics/basic-forensic-methodology/malware-analysis.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/forensics/basic-forensic-methodology/malware-analysis.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `malware_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

Use this script to download and merge all the yara malware rules from github: https://gist.github.com/andreafortuna/29c6ea48adf3d45a979a78763cdc7ce9\ Create the _rules_ directory and execute it. This will create a file called _malware\_rules.yar_ which contains all the yara rules for malware.

## Concept

Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @hacktricks_live. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos.

## Objective

Reproduce the documented solution for Malware Analysis and recover the flag.

## Prerequisites

- Install: sudo apt-get install -y yara; sudo apt-get install -y clamav

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Prepare rules
- YaraGen: Check for malware and Create rules
- Loki
- rkhunter

## Tools

wget, python, strings, file

## Phases

### analysis: Prepare rules

Use this script to download and merge all the yara malware rules from github: https://gist.github.com/andreafortuna/29c6ea48adf3d45a979a78763cdc7ce9\ Create the _rules_ directory and execute it. This will create a file called _malware\_rules.yar_ which contains all the yara rules for malware.

```bash
wget https://gist.githubusercontent.com/andreafortuna/29c6ea48adf3d45a979a78763cdc7ce9/raw/4ec711d37f1b428b63bed1f786b26a0654aa2f31/malware_yara_rules.py
mkdir rules
python malware_yara_rules.py
```

### analysis: YaraGen: Check for malware and Create rules

You can use the tool YaraGen to generate yara rules from a binary. Check out these tutorials: Part 1, Part 2, Part 3

```bash
python3 yarGen.py --update
 python3.exe yarGen.py --excludegood -m  ../../mals/
```

### analysis: Loki

Loki is a scanner for Simple Indicators of Compromise.\ Detection is based on four detection methods:

Documented artifact:
1. File Name IOC
   Regex match on full file path/name

2. Yara Rule Check
   Yara signature matches on file data and process memory

3. Hash Check
   Compares known malicious hashes (MD5, SHA1, SHA256) with scanned files
   
4. C2 Back Connect Check
   Compares process connection endpoints with C2 IOCs (new since version v.10)

### analysis: rkhunter

Tools like rkhunter can be used to check the filesystem for possible rootkits and malware.

```bash
sudo ./rkhunter --check -r / -l /tmp/rkhunter.log [--report-warnings-only] [--skip-keypress]
```

### analysis: Apple Binary Signatures

When checking some malware sample you should always check the signature of the binary as the developer that signed it may be already related with malware.

```bash
#Get signer
codesign -vv -d /bin/ls 2>&1 | grep -E "Authority|TeamIdentifier"

#Check if the app’s contents have been modified
codesign --verify --verbose /Applications/Safari.app

#Check if the signature is valid
spctl --assess --verbose /Applications/Safari.app
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `forensics/basic-forensic-methodology/malware-analysis.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/forensics/basic-forensic-methodology/malware-analysis.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
