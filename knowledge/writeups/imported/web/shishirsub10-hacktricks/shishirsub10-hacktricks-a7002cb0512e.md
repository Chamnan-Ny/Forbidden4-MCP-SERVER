# BloodHound & Other AD Enum Tools

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A05F2133C220009B`
> Repository: shishirsub10/hacktricks
> Original path: windows-hardening/active-directory-methodology/bloodhound.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/windows-hardening/active-directory-methodology/bloodhound.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

AD Explorer is from Sysinternal Suite: An advanced Active Directory (AD) viewer and editor. You can use AD Explorer to navigate an AD database easily, define favourite locations, view object properties, and attributes without opening dialog boxes, edit permissions, view an object's schema, and execute sophisticated searches that you can save and re-execute.

## Concept

AD Explorer is from Sysinternal Suite: An advanced Active Directory (AD) viewer and editor. You can use AD Explorer to navigate an AD database easily, define favourite locations, view object properties, and attributes without opening dialog boxes, edit permissions, view an object's schema, and execute sophisticated searches that you can save and re-execute.

## Objective

Reproduce the documented solution for BloodHound & Other AD Enum Tools and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- ADRecon
- Installation
- SharpHound
- Group3r

## Tools

curl, file, docker, bloodhound

## Phases

### recon: ADRecon

ADRecon is a tool which extracts and combines various artefacts out of an AD environment. The information can be presented in a specially formatted Microsoft Excel report that includes summary views with metrics to facilitate analysis and provide a holistic picture of the current state of the target AD environment.

```bash
# Run it
.\ADRecon.ps1
```

### analysis: Installation

After the creation of BloodHound CE, the entire project was updated for ease of use with Docker. The easiest way to get started is to use its pre-configured Docker Compose configuration. 1. Install Docker Compose. This should be included with the Docker Desktop installation. 2. Run: 4. In a browser, navigate to http://localhost:8080/ui/login. Login with a username of admin and the randomly generated password from the logs. After this you will need to change the randomly generated password and yo

```bash
curl -L https://ghst.ly/getbhce | docker compose -f - up
```

### analysis: SharpHound

They have several options but if you want to run SharpHound from a PC joined to the domain, using your current user and extract all the information you can do: You can read more about CollectionMethod and loop session here If you wish to execute SharpHound using different credentials you can create a CMD netonly session and run SharpHound from there: Learn more about Bloodhound in ired.team.

```bash
./SharpHound.exe --CollectionMethods All
Invoke-BloodHound -CollectionMethod All
```

**Expected:** runas /netonly /user:domain\user "powershell.exe -exec bypass"

### analysis: Group3r

Group3r is a tool to find vulnerabilities in Active Directory associated Group Policy. \ You need to run group3r from a host inside the domain using any domain user.

```bash
group3r.exe -f 
# -s sends results to stdin
# -f send results to file
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `windows-hardening/active-directory-methodology/bloodhound.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/windows-hardening/active-directory-methodology/bloodhound.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
