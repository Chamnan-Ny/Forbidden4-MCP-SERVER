# Phishing Case 02 - Digital Forensics Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-22940E0033300BD8`
> Repository: 0xgbreil/CyberTalents-Digital-Forensics-CTFs
> Original path: Easy/Phishing case 02/Phishing case 02.md
> Source: https://github.com/0xgbreil/CyberTalents-Digital-Forensics-CTFs/blob/9d86307210ceedcbd20c3f3e20398169e619e8bf/Easy/Phishing%20case%2002/Phishing%20case%2002.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CyberTalents Digital Forensics CTFs
**Difficulty:** 

## Description

We have received a phishing email, analyze it and answer: X: IP address of the sender? Y: What is the phishing URL? (sub.domain.tld) Flag format: <REDACTED_FLAG>

## Concept

After downloading the provided .eml file, I opened it using a text editor to inspect the email headers and content. By examining the Received header, I identified the sender's IP address:

## Objective

Reproduce the documented solution for Phishing Case 02 - Digital Forensics Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Email Analysis
- Extracting the Phishing URL

## Tools

file, cyberchef

## Phases

### analysis: Email Analysis

After downloading the provided .eml file, I opened it using a text editor to inspect the email headers and content. By examining the Received header, I identified the sender's IP address:

**Expected:** {target_ip}

### exfiltration: **Extracting the Phishing URL**

While reviewing the email, I found a Base64-encoded section containing additional information. I copied the encoded content and decoded it using CyberChef, applying the From Base64 operation. The decoded content revealed the phishing URL:

**Expected:** ohmyomy1.000webhostapp.com

## Source

- Repository: `0xgbreil/CyberTalents-Digital-Forensics-CTFs`
- Path: `Easy/Phishing case 02/Phishing case 02.md`
- Commit: `9d86307210ceedcbd20c3f3e20398169e619e8bf`
- URL: https://github.com/0xgbreil/CyberTalents-Digital-Forensics-CTFs/blob/9d86307210ceedcbd20c3f3e20398169e619e8bf/Easy/Phishing%20case%2002/Phishing%20case%2002.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
