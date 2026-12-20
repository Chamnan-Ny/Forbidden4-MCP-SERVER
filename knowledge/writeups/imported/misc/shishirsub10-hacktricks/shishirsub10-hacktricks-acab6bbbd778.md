# AD CS Account Persistence

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-60AE8D511F56FBB2`
> Repository: shishirsub10/hacktricks
> Original path: windows-hardening/active-directory-methodology/ad-certificates/account-persistence.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/windows-hardening/active-directory-methodology/ad-certificates/account-persistence.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

In a scenario where a certificate that allows domain authentication can be requested by a user, an attacker has the opportunity to request and steal this certificate to maintain persistence on a network. By default, the User template in Active Directory allows such requests, though it may sometimes be disabled. Using a tool named Certify, one can search for valid certificates that enable persistent access: It's highlighted that a certificate's power lies in its ability to authenticate as the user it belongs to, regardless of any password changes, as long as the certificate remains valid. Certificates can be requested through a graphical interface using certmgr.msc or through the command line

## Concept

In a scenario where a certificate that allows domain authentication can be requested by a user, an attacker has the opportunity to request and steal this certificate to maintain persistence on a network. By default, the User template in Active Directory allows such requests, though it may sometimes be disabled. Using a tool named Certify, one can search for valid certificates that enable persistent access: It's highlighted that a certificate's power lies in its ability to authenticate as the user it belongs to, regardless of any password changes, as long as the certificate remains valid. Certificates can be requested through a graphical interface using certmgr.msc or through the command line

## Objective

Reproduce the documented solution for AD CS Account Persistence and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Understanding Active User Credential Theft with Certificates – PERSIST1
- Understanding Active User Credential Theft with Certificates – PERSIST1** (command 2)
- Understanding Active User Credential Theft with Certificates – PERSIST1** (command 3)
- Gaining Machine Persistence with Certificates - PERSIST2

## Tools

file, openssl

## Phases

### analysis: **Understanding Active User Credential Theft with Certificates – PERSIST1**

In a scenario where a certificate that allows domain authentication can be requested by a user, an attacker has the opportunity to request and steal this certificate to maintain persistence on a network. By default, the User template in Active Directory allows such requests, though it may sometimes be disabled. Using a tool named Certify, one can search for valid certificates that enable persistent access: It's highlighted that a certificate's power lies in its ability to authenticate as the use

```bash
Certify.exe find /clientauth
```

### analysis: **Understanding Active User Credential Theft with Certificates – PERSIST1** (command 2)

In a scenario where a certificate that allows domain authentication can be requested by a user, an attacker has the opportunity to request and steal this certificate to maintain persistence on a network. By default, the User template in Active Directory allows such requests, though it may sometimes be disabled. Using a tool named Certify, one can search for valid certificates that enable persistent access: It's highlighted that a certificate's power lies in its ability to authenticate as the use

```bash
Certify.exe request /ca:CA-SERVER\CA-NAME /template:TEMPLATE-NAME
```

### analysis: **Understanding Active User Credential Theft with Certificates – PERSIST1** (command 3)

In a scenario where a certificate that allows domain authentication can be requested by a user, an attacker has the opportunity to request and steal this certificate to maintain persistence on a network. By default, the User template in Active Directory allows such requests, though it may sometimes be disabled. Using a tool named Certify, one can search for valid certificates that enable persistent access: It's highlighted that a certificate's power lies in its ability to authenticate as the use

```bash
openssl pkcs12 -in cert.pem -keyex -CSP "Microsoft Enhanced Cryptographic Provider v1.0" -export -out cert.pfx
```

### post_exploitation: **Gaining Machine Persistence with Certificates - PERSIST2**

Another method involves enrolling a compromised system’s machine account for a certificate, utilizing the default Machine template which allows such actions. If an attacker gains elevated privileges on a system, they can use the SYSTEM account to request certificates, providing a form of persistence: This access enables the attacker to authenticate to Kerberos as the machine account and utilize S4U2Self to obtain Kerberos service tickets for any service on the host, effectively granting the atta

```bash
Certify.exe request /ca:dc.theshire.local/theshire-DC-CA /template:Machine /machine
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `windows-hardening/active-directory-methodology/ad-certificates/account-persistence.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/windows-hardening/active-directory-methodology/ad-certificates/account-persistence.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
