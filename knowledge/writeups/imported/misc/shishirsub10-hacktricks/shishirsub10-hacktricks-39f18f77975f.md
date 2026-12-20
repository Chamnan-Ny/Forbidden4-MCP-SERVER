# Tapjacking

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3C37B51005F7D95C`
> Repository: shishirsub10/hacktricks
> Original path: mobile-pentesting/android-app-pentesting/tapjacking.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/mobile-pentesting/android-app-pentesting/tapjacking.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Tapjacking is an attack where a malicious application is launched and positions itself on top of a victim application. Once it visibly obscures the victim app, its user interface is designed in such a way as to trick the user to interact with it, while it is passing the interaction along to the victim app.\ In effect, it is blinding the user from knowing they are actually performing actions on the victim app.

## Concept

Tapjacking is an attack where a malicious application is launched and positions itself on top of a victim application. Once it visibly obscures the victim app, its user interface is designed in such a way as to trick the user to interact with it, while it is passing the interaction along to the victim app.\ In effect, it is blinding the user from knowing they are actually performing actions on the victim app.

## Objective

Reproduce the documented solution for Tapjacking and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- setFilterTouchesWhenObscured

## Phases

### analysis: **`setFilterTouchesWhenObscured`**

The attribute setFilterTouchesWhenObscured set to true can also prevent the exploitation of this vulnerability if the Android version is lower.\ If set to true, for example, a button can be automatically disabled if it is obscured:

Documented artifact:

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `mobile-pentesting/android-app-pentesting/tapjacking.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/mobile-pentesting/android-app-pentesting/tapjacking.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
