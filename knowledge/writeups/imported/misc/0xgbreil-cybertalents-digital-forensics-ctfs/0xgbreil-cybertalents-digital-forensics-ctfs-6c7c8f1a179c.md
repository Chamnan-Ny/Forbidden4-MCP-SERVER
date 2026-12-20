# Mailer Challenge Description

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-47F8CB01A7710086`
> Repository: 0xgbreil/CyberTalents-Digital-Forensics-CTFs
> Original path: Easy/Mailer/Mailer.md
> Source: https://github.com/0xgbreil/CyberTalents-Digital-Forensics-CTFs/blob/9d86307210ceedcbd20c3f3e20398169e619e8bf/Easy/Mailer/Mailer.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CyberTalents Digital Forensics CTFs
**Difficulty:** 

## Description

we got the evidence for the phishing Email but we need to know the name of malware file .

## Concept

we got the evidence for the phishing Email but we need to know the name of malware file .

## Objective

Reproduce the documented solution for Mailer Challenge Description and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1: Identifying the Files
- Step 3: Searching for Suspicious Files
- Final Flag

## Tools

strings, file

## Phases

### analysis: Step 1: Identifying the Files

First, we check the file types using the file command: The result shows that Sent is a text file, while Inbox is an HTML document. Both files contain email-related data.

```bash
file Inbox Sent
```

**Expected:** shows that Sent is a text file, while Inbox is an HTML document.

### analysis: Step 3: Searching for Suspicious Files

Since the challenge asks for the malware file name, I searched both files for suspicious file extensions using strings and grep: Among the results, this stood out:

```bash
strings Sent Inbox | grep -Ei '\.(exe|dll|bat|cmd|scr|vbs|js|jse|wsf|ps1|psm1|sh|py|docm|xlsm|pptm|doc|xls|ppt|zip|rar|7z|tar|gz|msi|apk|jar|iso|img|bin|hta)'
```

**Expected:** ctbank.com/Mal_strike8941934890753353453.exe
http://www.ctbank.com/Mal_strike8941934890753353453.exe

### flag_recovery: Final Flag

The Flag is :

```bash
<REDACTED_FLAG>
```

## Source

- Repository: `0xgbreil/CyberTalents-Digital-Forensics-CTFs`
- Path: `Easy/Mailer/Mailer.md`
- Commit: `9d86307210ceedcbd20c3f3e20398169e619e8bf`
- URL: https://github.com/0xgbreil/CyberTalents-Digital-Forensics-CTFs/blob/9d86307210ceedcbd20c3f3e20398169e619e8bf/Easy/Mailer/Mailer.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
