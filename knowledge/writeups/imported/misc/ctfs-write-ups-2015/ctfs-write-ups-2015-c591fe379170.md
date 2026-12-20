# Cyber Security Challenge 2015: Reverse That App

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-03B508C994B652CF`
> Repository: ctfs/write-ups-2015
> Original path: cyber-security-challenge-2015/mobile-application-security/reverse-that-app/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/cyber-security-challenge-2015/mobile-application-security/reverse-that-app/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Cyber Security Challenge 2015
**Difficulty:** 

## Description

Category: Mobile Application Security Points: 20 Description: We have intercepted a malicious Android binary, and we need your help analyzing the application! Reports from the wild say that this piece of malware is sending text messages to a premium number, resulting in a huge phone bill for the victims! This needs to stop… Can you identify the mobile number of the attacker so we can track him down? Answer in this format: +XX XXX XXX XXX Kbank.apk

## Concept

Category: Mobile Application Security Points: 20 Description: We have intercepted a malicious Android binary, and we need your help analyzing the application! Reports from the wild say that this piece of malware is sending text messages to a premium number, resulting in a huge phone bill for the victims! This needs to stop… Can you identify the mobile number of the attacker so we can track him down? Answer in this format: +XX XXX XXX XXX Kbank.apk

## Objective

Reproduce the documented solution for Cyber Security Challenge 2015: Reverse That App and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Phases

### analysis: Write-up

After decompiling Kbank.apk you can find the the answer in the following class: src\com\fake\site\sms\sms.java. The following variable contains the solution:

```java
public static final String NUMBER = "+79163525068";
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `cyber-security-challenge-2015/mobile-application-security/reverse-that-app/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/cyber-security-challenge-2015/mobile-application-security/reverse-that-app/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
