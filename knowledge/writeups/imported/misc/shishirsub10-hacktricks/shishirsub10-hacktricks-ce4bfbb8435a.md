# Mount Namespace

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4B861C6FB9B4901B`
> Repository: shishirsub10/hacktricks
> Original path: linux-hardening/privilege-escalation/docker-security/namespaces/mount-namespace.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/linux-hardening/privilege-escalation/docker-security/namespaces/mount-namespace.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `networking`
**Platform:** Unknown
**Difficulty:** 

## Description

A mount namespace is a Linux kernel feature that provides isolation of the file system mount points seen by a group of processes. Each mount namespace has its own set of file system mount points, and changes to the mount points in one namespace do not affect other namespaces. This means that processes running in different mount namespaces can have different views of the file system hierarchy. Mount namespaces are particularly useful in containerization, where each container should have its own file system and configuration, isolated from other containers and the host system.

## Concept

A mount namespace is a Linux kernel feature that provides isolation of the file system mount points seen by a group of processes. Each mount namespace has its own set of file system mount points, and changes to the mount points in one namespace do not affect other namespaces. This means that processes running in different mount namespaces can have different views of the file system hierarchy. Mount namespaces are particularly useful in containerization, where each container should have its own file system and configuration, isolated from other containers and the host system.

## Objective

Reproduce the documented solution for Network Namespace and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- CLI
- Find all Mount namespaces
- Enter inside a Mount namespace
- Find all Network namespaces
- Enter inside a Network namespace
- Find all UTS namespaces
- Enter inside an UTS namespace

## Tools

file, docker

## Phases

### analysis: CLI

By mounting a new instance of the /proc filesystem if you use the param --mount-proc, you ensure that the new mount namespace has an accurate and isolated view of the process information specific to that namespace. Error: bash: fork: Cannot allocate memory When unshare is executed without the -f option, an error is encountered due to the way Linux handles new PID (Process ID) namespaces. The key details and the solution are outlined below: 1. Problem Explanation: The Linux kernel allows a proces

```bash
sudo unshare -m [--mount-proc] /bin/bash
```

### analysis: Find all Mount namespaces

{% code overflow="wrap" %}

```bash
sudo find /proc -maxdepth 3 -type l -name mnt -exec readlink {} \; 2>/dev/null | sort -u
# Find the processes with an specific namespace
sudo find /proc -maxdepth 3 -type l -name mnt -exec ls -l  {} \; 2>/dev/null | grep
```

### analysis: Enter inside a Mount namespace

Also, you can only enter in another process namespace if you are root. And you cannot enter in other namespace without a descriptor pointing to it (like /proc/self/ns/mnt). Because new mounts are only accessible within the namespace it's possible that a namespace contains sensitive information that can only be accessible from it.

```bash
nsenter -m TARGET_PID --pid /bin/bash
```

### analysis: CLI

By mounting a new instance of the /proc filesystem if you use the param --mount-proc, you ensure that the new mount namespace has an accurate and isolated view of the process information specific to that namespace. Error: bash: fork: Cannot allocate memory When unshare is executed without the -f option, an error is encountered due to the way Linux handles new PID (Process ID) namespaces. The key details and the solution are outlined below: 1. Problem Explanation: The Linux kernel allows a proces

```bash
sudo unshare -n [--mount-proc] /bin/bash
# Run ifconfig or ip -a
```

### analysis: Find all Network namespaces

{% code overflow="wrap" %}

```bash
sudo find /proc -maxdepth 3 -type l -name net -exec readlink {} \; 2>/dev/null | sort -u | grep "net:"
# Find the processes with an specific namespace
sudo find /proc -maxdepth 3 -type l -name net -exec ls -l  {} \; 2>/dev/null | grep
```

### analysis: Enter inside a Network namespace

Also, you can only enter in another process namespace if you are root. And you cannot enter in other namespace without a descriptor pointing to it (like /proc/self/ns/net).

```bash
nsenter -n TARGET_PID --pid /bin/bash
```

### analysis: CLI

By mounting a new instance of the /proc filesystem if you use the param --mount-proc, you ensure that the new mount namespace has an accurate and isolated view of the process information specific to that namespace. Error: bash: fork: Cannot allocate memory When unshare is executed without the -f option, an error is encountered due to the way Linux handles new PID (Process ID) namespaces. The key details and the solution are outlined below: 1. Problem Explanation: The Linux kernel allows a proces

```bash
sudo unshare -u [--mount-proc] /bin/bash
```

### analysis: Find all UTS namespaces

{% code overflow="wrap" %}

```bash
sudo find /proc -maxdepth 3 -type l -name uts -exec readlink {} \; 2>/dev/null | sort -u
# Find the processes with an specific namespace
sudo find /proc -maxdepth 3 -type l -name uts -exec ls -l  {} \; 2>/dev/null | grep
```

### analysis: Enter inside an UTS namespace

Also, you can only enter in another process namespace if you are root. And you cannot enter in other namespace without a descriptor pointing to it (like /proc/self/ns/uts).

```bash
nsenter -u TARGET_PID --pid /bin/bash
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `linux-hardening/privilege-escalation/docker-security/namespaces/mount-namespace.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/linux-hardening/privilege-escalation/docker-security/namespaces/mount-namespace.md
- Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/linux-hardening/privilege-escalation/docker-security/namespaces/network-namespace.md
- Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/linux-hardening/privilege-escalation/docker-security/namespaces/uts-namespace.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
