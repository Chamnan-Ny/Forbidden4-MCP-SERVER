# Android Ads

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C4A73A4338E5E202`
> Repository: google/google-ctf
> Original path: 2020/quals/pwn-app-ads/README.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2020/quals/pwn-app-ads/README.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2020
**Difficulty:** 

## Description

The app has a username and password field and a WebView that displays an attacker provided ad. The goal is to escape the WebView and exfiltrate the contents of the password text field. The intended exploit is a combination of a path traversal bug and a JAR signature verification bypass using Janus.

## Concept

The app has a username and password field and a WebView that displays an attacker provided ad. The goal is to escape the WebView and exfiltrate the contents of the password text field. The intended exploit is a combination of a path traversal bug and a JAR signature verification bypass using Janus.

## Objective

Reproduce the documented solution for Android Ads and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Running

## Tools

python, file

## Phases

### analysis: Running

The app has an empty username and password text fields. These can be populated dynamically at app start to provide the flag value: The app listens for the broadcast with the action com.example.app.LOAD_AD and loads the URL in the WebView at the bottom of the activity.

Documented artifact:
$ adb shell am start com.example.app/.MainActivity
$ adb shell input text 'username'
$ adb shell input keyevent KEYCODE_TAB
$ adb shell input text '<REDACTED_FLAG>'

**Expected:** $ adb shell am broadcast \
    -a 'com.example.app.LOAD_AD' \
    -d 'http://example.com/exploit.html'

## Source

- Repository: `google/google-ctf`
- Path: `2020/quals/pwn-app-ads/README.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2020/quals/pwn-app-ads/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
