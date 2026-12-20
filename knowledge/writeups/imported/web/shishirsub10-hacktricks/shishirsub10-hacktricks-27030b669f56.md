# AD Certificates

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BE4CB83713445DD3`
> Repository: shishirsub10/hacktricks
> Original path: windows-hardening/active-directory-methodology/ad-certificates/README.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/windows-hardening/active-directory-methodology/ad-certificates/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

The Subject of the certificate denotes its owner. A Public Key is paired with a privately held key to link the certificate to its rightful owner. The Validity Period, defined by NotBefore and NotAfter dates, marks the certificate's effective duration. A unique Serial Number, provided by the Certificate Authority (CA), identifies each certificate. The Issuer refers to the CA that has issued the certificate. SubjectAlternativeName allows for additional names for the subject, enhancing identification flexibility. Basic Constraints identify if the certificate is for a CA or an end entity and define usage restrictions. Extended Key Usages (EKUs) delineate the certificate's specific purposes, like

## Concept

The Subject of the certificate denotes its owner. A Public Key is paired with a privately held key to link the certificate to its rightful owner. The Validity Period, defined by NotBefore and NotAfter dates, marks the certificate's effective duration. A unique Serial Number, provided by the Certificate Authority (CA), identifies each certificate. The Issuer refers to the CA that has issued the certificate. SubjectAlternativeName allows for additional names for the subject, enhancing identification flexibility. Basic Constraints identify if the certificate is for a CA or an end entity and define usage restrictions. Extended Key Usages (EKUs) delineate the certificate's specific purposes, like

## Objective

Reproduce the documented solution for AD Certificates and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Methods to Request Certificates
- Kerberos Authentication Process
- AD Certificate Services Enumeration

## Tools

john

## Phases

### analysis: Methods to Request Certificates

Certificates can be requested through: 1. Windows Client Certificate Enrollment Protocol (MS-WCCE), using DCOM interfaces. 2. ICertPassage Remote Protocol (MS-ICPR), through named pipes or TCP/IP. 3. The certificate enrollment web interface, with the Certificate Authority Web Enrollment role installed. 4. The Certificate Enrollment Service (CES), in conjunction with the Certificate Enrollment Policy (CEP) service. 5. The Network Device Enrollment Service (NDES) for network devices, using the Sim

```bash
# Example of requesting a certificate using PowerShell
Get-Certificate -Template "User" -CertStoreLocation "cert:\\CurrentUser\\My"
```

### analysis: Kerberos Authentication Process

In the Kerberos authentication process, a user's request for a Ticket Granting Ticket (TGT) is signed using the private key of the user's certificate. This request undergoes several validations by the domain controller, including the certificate's validity, path, and revocation status. Validations also include verifying that the certificate comes from a trusted source and confirming the issuer's presence in the NTAUTH certificate store. Successful validations result in the issuance of a TGT. The

```bash
CN=NTAuthCertificates,CN=Public Key Services,CN=Services,CN=Configuration,DC=,DC=
```

### enumeration: AD Certificate Services Enumeration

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

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `windows-hardening/active-directory-methodology/ad-certificates/README.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/windows-hardening/active-directory-methodology/ad-certificates/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
