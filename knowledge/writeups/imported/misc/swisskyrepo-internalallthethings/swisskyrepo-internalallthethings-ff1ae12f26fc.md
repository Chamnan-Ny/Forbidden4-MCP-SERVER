# Active Directory - Certificate ESC5

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DB25818A7EAAEDB4`
> Repository: swisskyrepo/InternalAllTheThings
> Original path: docs/active-directory/ad-adcs-esc05.md
> Source: https://github.com/swisskyrepo/InternalAllTheThings/blob/203bb0c0b290bf7c9158c32d43523b8d66f292c1/docs/active-directory/ad-adcs-esc05.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Escalate the privileges from Domain Administrator in the child domain into Enterprise Administrator at the forest root. Requirements: Add new templates to the "Certificate" Templates container "WRITE" access to the pKIEnrollmentService object Exploitation - Access Control: Use PsExec to launch mmc as SYSTEM on the child DC: psexec.exe /accepteula -i -s mmc Connect to "Configuration naming context" > "Certificate Template" container Open certsrv.msc as SYSTEM and duplicate an existing template Edit the properties of the template to: Granting enroll rights to a principal we control in the child domain. Including Client Authentication in the Application Policies. Allowing SANs in certificate re

## Concept

Escalate the privileges from Domain Administrator in the child domain into Enterprise Administrator at the forest root. Requirements: Add new templates to the "Certificate" Templates container "WRITE" access to the pKIEnrollmentService object Exploitation - Access Control: Use PsExec to launch mmc as SYSTEM on the child DC: psexec.exe /accepteula -i -s mmc Connect to "Configuration naming context" > "Certificate Template" container Open certsrv.msc as SYSTEM and duplicate an existing template Edit the properties of the template to: Granting enroll rights to a principal we control in the child domain. Including Client Authentication in the Application Policies. Allowing SANs in certificate re

## Objective

Reproduce the documented solution for Active Directory - Certificate ESC5 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- ESC5 - Vulnerable PKI Object Access Control
- ESC5 - Vulnerable PKI Object Access Control (command 2)

## Phases

### analysis: ESC5 - Vulnerable PKI Object Access Control

Escalate the privileges from Domain Administrator in the child domain into Enterprise Administrator at the forest root. Requirements: Add new templates to the "Certificate" Templates container "WRITE" access to the pKIEnrollmentService object Exploitation - Access Control: Use PsExec to launch mmc as SYSTEM on the child DC: psexec.exe /accepteula -i -s mmc Connect to "Configuration naming context" > "Certificate Template" container Open certsrv.msc as SYSTEM and duplicate an existing template Ed

```bash
certipy ca -backup -u user@domain.local -p password -dc-ip {target_ip} -ca 'DOMAIN-CA' -target {target_ip} -debug
```

### analysis: ESC5 - Vulnerable PKI Object Access Control (command 2)

Escalate the privileges from Domain Administrator in the child domain into Enterprise Administrator at the forest root. Requirements: Add new templates to the "Certificate" Templates container "WRITE" access to the pKIEnrollmentService object Exploitation - Access Control: Use PsExec to launch mmc as SYSTEM on the child DC: psexec.exe /accepteula -i -s mmc Connect to "Configuration naming context" > "Certificate Template" container Open certsrv.msc as SYSTEM and duplicate an existing template Ed

```bash
certipy forge -ca-pfx 'DOMAIN-CA.pfx' -upn administrator@domain.local
```

## Source

- Repository: `swisskyrepo/InternalAllTheThings`
- Path: `docs/active-directory/ad-adcs-esc05.md`
- Commit: `203bb0c0b290bf7c9158c32d43523b8d66f292c1`
- URL: https://github.com/swisskyrepo/InternalAllTheThings/blob/203bb0c0b290bf7c9158c32d43523b8d66f292c1/docs/active-directory/ad-adcs-esc05.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
