---
id: challenge-macos-xpc-connecting-process-check-a6ee10
name: macOS XPC Connecting Process Check
description: When a connection is stablished to an XPC service, the server will check if the connection is allowed. These are the checks it would usually perform: 1. Check if the connecting process is signed with an Apple-signed certificate (only given out by Apple). If this isn't verified, an attacker could create a fake certificate to match any other check. 2. Check if the connecting process is signed with the organization’s certificate, (team ID verification). If this isn't verified, any developer certificate from Apple can be used for signing, and connect to the service. 3. Check if the connecting proc
category: misc
triggers: [macos xpc connecting process check, networking, unknown, macos, xpc, connecting, process, check]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-0727204b0b99
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# macOS XPC Connecting Process Check

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-0727204b0b99.json` (`TECH-17E8B524C16C6381`)
**Source validation:** `imported`

## When to use

- macOS XPC Connecting Process Check
- networking
- Unknown

## Steps

### 1. Code Examples

The server will implement this verification in a function called shouldAcceptNewConnection. {% code overflow="wrap" %} The object NSXPCConnection has a private property auditToken (the one that should be used but could change) and a the public property processIdentifier (the one that shouldn't be used). The connecting process could be verified with something like: {% code overflow="wrap" %} If a developer doesn't want to check the version of the client, he could check that the client is not vuln Documented artifact: - (BOOL)listener:(NSXPCListener *)listener shouldAcceptNewConnection:(NSXPCConnection *)newConnection { //Check connection return YES; }

**Expected:** [...] SecRequirementRef requirementRef = NULL; NSString requirementString = @"anchor apple generic and identifier \"xyz.hacktricks.service\" and certificate leaf [subject.CN] = \"TEAMID\" and info [CFBundleShortVersionString] >= \"1.0\""; /* Check: - Signed by a cert signed by Apple - Check the bundle ID - Check the TEAMID of the signing cert - Check the version used */ // Check the requirements with the PID (vulnerable) SecRequirementCreateWithString(requirementString, kSecCSDefaultFlags, &requ

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
