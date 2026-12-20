---
id: challenge-network-services-2-8a3bd9
name: Network Services 2
description: What is NFS? NFS stands for "Network File System" and allows a system to share directories and files with others over a network. By using NFS, users and programs can access files on remote systems almost as if they were local files. It does this by mounting all, or a portion of a file system on a server. The portion of the file system that is mounted can be accessed by clients with whatever privileges are assigned to each file. How does NFS work? Computer network - Vector stencils library | Computers ... We don't need to understand the technical exchange in too much detail to be able to exploi
category: crypto
triggers: [network services 2, hash_cracking, unknown, network, services]
tools: [nmap, file, john, hydra]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-b8dcf0f68828
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Network Services 2

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-b8dcf0f68828.json` (`TECH-1BC8BD39C5FA775D`)
**Source validation:** `imported`

## When to use

- Network Services 2
- hash_cracking
- Unknown

## Steps

### 1. Enumerating NFS

Let's Get Started Before we begin, make sure to deploy the room and give it some time to boot. Please be aware - this can take up to five minutes so be patient! What is Enumeration? Enumeration is defined as "a process which establishes an active connection to the target hosts to discover potential attack vectors in the system, and the same can be used for further exploitation of the system." - Infosec Institute. It is a critical phase when considering how to enumerate and exploit a remote machi

```bash
ls -al /tmp/mount
```

**Expected:** showmount -e {target_ip} ... mkdir /tmp/mount ... sudo mount -t nfs {target_ip}:home /tmp/mount/ -nolock ... Good! We've now got a good amount of information on the target system to move onto the next stage. Let's search for the module "smtp_enum", what's it's full module name? *auxiliary/scanner/smtp/smtp_enum * ... Okay! Now that's finished, what username is returned? *administrator* ### Exploiting SMTP What do we know? Okay, at the end of our Enumeration section we have a few vital pieces of 

### 2. Enumerating NFS (command 2)

Let's Get Started Before we begin, make sure to deploy the room and give it some time to boot. Please be aware - this can take up to five minutes so be patient! What is Enumeration? Enumeration is defined as "a process which establishes an active connection to the target hosts to discover potential attack vectors in the system, and the same can be used for further exploitation of the system." - Infosec Institute. It is a critical phase when considering how to enumerate and exploit a remote machi Documented artifact: Have a look inside this directory, look at the files. Looks like we're inside a user's home directory... *No answer needed* Interesting! Let's do a bit of research now, have a look through the folders. Which of these folders could contain keys that would give us remote access to the server? *.ssh* Which of these keys is most useful to us? *id_rsa* Copy this file to a different location your local machine, and change the permissions to "600" using "chmod 600 [file]". Assumin

**Expected:** showmount -e {target_ip} ... mkdir /tmp/mount ... sudo mount -t nfs {target_ip}:home /tmp/mount/ -nolock ... Good! We've now got a good amount of information on the target system to move onto the next stage. Let's search for the module "smtp_enum", what's it's full module name? *auxiliary/scanner/smtp/smtp_enum * ... Okay! Now that's finished, what username is returned? *administrator* ### Exploiting SMTP What do we know? Okay, at the end of our Enumeration section we have a few vital pieces of 

### 3. Enumerating NFS (command 3)

Let's Get Started Before we begin, make sure to deploy the room and give it some time to boot. Please be aware - this can take up to five minutes so be patient! What is Enumeration? Enumeration is defined as "a process which establishes an active connection to the target hosts to discover potential attack vectors in the system, and the same can be used for further exploitation of the system." - Infosec Institute. It is a critical phase when considering how to enumerate and exploit a remote machi Documented artifact: ### Exploiting NFS We're done, right? Not quite, if you have a low privilege shell on any machine and you found that a machine has an NFS share you might be able to use that to escalate privileges, depending on how it is configured. What is root_squash? By default, on NFS shares- Root Squashing is enabled, and prevents anyone connecting to the NFS share from having root access to the NFS volume. Remote root users are assigned a user “nfsnobody” when connected, which has the

**Expected:** showmount -e {target_ip} ... mkdir /tmp/mount ... sudo mount -t nfs {target_ip}:home /tmp/mount/ -nolock ... Good! We've now got a good amount of information on the target system to move onto the next stage. Let's search for the module "smtp_enum", what's it's full module name? *auxiliary/scanner/smtp/smtp_enum * ... Okay! Now that's finished, what username is returned? *administrator* ### Exploiting SMTP What do we know? Okay, at the end of our Enumeration section we have a few vital pieces of 

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
