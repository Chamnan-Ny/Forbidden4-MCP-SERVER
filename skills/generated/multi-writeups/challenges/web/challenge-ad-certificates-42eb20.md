---
id: challenge-ad-certificates-42eb20
name: AD Certificates
description: The Subject of the certificate denotes its owner. A Public Key is paired with a privately held key to link the certificate to its rightful owner. The Validity Period, defined by NotBefore and NotAfter dates, marks the certificate's effective duration. A unique Serial Number, provided by the Certificate Authority (CA), identifies each certificate. The Issuer refers to the CA that has issued the certificate. SubjectAlternativeName allows for additional names for the subject, enhancing identification flexibility. Basic Constraints identify if the certificate is for a CA or an end entity and defin
category: web
triggers: [ad certificates, general, unknown, certificates]
tools: [john]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: shishirsub10-hacktricks-27030b669f56
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# AD Certificates

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-27030b669f56.json` (`TECH-BE4CB83713445DD3`)
**Source validation:** `imported`

## When to use

- AD Certificates
- general
- Unknown

## Steps

### 1. Methods to Request Certificates

Certificates can be requested through: 1. Windows Client Certificate Enrollment Protocol (MS-WCCE), using DCOM interfaces. 2. ICertPassage Remote Protocol (MS-ICPR), through named pipes or TCP/IP. 3. The certificate enrollment web interface, with the Certificate Authority Web Enrollment role installed. 4. The Certificate Enrollment Service (CES), in conjunction with the Certificate Enrollment Policy (CEP) service. 5. The Network Device Enrollment Service (NDES) for network devices, using the Sim

```bash
# Example of requesting a certificate using PowerShell
Get-Certificate -Template "User" -CertStoreLocation "cert:\\CurrentUser\\My"
```

### 2. Kerberos Authentication Process

In the Kerberos authentication process, a user's request for a Ticket Granting Ticket (TGT) is signed using the private key of the user's certificate. This request undergoes several validations by the domain controller, including the certificate's validity, path, and revocation status. Validations also include verifying that the certificate comes from a trusted source and confirming the issuer's presence in the NTAUTH certificate store. Successful validations result in the issuance of a TGT. The

```bash
CN=NTAuthCertificates,CN=Public Key Services,CN=Services,CN=Configuration,DC=,DC=
```

### 3. AD Certificate Services Enumeration

AD's certificate services can be enumerated through LDAP queries, revealing information about Enterprise Certificate Authorities (CAs) and their configurations. This is accessible by any domain-authenticated user without special privileges. Tools like Certify and Certipy are used for enumeration and vulnerability assessment in AD CS environments. Commands for using these tools include:

```bash
# Enumerate trusted root CA certificates and Enterprise CAs with Certify
Certify.exe cas
# Identify vulnerable certificate templates with Certify
Certify.exe find /vulnerable

# Use Certipy for enumeration and identifying vulnerable templates
certipy find -vulnerable -u john@corp.local -p Passw0rd -dc-ip {target_ip}

# Enumerate Enterprise CAs and certificate templates with certutil
certutil.exe -TCAInfo
certutil -v -dstemplate
```

**Expected:** revealing information about Enterprise Certificate Authorities (CAs) and their configurations.

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
