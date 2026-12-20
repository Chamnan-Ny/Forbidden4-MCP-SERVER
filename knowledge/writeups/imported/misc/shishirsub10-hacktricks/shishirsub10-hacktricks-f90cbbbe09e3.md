# macOS Red Teaming

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-06A75ED1A5BE4035`
> Repository: shishirsub10/hacktricks
> Original path: macos-hardening/macos-red-teaming/README.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/macos-hardening/macos-red-teaming/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

JAMF Pro: jamf checkJSSConnection Kandji If you manage to compromise admin credentials to access the management platform, you can potentially compromise all the computers by distributing your malware in the machines. For red teaming in MacOS environments it's highly recommended to have some understanding of how the MDMs work: {% content-ref url="macos-mdm/" %} macos-mdm {% endcontent-ref %}

## Concept

JAMF Pro: jamf checkJSSConnection Kandji If you manage to compromise admin credentials to access the management platform, you can potentially compromise all the computers by distributing your malware in the machines. For red teaming in MacOS environments it's highly recommended to have some understanding of how the MDMs work: {% content-ref url="macos-mdm/" %} macos-mdm {% endcontent-ref %}

## Objective

Reproduce the documented solution for macOS Red Teaming and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- JAMF Device Takeover
- Active Directory
- Users

## Tools

file, bloodhound

## Phases

### analysis: JAMF Device Takeover

The JSS (Jamf Software Server) URL that jamf will use is located in /Library/Preferences/com.jamfsoftware.jamf.plist.\ This file basically contains the URL: {% code overflow="wrap" %} So, an attacker could drop a malicious package (pkg) that overwrites this file when installed setting the URL to a Mythic C2 listener from a Typhon agent to now be able to abuse JAMF as C2. {% code overflow="wrap" %}

```bash
# After changing the URL you could wait for it to be reloaded or execute:
sudo jamf policy -id 0

# TODO: There is an ID, maybe it's possible to have the real jamf connection and another one to the C2
```

**Expected:** plutil -convert xml1 -o - /Library/Preferences/com.jamfsoftware.jamf.plist

[...]
	is_virtual_machine
	
	jss_url
	https://halbornasd.jamfcloud.com/
	last_management_framework_change_id
	4
[...]

### analysis: Active Directory

In some occasions you will find that the MacOS computer is connected to an AD. In this scenario you should try to enumerate the active directory as you are use to it. Find some help in the following pages: {% content-ref url="../../network-services-pentesting/pentesting-ldap.md" %} pentesting-ldap.md {% endcontent-ref %} {% content-ref url="../../windows-hardening/active-directory-methodology/" %} active-directory-methodology {% endcontent-ref %} {% content-ref url="../../network-services-pentes

```bash
dscl "/Active Directory/[Domain]/All Domains" ls /
```

### analysis: Users

The three types of MacOS users are: Local Users — Managed by the local OpenDirectory service, they aren’t connected in any way to the Active Directory. Network Users — Volatile Active Directory users who require a connection to the DC server to authenticate. Mobile Users — Active Directory users with a local backup for their credentials and files. The local information about users and groups is stored in in the folder _/var/db/dslocal/nodes/Default._\ For example, the info about user called _mar

```bash
#User enumeration
dscl . ls /Users
dscl . read /Users/[username]
dscl "/Active Directory/TEST/All Domains" ls /Users
dscl "/Active Directory/TEST/All Domains" read /Users/[username]
dscacheutil -q user

#Computer enumeration
dscl "/Active Directory/TEST/All Domains" ls /Computers
dscl "/Active Directory/TEST/All Domains" read "/Computers/[compname]$"

#Group enumeration
dscl . ls /Groups
dscl . read "/Groups/[groupname]"
dscl "/Active Directory/TEST/All Domains" ls /Groups
dscl "/Active Directory/TEST/All Domains" read "/Groups/[groupname]"

#Domain Information
dsconfigad -show
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `macos-hardening/macos-red-teaming/README.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/macos-hardening/macos-red-teaming/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
