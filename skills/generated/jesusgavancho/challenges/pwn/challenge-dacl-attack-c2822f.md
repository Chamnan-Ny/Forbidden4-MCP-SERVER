---
id: challenge-dacl-attack-c2822f
name: dacl attack
description: We may be able to take a full control of securable objects by getting GenericAll permission on OU (Organizational Unit).
category: pwn
triggers: [dacl attack, general, unknown, dacl, attack]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-684bb4739d24
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [impacket]
---
# dacl attack

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-684bb4739d24.json` (`TECH-74810A270D1C6292`)
**Source validation:** `imported`

## When to use

- dacl attack
- general
- Unknown

## Steps

### 1. 1. Ask TGT for Kerberos Authentication

If we want to use Kerberos authentication for attacking DACL, we need to retrieve a TGT for specific user at first. In addition, to avoid authentication error, we need to synchronize the system time with the domain controller using ntpdate or rdate. The getTGT above dumps a .ccache file which stores TGT. After dumping the .ccache file, set it to an environment variable for using the later processing.

```bash
sudo ntpdate 
# or
sudo rdate -n 

impacket-getTGT -dc-ip  example.local/username:password
```

### 2. 1. Ask TGT for Kerberos Authentication (command 2)

If we want to use Kerberos authentication for attacking DACL, we need to retrieve a TGT for specific user at first. In addition, to avoid authentication error, we need to synchronize the system time with the domain controller using ntpdate or rdate. The getTGT above dumps a .ccache file which stores TGT. After dumping the .ccache file, set it to an environment variable for using the later processing.

```bash
export KRB5CCNAME=username.ccache
```

### 3. 2. Read DACL

We can use Impacket's dacledit which has not yet been merged as of 2023/10/21. The repository is here: https://github.com/ShutdownRepo/impacket/tree/dacledit

```bash
dacledit.py -action read -target TestGroup -principal username -dc-ip {target_ip} example.local/username:password
# -use-ldaps: Use LDAPS instead of LDAP
# -k: Use Kerberos authentication
dacledit.py -action read -target TestGroup -principal username -dc-ip {target_ip} example.local/username:password -use-ldaps -k
```

## Placeholders to review

`KRB5CCNAME`, `LDAPS`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
