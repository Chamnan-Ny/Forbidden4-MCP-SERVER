# 2049 - Pentesting NFS Service

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6832E3C27B3AFD57`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/nfs-service-pentesting.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/nfs-service-pentesting.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

If you mount a folder which contains files or folders only accesible by some user (by UID). You can create locally a user with that UID and using that user you will be able to access the file/folder.

## Concept

If you mount a folder which contains files or folders only accesible by some user (by UID). You can create locally a user with that UID and using that user you will be able to access the file/folder.

## Objective

If you mount a folder which contains files or folders only accesible by some user (by UID). You can create locally a user with that UID and using that user you will be able to access the file/folder.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic Information
- Mounting
- Mounting (command 2)
- Mounting (command 3)

## Tools

nmap, file

## Phases

### analysis: **Basic Information**

NFS is a system designed for client/server that enables users to seamlessly access files over a network as though these files were located within a local directory. A notable aspect of this protocol is its lack of built-in authentication or authorization mechanisms. Instead, authorization relies on file system information, with the server tasked with accurately translating client-provided user information into the file system's required authorization format, primarily following UNIX syntax. Auth

**Expected:** 2049/tcp open  nfs     2-3 (RPC #100003

### analysis: Mounting

To know which folder has the server available to mount you an ask it using: Then mount it using: You should specify to use version 2 because it doesn't have any authentication or authorization. Example:

```bash
showmount -e
```

### analysis: Mounting (command 2)

To know which folder has the server available to mount you an ask it using: Then mount it using: You should specify to use version 2 because it doesn't have any authentication or authorization. Example:

```bash
mount -t nfs [-o vers=2] :  -o nolock
```

### analysis: Mounting (command 3)

To know which folder has the server available to mount you an ask it using: Then mount it using: You should specify to use version 2 because it doesn't have any authentication or authorization. Example:

```bash
mkdir /mnt/new_back
mount -t nfs [-o vers=2] {target_ip}:/backup /mnt/new_back -o nolock
```

### analysis: HackTricks Automatic Commands

Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Do you work in a cybersecurity company? Do you want to see your company advertised in HackTricks? or do you want to have access to the latest version of the PEASS or download HackTricks in PDF? Check the SUBSCRIPTION PLANS! Discover The PEASS Family, our collection of exclusive NFTs Get the official PEASS & HackTricks swag Join the 💬 Discord group or the telegram group or follow me on Twitter 🐦@carlospolopm. Share

Documented artifact:
Protocol_Name: NFS    #Protocol Abbreviation if there is one.
Port_Number:  2049     #Comma separated if there is more than one.
Protocol_Description: Network File System         #Protocol Abbreviation Spelled out

Entry_1:
  Name: Notes
  Description: Notes for NFS
  Note: |
    NFS is a system designed for client/server that enables users to seamlessly access files over a network as though these files were located within a local directory. 

    #apt install nfs-common
    showmount {target_ip}      ~or~showmount -e {target_ip}
    should show you available shares (example /home)

    mount -t nfs -o ver=2 {target_ip}:/home /mnt/
    cd /mnt
    nano into /etc/passwd and change the uid (probably 1000 or 1001) to match the owner of the files if you are not able to get in

    https://book.hacktricks.xyz/pentesting/nfs-service-pentesting

Entry_2:
  Name: Nmap
  Description: Nmap with NFS Scripts
  Command: nmap --script=nfs-ls.nse,nfs-showmount.nse,nfs-statfs.nse

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/nfs-service-pentesting.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/nfs-service-pentesting.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
