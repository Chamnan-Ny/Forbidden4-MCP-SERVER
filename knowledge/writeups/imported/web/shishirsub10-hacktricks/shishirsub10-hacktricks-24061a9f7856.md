# FreeIPA Pentesting

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CB0CF50170E74B72`
> Repository: shishirsub10/hacktricks
> Original path: linux-hardening/freeipa-pentesting.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/linux-hardening/freeipa-pentesting.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

In https://posts.specterops.io/attacking-freeipa-part-iii-finding-a-path-677405b5b95e you can find a simple example of how to abuse some permissions to compromise the domain.

## Concept

In https://posts.specterops.io/attacking-freeipa-part-iii-finding-a-path-677405b5b95e you can find a simple example of how to abuse some permissions to compromise the domain.

## Objective

Reproduce the documented solution for FreeIPA Pentesting and recover the flag.

## Prerequisites

- The file at /etc/krb5.conf is where Kerberos client information, necessary for enrollment in the domain, is stored. This includes KDCs and admin servers' locations, default settings, and mappings. System-wide defaults for IPA clients and servers are set in the file located at /etc/ipa/default.conf. Hosts within the domain must have a krb5.keytab file at /etc/krb5.keytab for authentication processe

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Hosts, Users, and Groups
- Hosts, Users, and Groups (command 2)
- HBAC-Rules
- Sudo-Rules

## Tools

file, hashcat, john

## Phases

### analysis: Hosts, Users, and Groups

It's possible to create hosts, users and groups. Hosts and users are sorted into containers called “Host Groups” and “User Groups” respectively. These are similar to Organizational Units (OU). By default in FreeIPA, the LDAP server allows for anonymous binds, and a large swath of data is enumerable unauthenticated. This can enumerate all data available unauthenticated: To get more information you need to use an authenticated session (check the Authentication section to learn how to prepare an au

```bash
# Get all users of domain
ldapsearch -Y gssapi -b "cn=users,cn=compat,dc=domain_name,dc=local"

# Get users groups
ldapsearch -Y gssapi -b "cn=groups,cn=accounts,dc=domain_name,dc=local"

# Get all the hosts
ldapsearch -Y gssapi -b "cn=computers,cn=accounts,dc=domain_name,dc=local"

# Get hosts groups
ldapsearch -Y gssapi -b "cn=hostgroups,cn=accounts,dc=domain_name,dc=local"
```

**Expected:** ldapsearch -x

### analysis: Hosts, Users, and Groups  (command 2)

It's possible to create hosts, users and groups. Hosts and users are sorted into containers called “Host Groups” and “User Groups” respectively. These are similar to Organizational Units (OU). By default in FreeIPA, the LDAP server allows for anonymous binds, and a large swath of data is enumerable unauthenticated. This can enumerate all data available unauthenticated: To get more information you need to use an authenticated session (check the Authentication section to learn how to prepare an au

```bash
ipa user-find
ipa usergroup-find
ipa host-find
ipa host-group-find

-------------------

ipa user-show  --all
ipa usergroup-show  --all
ipa host-find  --all
ipa hostgroup-show  --all
```

**Expected:** ldapsearch -x

### analysis: HBAC-Rules

There are the rules that grant specific permissions to users or hosts over resources (hosts, services, service groups...)

```bash
# Enumerate using ldap
ldapsearch -Y gssapi -b "cn=hbac,dc=domain_name,dc=local"
# Using ipa
ipa hbacrule-find
# Show info of rule
ipa hbacrule-show  --all
```

### privilege_escalation: Sudo-Rules

FreeIPA enables centralized control over sudo permissions via sudo-rules. These rules allow or limit the execution of commands with sudo on hosts within the domain. An attacker could potentially identify the applicable hosts, users, and allowed commands by examining these rulesets.

```bash
# Enumerate using ldap
ldapsearch -Y gssapi -b "cn=sudorules,cn=sudo,dc=domain_name,dc=local"
# Using ipa
ipa sudorule-find
# Show info of rule
ipa sudorule-show  --all
```

### analysis: Role-Based Access Control

A role is comprised of various privileges, each of which encompasses a collection of permissions. These roles can be assigned to Users, User Groups, Hosts, Host Groups, and Services. For instance, consider the default “User Administrator” role in FreeIPA to exemplify this structure. The role User Administrator has these privileges: User Administrators Group Administrators Stage User Administrators With the following commands it's possibel to enumerate the roles, privileges and permissions:

```bash
# Using ldap
ldapsearch -Y gssapi -b "cn=roles,cn=accounts,dc=westeros,dc=local"
# Using ipa binary
ipa role-find
ipa role-show  --all
ipa privilege-find
ipa privilege-show  --all
ipa permission-find
ipa permission-show  --all
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `linux-hardening/freeipa-pentesting.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/linux-hardening/freeipa-pentesting.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
