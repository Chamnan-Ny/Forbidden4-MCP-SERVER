# Diagnosis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5ED93B21204DB4E0`
> Repository: Gems52/deadface-ctf-2026-writeups
> Original path: writeups/mobile/diagnosis.md
> Source: https://github.com/Gems52/deadface-ctf-2026-writeups/blob/ea9f891a7b86244656e60ddbad81cf3c8d8fe231/writeups/mobile/diagnosis.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: misc

**Category:** `misc`
**Subcategory:** `mobile`
**Platform:** Unknown
**Difficulty:** 

## Description

A ZIP file containing an Android application package (app-release.apk) for "De Monne Financial", a fictional banking app. The story: DEADFACE managed to access customer data that normal users should never see, and De Monne's own server logs were turned off, so nobody knows exactly how the attackers got in. The task is to figure out whether DEADFACE compromised a developer account, or whether something was simply hardcoded into the app that gave them easy access.

## Concept

A ZIP file containing an Android application package (app-release.apk) for "De Monne Financial", a fictional banking app. The story: DEADFACE managed to access customer data that normal users should never see, and De Monne's own server logs were turned off, so nobody knows exactly how the attackers got in. The task is to figure out whether DEADFACE compromised a developer account, or whether something was simply hardcoded into the app that gave them easy access.

## Objective

Reproduce the documented solution for Diagnosis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- 1. Unpack the APK
- 3. Search for hardcoded secrets
- 4. Find a second hardcoded secret: a backdoor account
- 5. Find the hidden diagnostic screen

## Tools

python, strings, file, jadx

## Phases

### analysis: 1. Unpack the APK

An Android APK file is really just a ZIP archive. Unzipping it exposes the app's compiled Java/Kotlin bytecode (in one or more classes.dex files), its resources, and its manifest:

```bash
unzip app-release.apk -d extracted/
ls extracted/
classes.dex classes2.dex AndroidManifest.xml resources.arsc ...
```

### analysis: 3. Search for hardcoded secrets

Searching the extracted string table for security-sensitive keywords (token, password, secret, admin, internal...) immediately surfaced a very suspicious field name: INTERNAL_API_TOKEN, used inside a class called InternalTokenInterceptor. This class adds an HTTP header called X-Internal-Token to every network request the app makes. The class that constructs this interceptor (ApiClient.getInstance()) passes the token value in directly as a literal string, with no decryption step: This is a real,

```java
new InternalTokenInterceptor(
    "zqJRlVwBA9Xm2lE5EPjgbj/4rOxlkYZgDtkdP7jV80rZgLFrlnOEn+VAu31YKQrR"
)
```

### analysis: 4. Find a second hardcoded secret: a backdoor account

Continuing the same search through LoginActivity.attemptLogin() revealed a second hardcoded secret: a full email/password pair, apparently left behind for internal testing or auditing: This is a backdoor account baked directly into the compiled app, with a simple, guessable password, a textbook way for an attacker to get in without needing to "hack" anything technical at all.

**Expected:** email:    audit@demonne-financial.local
password: <REDACTED_SECRET>

### analysis: 5. Find the hidden diagnostic screen

Both secrets above are genuine vulnerabilities, but neither directly contains this challenge's flag. Continuing to search the app's classes for anything unusual found a class called DiagnosticActivity, tucked away inside an internal package, the kind of screen developers build for debugging purposes and normally remove before shipping to the public, but which was accidentally left inside this build. Disassembling this activity's code and reading the literal strings it loads revealed that it buil

Documented artifact:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
diagnostic.code : <REDACTED_FLAG>
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
status           : internal build — not for distribution

### flag_recovery: Flag

← Back to index

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `Gems52/deadface-ctf-2026-writeups`
- Path: `writeups/mobile/diagnosis.md`
- Commit: `ea9f891a7b86244656e60ddbad81cf3c8d8fe231`
- URL: https://github.com/Gems52/deadface-ctf-2026-writeups/blob/ea9f891a7b86244656e60ddbad81cf3c8d8fe231/writeups/mobile/diagnosis.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
