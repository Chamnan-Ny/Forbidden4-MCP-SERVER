# macOS Dangerous Entitlements & TCC perms

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BAEF184A8E1016DF`
> Repository: shishirsub10/hacktricks
> Original path: macos-hardening/macos-security-and-privilege-escalation/macos-security-protections/macos-dangerous-entitlements.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/macos-hardening/macos-security-and-privilege-escalation/macos-security-protections/macos-dangerous-entitlements.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

This entitlement allows to get the task port for any process, except the kernel. Check this for more info.

## Concept

This entitlement allows to get the task port for any process, except the kernel. Check this for more info.

## Objective

Reproduce the documented solution for macOS Dangerous Entitlements & TCC perms and recover the flag.

## Prerequisites

- This entitlement allows to use DYLD environment variables that could be used to inject libraries and code. Check this for more info.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- keychain-access-groups
- kTCCServiceAppleEvents
- kTCCServiceAll

## Tools

file

## Phases

### analysis: `keychain-access-groups`

This entitlement list keychain groups the application has access to:

Documented artifact:
keychain-access-groups

        ichat
        apple
        appleaccount
        InternetAccounts
        IMCore

### analysis: **`kTCCServiceAppleEvents`**

Allows the app to send events to other applications that are commonly used for automating tasks. Controlling other apps, it can abuse the permissions granted to these other apps. Like making them ask the user for its password: {% code overflow="wrap" %} Or making them perform arbitrary actions.

```bash
osascript -e 'tell app "App Store" to activate' -e 'tell app "App Store" to activate' -e 'tell app "App Store" to display dialog "App Store requires your password to continue." & return & return default answer "" with icon 1 with hidden answer with title "App Store Alert"'
```

### analysis: `kTCCServiceAll`

According to this blogpost, this TCC permission usually found in the form: Allow the process to ask for all the TCC permissions.

**Expected:** [Key] com.apple.private.tcc.allow-prompting
	[Value]
		[Array]
			[String] kTCCServiceAll

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `macos-hardening/macos-security-and-privilege-escalation/macos-security-protections/macos-dangerous-entitlements.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/macos-hardening/macos-security-and-privilege-escalation/macos-security-protections/macos-dangerous-entitlements.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
