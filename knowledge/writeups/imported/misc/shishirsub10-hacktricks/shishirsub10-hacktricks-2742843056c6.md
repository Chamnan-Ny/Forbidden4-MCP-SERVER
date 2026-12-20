# User Namespace

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-39FC3BF2587DF0B9`
> Repository: shishirsub10/hacktricks
> Original path: linux-hardening/privilege-escalation/docker-security/namespaces/user-namespace.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/linux-hardening/privilege-escalation/docker-security/namespaces/user-namespace.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `networking`
**Platform:** Unknown
**Difficulty:** 

## Description

A user namespace is a Linux kernel feature that provides isolation of user and group ID mappings, allowing each user namespace to have its own set of user and group IDs. This isolation enables processes running in different user namespaces to have different privileges and ownership, even if they share the same user and group IDs numerically. User namespaces are particularly useful in containerization, where each container should have its own independent set of user and group IDs, allowing for better security and isolation between containers and the host system.

## Concept

A user namespace is a Linux kernel feature that provides isolation of user and group ID mappings, allowing each user namespace to have its own set of user and group IDs. This isolation enables processes running in different user namespaces to have different privileges and ownership, even if they share the same user and group IDs numerically. User namespaces are particularly useful in containerization, where each container should have its own independent set of user and group IDs, allowing for better security and isolation between containers and the host system.

## Objective

Reproduce the documented solution for User Namespace and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- CLI
- Docker
- &#x20;Check which namespace is your process in
- &#x20;Check which namespace is your process in (command 2)

## Tools

docker

## Phases

### analysis: CLI

By mounting a new instance of the /proc filesystem if you use the param --mount-proc, you ensure that the new mount namespace has an accurate and isolated view of the process information specific to that namespace. Error: bash: fork: Cannot allocate memory When unshare is executed without the -f option, an error is encountered due to the way Linux handles new PID (Process ID) namespaces. The key details and the solution are outlined below: 1. Problem Explanation: The Linux kernel allows a proces

```bash
sudo unshare -U [--mount-proc] /bin/bash
```

### analysis: Docker

To use user namespace, Docker daemon needs to be started with --userns-remap=default(In ubuntu 14.04, this can be done by modifying /etc/default/docker and then executing sudo service docker restart)

```bash
docker run -ti --name ubuntu1 -v /usr:/ubuntu1 ubuntu bash
```

### analysis: &#x20;Check which namespace is your process in

It's possible to check the user map from the docker container with: Or from the host with:

```bash
ls -l /proc/self/ns/user
lrwxrwxrwx 1 root root 0 Apr  4 20:57 /proc/self/ns/user -> 'user:[4026531837]'
```

### analysis: &#x20;Check which namespace is your process in (command 2)

It's possible to check the user map from the docker container with: Or from the host with:

```bash
cat /proc/self/uid_map
         0          0 4294967295  --> Root is root in host
         0     231072      65536  --> Root is 231072 userid in host
```

### analysis: &#x20;Check which namespace is your process in (command 3)

It's possible to check the user map from the docker container with: Or from the host with:

```bash
cat /proc//uid_map
```

### analysis: Find all User namespaces

{% code overflow="wrap" %}

```bash
sudo find /proc -maxdepth 3 -type l -name user -exec readlink {} \; 2>/dev/null | sort -u
# Find the processes with an specific namespace
sudo find /proc -maxdepth 3 -type l -name user -exec ls -l  {} \; 2>/dev/null | grep
```

### analysis: Enter inside a User namespace

Also, you can only enter in another process namespace if you are root. And you cannot enter in other namespace without a descriptor pointing to it (like /proc/self/ns/user).

```bash
nsenter -U TARGET_PID --pid /bin/bash
```

### analysis: Create new User namespace (with mappings)

{% code overflow="wrap" %}

```bash
unshare -U [--map-user=|] [--map-group=|] [--map-root-user] [--map-current-user]
```

### analysis: Create new User namespace (with mappings) (command 2)

{% code overflow="wrap" %}

```bash
# Container
sudo unshare -U /bin/bash
nobody@ip-172-31-28-169:/home/ubuntu$ #Check how the user is nobody

# From the host
ps -ef | grep bash # The user inside the host is still root, not nobody
root       27756   27755  0 21:11 pts/10   00:00:00 /bin/bash
```

### exploitation: Recovering Capabilities

In the case of user namespaces, when a new user namespace is created, the process that enters the namespace is granted a full set of capabilities within that namespace. These capabilities allow the process to perform privileged operations such as mounting filesystems, creating devices, or changing ownership of files, but only within the context of its user namespace. For example, when you have the CAP_SYS_ADMIN capability within a user namespace, you can perform operations that typically require

```bash
# There are the syscalls that are filtered after changing User namespace with:
unshare -UmCpf  bash

Probando: 0x067 . . . Error
Probando: 0x070 . . . Error
Probando: 0x074 . . . Error
Probando: 0x09b . . . Error
Probando: 0x0a3 . . . Error
Probando: 0x0a4 . . . Error
Probando: 0x0a7 . . . Error
Probando: 0x0a8 . . . Error
Probando: 0x0aa . . . Error
Probando: 0x0ab . . . Error
Probando: 0x0af . . . Error
Probando: 0x0b0 . . . Error
Probando: 0x0f6 . . . Error
Probando: 0x12c . . . Error
Probando: 0x130 . . . Error
Probando: 0x139 . . . Error
Probando: 0x140 . . . Error
Probando: 0x141 . . . Error
Probando: 0x143 . . . Error
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `linux-hardening/privilege-escalation/docker-security/namespaces/user-namespace.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/linux-hardening/privilege-escalation/docker-security/namespaces/user-namespace.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
