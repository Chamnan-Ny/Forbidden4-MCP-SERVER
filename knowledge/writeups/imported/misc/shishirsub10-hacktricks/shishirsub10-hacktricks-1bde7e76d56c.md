# Linux Active Directory

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-953001599E333E65`
> Repository: shishirsub10/hacktricks
> Original path: linux-hardening/privilege-escalation/linux-active-directory.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/linux-hardening/privilege-escalation/linux-active-directory.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

If you have access over an AD in linux (or bash in Windows) you can try https://github.com/lefayjey/linWinPwn to enumerate the AD. You can also check the following page to learn other ways to enumerate AD from linux: {% content-ref url="../../network-services-pentesting/pentesting-ldap.md" %} pentesting-ldap.md {% endcontent-ref %}

## Concept

If you have access over an AD in linux (or bash in Windows) you can try https://github.com/lefayjey/linWinPwn to enumerate the AD. You can also check the following page to learn other ways to enumerate AD from linux: {% content-ref url="../../network-services-pentesting/pentesting-ldap.md" %} pentesting-ldap.md {% endcontent-ref %}

## Objective

Reproduce the documented solution for Linux Active Directory and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- CCACHE ticket reuse from /tmp
- CCACHE ticket reuse from keyring
- CCACHE ticket reuse from SSSD KCM
- Extract accounts from /etc/krb5.keytab

## Tools

python, file, git, crackmapexec

## Phases

### analysis: CCACHE ticket reuse from /tmp

CCACHE files are binary formats for storing Kerberos credentials are typically stored with 600 permissions in /tmp. These files can be identified by their name format, krb5cc_%{uid}, correlating to the user's UID. For authentication ticket verification, the environment variable KRB5CCNAME should be set to the path of the desired ticket file, enabling its reuse. List the current ticket used for authentication with env | grep KRB5CCNAME. The format is portable and the ticket can be reused by setti

```bash
# Find tickets
ls /tmp/ | grep krb5cc
krb5cc_1000

# Prepare to use it
export KRB5CCNAME=/tmp/krb5cc_1000
```

### analysis: CCACHE ticket reuse from keyring

Kerberos tickets stored in a process's memory can be extracted, particularly when the machine's ptrace protection is disabled (/proc/sys/kernel/yama/ptrace_scope). A useful tool for this purpose is found at https://github.com/TarlogicSecurity/tickey, which facilitates the extraction by injecting into sessions and dumping tickets into /tmp. To configure and use this tool, the steps below are followed: This procedure will attempt to inject into various sessions, indicating success by storing extra

```bash
git clone https://github.com/TarlogicSecurity/tickey
cd tickey/tickey
make CONF=Release
/tmp/tickey -i
```

### analysis: CCACHE ticket reuse from SSSD KCM

SSSD maintains a copy of the database at the path /var/lib/sss/secrets/secrets.ldb. The corresponding key is stored as a hidden file at the path /var/lib/sss/secrets/.secrets.mkey. By default, the key is only readable if you have root permissions. Invoking \*\*SSSDKCMExtractor \*\* with the --database and --key parameters will parse the database and decrypt the secrets. The credential cache Kerberos blob can be converted into a usable Kerberos CCache file that can be passed to Mimikatz/Rubeus.

```bash
git clone https://github.com/fireeye/SSSDKCMExtractor
python3 SSSDKCMExtractor.py --database secrets.ldb --key secrets.mkey
```

### exfiltration: Extract accounts from /etc/krb5.keytab

Service account keys, essential for services operating with root privileges, are securely stored in /etc/krb5.keytab files. These keys, akin to passwords for services, demand strict confidentiality. To inspect the keytab file's contents, klist can be employed. The tool is designed to display key details, including the NT Hash for user authentication, particularly when the key type is identified as 23. For Linux users, KeyTabExtract offers functionality to extract the RC4 HMAC hash, which can be

```bash
klist.exe -t -K -e -k FILE:C:/Path/to/your/krb5.keytab
# Output includes service principal details and the NT Hash
```

### exfiltration: Extract accounts from /etc/krb5.keytab (command 2)

Service account keys, essential for services operating with root privileges, are securely stored in /etc/krb5.keytab files. These keys, akin to passwords for services, demand strict confidentiality. To inspect the keytab file's contents, klist can be employed. The tool is designed to display key details, including the NT Hash for user authentication, particularly when the key type is identified as 23. For Linux users, KeyTabExtract offers functionality to extract the RC4 HMAC hash, which can be

```bash
python3 keytabextract.py krb5.keytab
# Expected output varies based on hash availability
```

### exfiltration: Extract accounts from /etc/krb5.keytab (command 3)

Service account keys, essential for services operating with root privileges, are securely stored in /etc/krb5.keytab files. These keys, akin to passwords for services, demand strict confidentiality. To inspect the keytab file's contents, klist can be employed. The tool is designed to display key details, including the NT Hash for user authentication, particularly when the key type is identified as 23. For Linux users, KeyTabExtract offers functionality to extract the RC4 HMAC hash, which can be

```bash
./bifrost -action dump -source keytab -path /path/to/your/file
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `linux-hardening/privilege-escalation/linux-active-directory.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/linux-hardening/privilege-escalation/linux-active-directory.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
