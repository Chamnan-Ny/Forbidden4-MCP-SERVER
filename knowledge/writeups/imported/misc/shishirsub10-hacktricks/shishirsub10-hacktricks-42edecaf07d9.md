# 873 - Pentesting Rsync

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E39432CD16F669A8`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/873-pentesting-rsync.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/873-pentesting-rsync.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

From wikipedia: rsync is a utility for efficiently transferring and synchronizing files between a computer and an external hard drive and across networked computers by comparing the modification times)and sizes of files.[\[3\]](https://en.wikipedia.org/wiki/Rsync#cite\_note-man\_page-3) It is commonly found on Unix-like operating systems. The rsync algorithm is a type of delta encoding, and is used for minimizing network usage. Zlib may be used for additional data compression,[\[3\]](https://en.wikipedia.org/wiki/Rsync#cite\_note-man\_page-3) and SSH or stunnel can be used for security. Default port: 873

## Concept

From wikipedia: rsync is a utility for efficiently transferring and synchronizing files between a computer and an external hard drive and across networked computers by comparing the modification times)and sizes of files.[\[3\]](https://en.wikipedia.org/wiki/Rsync#cite\_note-man\_page-3) It is commonly found on Unix-like operating systems. The rsync algorithm is a type of delta encoding, and is used for minimizing network usage. Zlib may be used for additional data compression,[\[3\]](https://en.wikipedia.org/wiki/Rsync#cite\_note-man\_page-3) and SSH or stunnel can be used for security. Default port: 873

## Objective

Reproduce the documented solution for 873 - Pentesting Rsync and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic Information
- Enumerating Shared Folders
- Manual Rsync Usage
- Manual Rsync Usage (command 2)

## Tools

nmap, netcat, file

## Phases

### analysis: **Basic Information**

From wikipedia: rsync is a utility for efficiently transferring and synchronizing files between a computer and an external hard drive and across networked computers by comparing the modification times)and sizes of files.[\[3\]](https://en.wikipedia.org/wiki/Rsync#cite\_note-man\_page-3) It is commonly found on Unix-like operating systems. The rsync algorithm is a type of delta encoding, and is used for minimizing network usage. Zlib may be used for additional data compression,[\[3\]](https://en.

**Expected:** PORT    STATE SERVICE REASON
873/tcp open  rsync   syn-ack

### enumeration: **Enumerating Shared Folders**

Rsync modules are recognized as directory shares that might be protected with passwords. To identify available modules and check if they require passwords, the following commands are used: Be aware that some shares might not appear in the list, possibly hiding them. Additionally, accessing some shares might be restricted to specific credentials, indicated by an "Access Denied" message.

```bash
nmap -sV --script "rsync-list-modules" -p  
msf> use auxiliary/scanner/rsync/modules_list

# Example with IPv6 and alternate port
rsync -av --list-only rsync://[dead:beef::250:56ff:feb9:e90a]:8730
```

### analysis: Manual Rsync Usage

Upon obtaining a module list, actions depend on whether authentication is needed. Without authentication, listing and copying files from a shared folder to a local directory is achieved through: This process recursively transfers files, preserving their attributes and permissions. With credentials, listing and downloading from a shared folder can be done as follows, where a password prompt will appear: To upload content, such as an _authorized_keys_ file for access, use:

```bash
# Listing a shared folder
rsync -av --list-only rsync://{target_ip}/shared_name

# Copying files from a shared folder
rsync -av rsync://{target_ip}:8730/shared_name ./rsyn_shared
```

### analysis: Manual Rsync Usage (command 2)

Upon obtaining a module list, actions depend on whether authentication is needed. Without authentication, listing and copying files from a shared folder to a local directory is achieved through: This process recursively transfers files, preserving their attributes and permissions. With credentials, listing and downloading from a shared folder can be done as follows, where a password prompt will appear: To upload content, such as an _authorized_keys_ file for access, use:

```bash
rsync -av --list-only rsync://username@{target_ip}/shared_name
rsync -av rsync://username@{target_ip}:8730/shared_name ./rsyn_shared
```

### analysis: Manual Rsync Usage (command 3)

Upon obtaining a module list, actions depend on whether authentication is needed. Without authentication, listing and copying files from a shared folder to a local directory is achieved through: This process recursively transfers files, preserving their attributes and permissions. With credentials, listing and downloading from a shared folder can be done as follows, where a password prompt will appear: To upload content, such as an _authorized_keys_ file for access, use:

```bash
rsync -av home_user/.ssh/ rsync://username@{target_ip}/home_user/.ssh
```

### analysis: POST

To locate the rsyncd configuration file, execute: Within this file, a _secrets file_ parameter might point to a file containing usernames and passwords for rsyncd authentication.

```bash
find /etc \( -name rsyncd.conf -o -name rsyncd.secrets \)
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/873-pentesting-rsync.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/873-pentesting-rsync.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
