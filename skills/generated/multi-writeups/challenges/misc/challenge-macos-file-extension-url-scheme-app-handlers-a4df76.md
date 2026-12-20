---
id: challenge-macos-file-extension-url-scheme-app-handlers-a4df76
name: macOS File Extension & URL scheme app handlers
description: This is a database of all the installed applications in the macOS that can be queried to get information about each installed application such as URL schemes it support and MIME types. It's possible to dump this datase with: {% code overflow="wrap" %} Or using the tool lsdtrip. /usr/libexec/lsd is the brain of the database. It provides several XPC services like .lsd.installation, .lsd.open, .lsd.openurl, and more. But it also requires some entitlements to applications to be able to use the exposed XPC functionalities, like .launchservices.changedefaulthandler or .launchservices.changeurlscheme
category: misc
triggers: [macos file extension url scheme app handlers, general, unknown, macos, file, extension, url, scheme, app, handlers]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-2e1254e7631c
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# macOS File Extension & URL scheme app handlers

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-2e1254e7631c.json` (`TECH-0F2B677374F4DA32`)
**Source validation:** `imported`

## When to use

- macOS File Extension & URL scheme app handlers
- general
- Unknown

## Steps

### 1. LaunchServices Database

This is a database of all the installed applications in the macOS that can be queried to get information about each installed application such as URL schemes it support and MIME types. It's possible to dump this datase with: {% code overflow="wrap" %} Or using the tool lsdtrip. /usr/libexec/lsd is the brain of the database. It provides several XPC services like .lsd.installation, .lsd.open, .lsd.openurl, and more. But it also requires some entitlements to applications to be able to use the expos

```bash
/System/Library/Frameworks/CoreServices.framework/Versions/A/Frameworks/LaunchServices.framework/Versions/A/Support/lsregister -dump
```

### 2. File Extension & URL scheme app handlers

The following line can be useful to find the applications that can open files depending on the extension: {% code overflow="wrap" %} Or use something like SwiftDefaultApps: You can also check the extensions supported by an application doing: Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS &

```bash
/System/Library/Frameworks/CoreServices.framework/Versions/A/Frameworks/LaunchServices.framework/Versions/A/Support/lsregister -dump | grep -E "path:|bindings:|name:"
```

### 3. File Extension & URL scheme app handlers (command 2)

The following line can be useful to find the applications that can open files depending on the extension: {% code overflow="wrap" %} Or use something like SwiftDefaultApps: You can also check the extensions supported by an application doing: Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS &

```bash
./swda getSchemes #Get all the available schemes
./swda getApps #Get all the apps declared
./swda getUTIs #Get all the UTIs
./swda getHandler --URL ftp #Get ftp handler
```

### 4. File Extension & URL scheme app handlers (command 3)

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

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
