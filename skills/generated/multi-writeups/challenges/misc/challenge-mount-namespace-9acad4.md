---
id: challenge-mount-namespace-9acad4
name: Mount Namespace
description: A mount namespace is a Linux kernel feature that provides isolation of the file system mount points seen by a group of processes. Each mount namespace has its own set of file system mount points, and changes to the mount points in one namespace do not affect other namespaces. This means that processes running in different mount namespaces can have different views of the file system hierarchy. Mount namespaces are particularly useful in containerization, where each container should have its own file system and configuration, isolated from other containers and the host system.
category: misc
triggers: [mount namespace, networking, unknown, mount, namespace]
tools: [file, docker]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-ce4bfbb8435a
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Mount Namespace

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-ce4bfbb8435a.json` (`TECH-4B861C6FB9B4901B`)
**Source validation:** `imported`

## When to use

- Mount Namespace
- networking
- Unknown

## Steps

### 1. CLI

By mounting a new instance of the /proc filesystem if you use the param --mount-proc, you ensure that the new mount namespace has an accurate and isolated view of the process information specific to that namespace. Error: bash: fork: Cannot allocate memory When unshare is executed without the -f option, an error is encountered due to the way Linux handles new PID (Process ID) namespaces. The key details and the solution are outlined below: 1. Problem Explanation: The Linux kernel allows a proces

```bash
sudo unshare -m [--mount-proc] /bin/bash
```

### 2. Find all Mount namespaces

{% code overflow="wrap" %}

```bash
sudo find /proc -maxdepth 3 -type l -name mnt -exec readlink {} \; 2>/dev/null | sort -u
# Find the processes with an specific namespace
sudo find /proc -maxdepth 3 -type l -name mnt -exec ls -l  {} \; 2>/dev/null | grep
```

### 3. Enter inside a Mount namespace

Also, you can only enter in another process namespace if you are root. And you cannot enter in other namespace without a descriptor pointing to it (like /proc/self/ns/mnt). Because new mounts are only accessible within the namespace it's possible that a namespace contains sensitive information that can only be accessible from it.

```bash
nsenter -m TARGET_PID --pid /bin/bash
```

### 4. CLI

By mounting a new instance of the /proc filesystem if you use the param --mount-proc, you ensure that the new mount namespace has an accurate and isolated view of the process information specific to that namespace. Error: bash: fork: Cannot allocate memory When unshare is executed without the -f option, an error is encountered due to the way Linux handles new PID (Process ID) namespaces. The key details and the solution are outlined below: 1. Problem Explanation: The Linux kernel allows a proces

```bash
sudo unshare -n [--mount-proc] /bin/bash
# Run ifconfig or ip -a
```

### 5. Find all Network namespaces

{% code overflow="wrap" %}

```bash
sudo find /proc -maxdepth 3 -type l -name net -exec readlink {} \; 2>/dev/null | sort -u | grep "net:"
# Find the processes with an specific namespace
sudo find /proc -maxdepth 3 -type l -name net -exec ls -l  {} \; 2>/dev/null | grep
```

### 6. Enter inside a Network namespace

Also, you can only enter in another process namespace if you are root. And you cannot enter in other namespace without a descriptor pointing to it (like /proc/self/ns/net).

```bash
nsenter -n TARGET_PID --pid /bin/bash
```

### 7. CLI

By mounting a new instance of the /proc filesystem if you use the param --mount-proc, you ensure that the new mount namespace has an accurate and isolated view of the process information specific to that namespace. Error: bash: fork: Cannot allocate memory When unshare is executed without the -f option, an error is encountered due to the way Linux handles new PID (Process ID) namespaces. The key details and the solution are outlined below: 1. Problem Explanation: The Linux kernel allows a proces

```bash
sudo unshare -u [--mount-proc] /bin/bash
```

### 8. Find all UTS namespaces

{% code overflow="wrap" %}

```bash
sudo find /proc -maxdepth 3 -type l -name uts -exec readlink {} \; 2>/dev/null | sort -u
# Find the processes with an specific namespace
sudo find /proc -maxdepth 3 -type l -name uts -exec ls -l  {} \; 2>/dev/null | grep
```

### 9. Enter inside an UTS namespace

Also, you can only enter in another process namespace if you are root. And you cannot enter in other namespace without a descriptor pointing to it (like /proc/self/ns/uts).

```bash
nsenter -u TARGET_PID --pid /bin/bash
```

## Placeholders to review

`TARGET_PID`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
