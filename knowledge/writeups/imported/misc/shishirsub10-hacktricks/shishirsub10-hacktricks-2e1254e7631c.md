# macOS File Extension & URL scheme app handlers

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0F2B677374F4DA32`
> Repository: shishirsub10/hacktricks
> Original path: macos-hardening/macos-security-and-privilege-escalation/macos-file-extension-apps.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/macos-hardening/macos-security-and-privilege-escalation/macos-file-extension-apps.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

This is a database of all the installed applications in the macOS that can be queried to get information about each installed application such as URL schemes it support and MIME types. It's possible to dump this datase with: {% code overflow="wrap" %} Or using the tool lsdtrip. /usr/libexec/lsd is the brain of the database. It provides several XPC services like .lsd.installation, .lsd.open, .lsd.openurl, and more. But it also requires some entitlements to applications to be able to use the exposed XPC functionalities, like .launchservices.changedefaulthandler or .launchservices.changeurlschemehandler to change default apps for mime types or url schemes and others. /System/Library/CoreService

## Concept

This is a database of all the installed applications in the macOS that can be queried to get information about each installed application such as URL schemes it support and MIME types. It's possible to dump this datase with: {% code overflow="wrap" %} Or using the tool lsdtrip. /usr/libexec/lsd is the brain of the database. It provides several XPC services like .lsd.installation, .lsd.open, .lsd.openurl, and more. But it also requires some entitlements to applications to be able to use the exposed XPC functionalities, like .launchservices.changedefaulthandler or .launchservices.changeurlschemehandler to change default apps for mime types or url schemes and others. /System/Library/CoreService

## Objective

Reproduce the documented solution for macOS File Extension & URL scheme app handlers and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- LaunchServices Database
- File Extension & URL scheme app handlers
- File Extension & URL scheme app handlers (command 2)
- File Extension & URL scheme app handlers (command 3)

## Tools

file

## Phases

### analysis: LaunchServices Database

This is a database of all the installed applications in the macOS that can be queried to get information about each installed application such as URL schemes it support and MIME types. It's possible to dump this datase with: {% code overflow="wrap" %} Or using the tool lsdtrip. /usr/libexec/lsd is the brain of the database. It provides several XPC services like .lsd.installation, .lsd.open, .lsd.openurl, and more. But it also requires some entitlements to applications to be able to use the expos

```bash
/System/Library/Frameworks/CoreServices.framework/Versions/A/Frameworks/LaunchServices.framework/Versions/A/Support/lsregister -dump
```

### analysis: File Extension & URL scheme app handlers

The following line can be useful to find the applications that can open files depending on the extension: {% code overflow="wrap" %} Or use something like SwiftDefaultApps: You can also check the extensions supported by an application doing: Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS &

```bash
/System/Library/Frameworks/CoreServices.framework/Versions/A/Frameworks/LaunchServices.framework/Versions/A/Support/lsregister -dump | grep -E "path:|bindings:|name:"
```

### analysis: File Extension & URL scheme app handlers (command 2)

The following line can be useful to find the applications that can open files depending on the extension: {% code overflow="wrap" %} Or use something like SwiftDefaultApps: You can also check the extensions supported by an application doing: Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS &

```bash
./swda getSchemes #Get all the available schemes
./swda getApps #Get all the apps declared
./swda getUTIs #Get all the UTIs
./swda getHandler --URL ftp #Get ftp handler
```

### analysis: File Extension & URL scheme app handlers (command 3)

The following line can be useful to find the applications that can open files depending on the extension: {% code overflow="wrap" %} Or use something like SwiftDefaultApps: You can also check the extensions supported by an application doing: Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS &

```bash
cd /Applications/Safari.app/Contents
grep -A3 CFBundleTypeExtensions Info.plist  | grep string
				css
				pdf
				webarchive
				webbookmark
				webhistory
				webloc
				download
				safariextz
				gif
				html
				htm
				js
				jpg
				jpeg
				jp2
				txt
				text
				png
				tiff
				tif
				url
				ico
				xhtml
				xht
				xml
				xbl
				svg
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `macos-hardening/macos-security-and-privilege-escalation/macos-file-extension-apps.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/macos-hardening/macos-security-and-privilege-escalation/macos-file-extension-apps.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
