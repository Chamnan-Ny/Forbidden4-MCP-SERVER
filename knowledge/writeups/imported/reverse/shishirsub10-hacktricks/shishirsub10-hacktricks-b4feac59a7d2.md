# macOS Launch/Environment Constraints & Trust Cache

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D6F02EFE61DAB242`
> Repository: shishirsub10/hacktricks
> Original path: macos-hardening/macos-security-and-privilege-escalation/macos-security-protections/macos-launch-environment-constraints.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/macos-hardening/macos-security-and-privilege-escalation/macos-security-protections/macos-launch-environment-constraints.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `obfuscation`
**Platform:** Unknown
**Difficulty:** 

## Description

Launch constraints in macOS were introduced to enhance security by regulating how, who, and from where a process can be initiated. Initiated in macOS Ventura, they provide a framework that categorizes each system binary into distinct constraint categories, which are defined within the trust cache, a list containing system binaries and their respective hashes​. These constraints extend to every executable binary within the system, entailing a set of rules delineating the requirements for launching a particular binary. The rules encompass self constraints that a binary must satisfy, parent constraints required to be met by its parent process, and responsible constraints to be adhered to by oth

## Concept

Launch constraints in macOS were introduced to enhance security by regulating how, who, and from where a process can be initiated. Initiated in macOS Ventura, they provide a framework that categorizes each system binary into distinct constraint categories, which are defined within the trust cache, a list containing system binaries and their respective hashes​. These constraints extend to every executable binary within the system, entailing a set of rules delineating the requirements for launching a particular binary. The rules encompass self constraints that a binary must satisfy, parent constraints required to be met by its parent process, and responsible constraints to be adhered to by oth

## Objective

Reproduce the documented solution for macOS Launch/Environment Constraints & Trust Cache and recover the flag.

## Prerequisites

- Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Do you work in a cybersecurity company? Do you want to see your company advertised in HackTricks? or do you want to have access to the latest version of the PEASS or download HackTricks in PDF? Check the SUBSCRIPTION PLANS! Discover The PEASS Family, our collection of exclusive NFTs Get the official PEASS & HackTrick Install: python3 -m pip install pyimg4

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- LC Categories
- Environment Constraints
- Enumerating Trust Caches
- Enumerating Trust Caches (command 2)

## Tools

wget, python, file

## Phases

### analysis: LC Categories

A LC as composed by facts and logical operations (and, or..) that combines facts. The facts that a LC can use are documented. For example: is-init-proc: A Boolean value that indicates whether the executable must be the operating system’s initialization process (launchd). is-sip-protected: A Boolean value that indicates whether the executable must be a file protected by System Integrity Protection (SIP). on-authorized-authapfs-volume: A Boolean value that indicates whether the operating system lo

Documented artifact:
Category 1:
        Self Constraint: (on-authorized-authapfs-volume || on-system-volume) && launch-type == 1 && validation-category == 1
        Parent Constraint: is-init-proc

### analysis: Environment Constraints

These are the Launch Constraints set configured in third party applications. The developer can select the facts and logical operands to use in his application to restrict the access to itself. It's possible to enumerate the Environment Constraints of an application with:

```bash
codesign -d -vvvv app.app
```

### enumeration: Enumerating Trust Caches

The previous trust cache files are in format IMG4 and IM4P, being IM4P the payload section of a IMG4 format. You can use pyimg4 to extract the payload of databases: {% code overflow="wrap" %} (Another option could be to use the tool img4tool, which will run even in M1 even if the release is old and for x86\_64 if you install it in the proper locations). Now you can use the tool trustcache to get the information in a readable format: The trust cache follows the following structure, so The LC cate

```bash
# Installation
python3 -m pip install pyimg4

# Extract payloads data
cp /System/Volumes/Preboot/*/boot/*/usr/standalone/firmware/FUD/BaseSystemTrustCache.img4 /tmp
pyimg4 img4 extract -i /tmp/BaseSystemTrustCache.img4 -p /tmp/BaseSystemTrustCache.im4p
pyimg4 im4p extract -i /tmp/BaseSystemTrustCache.im4p -o /tmp/BaseSystemTrustCache.data

cp /System/Volumes/Preboot/*/boot/*/usr/standalone/firmware/FUD/StaticTrustCache.img4 /tmp
pyimg4 img4 extract -i /tmp/StaticTrustCache.img4 -p /tmp/StaticTrustCache.im4p
pyimg4 im4p extract -i /tmp/StaticTrustCache.im4p -o /tmp/StaticTrustCache.data

pyimg4 im4p extract -i /System/Library/Security/OSLaunchPolicyData -o /tmp/OSLaunchPolicyData.data
```

### enumeration: Enumerating Trust Caches (command 2)

The previous trust cache files are in format IMG4 and IM4P, being IM4P the payload section of a IMG4 format. You can use pyimg4 to extract the payload of databases: {% code overflow="wrap" %} (Another option could be to use the tool img4tool, which will run even in M1 even if the release is old and for x86\_64 if you install it in the proper locations). Now you can use the tool trustcache to get the information in a readable format: The trust cache follows the following structure, so The LC cate

```bash
# Install
wget https://github.com/CRKatri/trustcache/releases/download/v2.0/trustcache_macos_arm64
sudo mv ./trustcache_macos_arm64 /usr/local/bin/trustcache
xattr -rc /usr/local/bin/trustcache
chmod +x /usr/local/bin/trustcache

# Run
trustcache info /tmp/OSLaunchPolicyData.data | head
trustcache info /tmp/StaticTrustCache.data | head
trustcache info /tmp/BaseSystemTrustCache.data | head

version = 2
uuid = 35EB5284-FD1E-4A5A-9EFB-4F79402BA6C0
entry count = 969
0065fc3204c9f0765049b82022e4aa5b44f3a9c8 [none] [2] [1]
00aab02b28f99a5da9b267910177c09a9bf488a2 [none] [2] [1]
0186a480beeee93050c6c4699520706729b63eff [none] [2] [2]
0191be4c08426793ff3658ee59138e70441fc98a [none] [2] [3]
01b57a71112235fc6241194058cea5c2c7be3eb1 [none] [2] [2]
01e6934cb8833314ea29640c3f633d740fc187f2 [none] [2] [2]
020bf8c388deaef2740d98223f3d2238b08bab56 [none] [2] [3]
```

### enumeration: Enumerating Trust Caches (command 3)

The previous trust cache files are in format IMG4 and IM4P, being IM4P the payload section of a IMG4 format. You can use pyimg4 to extract the payload of databases: {% code overflow="wrap" %} (Another option could be to use the tool img4tool, which will run even in M1 even if the release is old and for x86\_64 if you install it in the proper locations). Now you can use the tool trustcache to get the information in a readable format: The trust cache follows the following structure, so The LC cate

```c
struct trust_cache_entry2 {
	uint8_t cdhash[CS_CDHASH_LEN];
	uint8_t hash_type;
	uint8_t flags;
	uint8_t constraintCategory;
	uint8_t reserved0;
} __attribute__((__packed__));
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `macos-hardening/macos-security-and-privilege-escalation/macos-security-protections/macos-launch-environment-constraints.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/macos-hardening/macos-security-and-privilege-escalation/macos-security-protections/macos-launch-environment-constraints.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
