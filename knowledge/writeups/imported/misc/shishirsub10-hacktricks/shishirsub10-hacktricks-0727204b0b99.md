# macOS XPC Connecting Process Check

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-17E8B524C16C6381`
> Repository: shishirsub10/hacktricks
> Original path: macos-hardening/macos-security-and-privilege-escalation/macos-proces-abuse/macos-ipc-inter-process-communication/macos-xpc/macos-xpc-connecting-process-check/README.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/macos-hardening/macos-security-and-privilege-escalation/macos-proces-abuse/macos-ipc-inter-process-communication/macos-xpc/macos-xpc-connecting-process-check/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `networking`
**Platform:** Unknown
**Difficulty:** 

## Description

When a connection is stablished to an XPC service, the server will check if the connection is allowed. These are the checks it would usually perform: 1. Check if the connecting process is signed with an Apple-signed certificate (only given out by Apple). If this isn't verified, an attacker could create a fake certificate to match any other check. 2. Check if the connecting process is signed with the organization’s certificate, (team ID verification). If this isn't verified, any developer certificate from Apple can be used for signing, and connect to the service. 3. Check if the connecting process contains a proper bundle ID. If this isn't verified, any tool signed by the same org could be us

## Concept

When a connection is stablished to an XPC service, the server will check if the connection is allowed. These are the checks it would usually perform: 1. Check if the connecting process is signed with an Apple-signed certificate (only given out by Apple). If this isn't verified, an attacker could create a fake certificate to match any other check. 2. Check if the connecting process is signed with the organization’s certificate, (team ID verification). If this isn't verified, any developer certificate from Apple can be used for signing, and connect to the service. 3. Check if the connecting process contains a proper bundle ID. If this isn't verified, any tool signed by the same org could be us

## Objective

Reproduce the documented solution for macOS XPC Connecting Process Check and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Code Examples

## Phases

### analysis: Code Examples

The server will implement this verification in a function called shouldAcceptNewConnection. {% code overflow="wrap" %} The object NSXPCConnection has a private property auditToken (the one that should be used but could change) and a the public property processIdentifier (the one that shouldn't be used). The connecting process could be verified with something like: {% code overflow="wrap" %} If a developer doesn't want to check the version of the client, he could check that the client is not vuln

Documented artifact:
- (BOOL)listener:(NSXPCListener *)listener shouldAcceptNewConnection:(NSXPCConnection *)newConnection {
    //Check connection
    return YES;
}

**Expected:** [...]
SecRequirementRef requirementRef = NULL;
NSString requirementString = @"anchor apple generic and identifier \"xyz.hacktricks.service\" and certificate leaf [subject.CN] = \"TEAMID\" and info [CFBundleShortVersionString] >= \"1.0\"";
/* Check:
- Signed by a cert signed by Apple
- Check the bundle ID
- Check the TEAMID of the signing cert
- Check the version used
*/

// Check the requirements with the PID (vulnerable)
SecRequirementCreateWithString(requirementString, kSecCSDefaultFlags, &requirementRef);
SecCodeCheckValidity(code, kSecCSDefaultFlags, requirementRef);

// Check the requirements wuing the auditToken (secure)
SecTaskRef taskRef = SecTaskCreateWithAuditToken(NULL, ((ExtendedNSXPCConnection*)newConnection).auditToken);
SecTaskValidateForRequirement(taskRef, (__bridge CFStringRef)(requirementString))
...
[...]
CFDictionaryRef csInfo = NULL;
SecCodeCopySigningInformation(code, kSecCSDynamicInformation, &csInfo);
uint32_t csFlags = [((__bridge NSDictionary *)csInfo)[(__bridge NSString *)kSecCodeInfoStatus] intValue];
const uint32_t cs_hard = 0x100;        // don't load invalid page. 
const uint32_t cs_kill = 0x200;        // Kill process if page is invalid
const uint32

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `macos-hardening/macos-security-and-privilege-escalation/macos-proces-abuse/macos-ipc-inter-process-communication/macos-xpc/macos-xpc-connecting-process-check/README.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/macos-hardening/macos-security-and-privilege-escalation/macos-proces-abuse/macos-ipc-inter-process-communication/macos-xpc/macos-xpc-connecting-process-check/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
