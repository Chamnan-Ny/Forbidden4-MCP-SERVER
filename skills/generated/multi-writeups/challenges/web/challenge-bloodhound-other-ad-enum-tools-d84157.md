---
id: challenge-bloodhound-other-ad-enum-tools-d84157
name: BloodHound & Other AD Enum Tools
description: AD Explorer is from Sysinternal Suite: An advanced Active Directory (AD) viewer and editor. You can use AD Explorer to navigate an AD database easily, define favourite locations, view object properties, and attributes without opening dialog boxes, edit permissions, view an object's schema, and execute sophisticated searches that you can save and re-execute.
category: web
triggers: [bloodhound other ad enum tools, general, unknown, bloodhound, other, enum, tools]
tools: [curl, file, docker]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: shishirsub10-hacktricks-a7002cb0512e
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [bloodhound]
---
# BloodHound & Other AD Enum Tools

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-a7002cb0512e.json` (`TECH-A05F2133C220009B`)
**Source validation:** `imported`

## When to use

- BloodHound & Other AD Enum Tools
- general
- Unknown

## Steps

### 1. ADRecon

ADRecon is a tool which extracts and combines various artefacts out of an AD environment. The information can be presented in a specially formatted Microsoft Excel report that includes summary views with metrics to facilitate analysis and provide a holistic picture of the current state of the target AD environment.

```bash
# Run it
.\ADRecon.ps1
```

### 2. Installation

After the creation of BloodHound CE, the entire project was updated for ease of use with Docker. The easiest way to get started is to use its pre-configured Docker Compose configuration. 1. Install Docker Compose. This should be included with the Docker Desktop installation. 2. Run: 4. In a browser, navigate to http://localhost:8080/ui/login. Login with a username of admin and the randomly generated password from the logs. After this you will need to change the randomly generated password and yo

```bash
curl -L https://ghst.ly/getbhce | docker compose -f - up
```

### 3. SharpHound

They have several options but if you want to run SharpHound from a PC joined to the domain, using your current user and extract all the information you can do: You can read more about CollectionMethod and loop session here If you wish to execute SharpHound using different credentials you can create a CMD netonly session and run SharpHound from there: Learn more about Bloodhound in ired.team.

```bash
./SharpHound.exe --CollectionMethods All
Invoke-BloodHound -CollectionMethod All
```

**Expected:** runas /netonly /user:domain\user "powershell.exe -exec bypass"

### 4. Group3r

Group3r is a tool to find vulnerabilities in Active Directory associated Group Policy. \ You need to run group3r from a host inside the domain using any domain user.

```bash
group3r.exe -f 
# -s sends results to stdin
# -f send results to file
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
