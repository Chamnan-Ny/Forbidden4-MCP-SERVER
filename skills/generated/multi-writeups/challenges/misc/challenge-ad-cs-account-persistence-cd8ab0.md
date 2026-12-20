---
id: challenge-ad-cs-account-persistence-cd8ab0
name: AD CS Account Persistence
description: In a scenario where a certificate that allows domain authentication can be requested by a user, an attacker has the opportunity to request and steal this certificate to maintain persistence on a network. By default, the User template in Active Directory allows such requests, though it may sometimes be disabled. Using a tool named Certify, one can search for valid certificates that enable persistent access: It's highlighted that a certificate's power lies in its ability to authenticate as the user it belongs to, regardless of any password changes, as long as the certificate remains valid. Certi
category: misc
triggers: [ad cs account persistence, general, unknown, account, persistence]
tools: [file, openssl]
artifacts: [.pem]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-acab6bbbd778
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# AD CS Account Persistence

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-acab6bbbd778.json` (`TECH-60AE8D511F56FBB2`)
**Source validation:** `imported`

## When to use

- AD CS Account Persistence
- general
- Unknown

## Steps

### 1. **Understanding Active User Credential Theft with Certificates – PERSIST1**

In a scenario where a certificate that allows domain authentication can be requested by a user, an attacker has the opportunity to request and steal this certificate to maintain persistence on a network. By default, the User template in Active Directory allows such requests, though it may sometimes be disabled. Using a tool named Certify, one can search for valid certificates that enable persistent access: It's highlighted that a certificate's power lies in its ability to authenticate as the use

```bash
Certify.exe find /clientauth
```

### 2. **Understanding Active User Credential Theft with Certificates – PERSIST1** (command 2)

In a scenario where a certificate that allows domain authentication can be requested by a user, an attacker has the opportunity to request and steal this certificate to maintain persistence on a network. By default, the User template in Active Directory allows such requests, though it may sometimes be disabled. Using a tool named Certify, one can search for valid certificates that enable persistent access: It's highlighted that a certificate's power lies in its ability to authenticate as the use

```bash
Certify.exe request /ca:CA-SERVER\CA-NAME /template:TEMPLATE-NAME
```

### 3. **Understanding Active User Credential Theft with Certificates – PERSIST1** (command 3)

In a scenario where a certificate that allows domain authentication can be requested by a user, an attacker has the opportunity to request and steal this certificate to maintain persistence on a network. By default, the User template in Active Directory allows such requests, though it may sometimes be disabled. Using a tool named Certify, one can search for valid certificates that enable persistent access: It's highlighted that a certificate's power lies in its ability to authenticate as the use

```bash
openssl pkcs12 -in cert.pem -keyex -CSP "Microsoft Enhanced Cryptographic Provider v1.0" -export -out cert.pfx
```

### 4. **Gaining Machine Persistence with Certificates - PERSIST2**

Another method involves enrolling a compromised system’s machine account for a certificate, utilizing the default Machine template which allows such actions. If an attacker gains elevated privileges on a system, they can use the SYSTEM account to request certificates, providing a form of persistence: This access enables the attacker to authenticate to Kerberos as the machine account and utilize S4U2Self to obtain Kerberos service tickets for any service on the host, effectively granting the atta

```bash
Certify.exe request /ca:dc.theshire.local/theshire-DC-CA /template:Machine /machine
```

## Placeholders to review

`SERVER`, `NAME`, `TEMPLATE`, `CSP`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
