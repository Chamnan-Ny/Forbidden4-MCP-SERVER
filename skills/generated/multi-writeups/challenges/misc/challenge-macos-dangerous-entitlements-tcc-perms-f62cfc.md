---
id: challenge-macos-dangerous-entitlements-tcc-perms-f62cfc
name: macOS Dangerous Entitlements & TCC perms
description: This entitlement allows to get the task port for any process, except the kernel. Check this for more info.
category: misc
triggers: [macos dangerous entitlements tcc perms, general, unknown, macos, dangerous, entitlements, tcc, perms]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-f72dad7c1872
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# macOS Dangerous Entitlements & TCC perms

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-f72dad7c1872.json` (`TECH-BAEF184A8E1016DF`)
**Source validation:** `imported`

## When to use

- macOS Dangerous Entitlements & TCC perms
- general
- Unknown

## Steps

### 1. `keychain-access-groups`

This entitlement list keychain groups the application has access to: Documented artifact: keychain-access-groups ichat apple appleaccount InternetAccounts IMCore

### 2. **`kTCCServiceAppleEvents`**

Allows the app to send events to other applications that are commonly used for automating tasks. Controlling other apps, it can abuse the permissions granted to these other apps. Like making them ask the user for its password: {% code overflow="wrap" %} Or making them perform arbitrary actions.

```bash
osascript -e 'tell app "App Store" to activate' -e 'tell app "App Store" to activate' -e 'tell app "App Store" to display dialog "App Store requires your password to continue." & return & return default answer "" with icon 1 with hidden answer with title "App Store Alert"'
```

### 3. `kTCCServiceAll`

According to this blogpost, this TCC permission usually found in the form: Allow the process to ask for all the TCC permissions.

**Expected:** [Key] com.apple.private.tcc.allow-prompting [Value] [Array] [String] kTCCServiceAll

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
