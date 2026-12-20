# Shadow Credentials

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-59309A49DD80F039`
> Repository: shishirsub10/hacktricks
> Original path: windows-hardening/active-directory-methodology/acl-persistence-abuse/shadow-credentials.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/windows-hardening/active-directory-methodology/acl-persistence-abuse/shadow-credentials.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Check the original post for all the information about this technique. As summary: if you can write to the msDS-KeyCredentialLink property of a user/computer, you can retrieve the NT hash of that object. In the post, a method is outlined for setting up public-private key authentication credentials to acquire a unique Service Ticket that includes the target's NTLM hash. This process involves the encrypted NTLM_SUPPLEMENTAL_CREDENTIAL within the Privilege Attribute Certificate (PAC), which can be decrypted.

## Concept

Check the original post for all the information about this technique. As summary: if you can write to the msDS-KeyCredentialLink property of a user/computer, you can retrieve the NT hash of that object. In the post, a method is outlined for setting up public-private key authentication credentials to acquire a unique Service Ticket that includes the target's NTLM hash. This process involves the encrypted NTLM_SUPPLEMENTAL_CREDENTIAL within the Privilege Attribute Certificate (PAC), which can be decrypted.

## Objective

Reproduce the documented solution for Shadow Credentials and recover the flag.

## Prerequisites

- To apply this technique, certain conditions must be met: A minimum of one Windows Server 2016 Domain Controller is needed. The Domain Controller must have a server authentication digital certificate installed. The Active Directory must be at the Windows Server 2016 Functional Level. An account with delegated rights to modify the msDS-KeyCredentialLink attribute of the target object is required.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- [**Whisker**](https://github.com/eladshamir/Whisker)
- [pyWhisker](https://github.com/ShutdownRepo/pywhisker)

## Tools

python, file, impacket

## Phases

### analysis: [**Whisker**](https://github.com/eladshamir/Whisker)

It's based on DSInternals providing a C# interface for this attack. Whisker and its Python counterpart, pyWhisker, enable manipulation of the msDS-KeyCredentialLink attribute to gain control over Active Directory accounts. These tools support various operations like adding, listing, removing, and clearing key credentials from the target object. Whisker functions include: Add: Generates a key pair and adds a key credential. List: Displays all key credential entries. Remove: Deletes a specified ke

```bash
Whisker.exe add /target:computername$ /domain:constoso.local /dc:dc1.contoso.local /path:C:\path\to\file.pfx /password:<REDACTED_SECRET>
```

### analysis: [pyWhisker](https://github.com/ShutdownRepo/pywhisker)

It extends Whisker functionality to UNIX-based systems, leveraging Impacket and PyDSInternals for comprehensive exploitation capabilities, including listing, adding, and removing KeyCredentials, as well as importing and exporting them in JSON format.

```bash
python3 pywhisker.py -d "domain.local" -u "user1" -p "complexpassword" --target "user2" --action "list"
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `windows-hardening/active-directory-methodology/acl-persistence-abuse/shadow-credentials.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/windows-hardening/active-directory-methodology/acl-persistence-abuse/shadow-credentials.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
