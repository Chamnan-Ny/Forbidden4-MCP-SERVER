---
id: challenge-euid-ruid-suid-8fe367
name: euid, ruid, suid
description: ruid: The real user ID denotes the user who initiated the process. euid: Known as the effective user ID, it represents the user identity utilized by the system to ascertain process privileges. Generally, euid mirrors ruid, barring instances like a SetUID binary execution, where euid assumes the file owner's identity, thus granting specific operational permissions. suid: This saved user ID is pivotal when a high-privilege process (typically running as root) needs to temporarily relinquish its privileges to perform certain tasks, only to later reclaim its initial elevated status.
category: misc
triggers: [euid ruid suid, general, unknown, euid, ruid, suid]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-f11ff9e977d1
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# euid, ruid, suid

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-f11ff9e977d1.json` (`TECH-9CBA8C84BB47EB8E`)
**Source validation:** `imported`

## When to use

- euid, ruid, suid
- general
- Unknown

## Steps

### 1. Case 1: Using `setuid` with `system`

Objective: Understanding the effect of setuid in combination with system and bash as sh. C Code: Compilation and Permissions: Analysis: ruid and euid start as 99 (nobody) and 1000 (frank) respectively. setuid aligns both to 1000. system executes /bin/bash -c id due to the symlink from sh to bash. bash, without -p, adjusts euid to match ruid, resulting in both being 99 (nobody).

```bash
#define _GNU_SOURCE
#include 
#include 

int main(void) {
    setuid(1000);
    system("id");
    return 0;
}
```

**Expected:** bash-4.2$ $ ./a uid=99(nobody) gid=99(nobody) groups=99(nobody) context=system_u:system_r:unconfined_service_t:s0

### 2. Case 1: Using `setuid` with `system` (command 2)

Objective: Understanding the effect of setuid in combination with system and bash as sh. C Code: Compilation and Permissions: Analysis: ruid and euid start as 99 (nobody) and 1000 (frank) respectively. setuid aligns both to 1000. system executes /bin/bash -c id due to the symlink from sh to bash. bash, without -p, adjusts euid to match ruid, resulting in both being 99 (nobody).

```bash
oxdf@hacky$ gcc a.c -o /mnt/nfsshare/a;
oxdf@hacky$ chmod 4755 /mnt/nfsshare/a
```

**Expected:** bash-4.2$ $ ./a uid=99(nobody) gid=99(nobody) groups=99(nobody) context=system_u:system_r:unconfined_service_t:s0

### 3. Case 2: Using setreuid with system

C Code: Compilation and Permissions: Execution and Result: Analysis: setreuid sets both ruid and euid to 1000. system invokes bash, which maintains the user IDs due to their equality, effectively operating as frank.

```bash
#define _GNU_SOURCE
#include 
#include 

int main(void) {
    setreuid(1000, 1000);
    system("id");
    return 0;
}
```

**Expected:** bash-4.2$ $ ./b uid=1000(frank) gid=99(nobody) groups=99(nobody) context=system_u:system_r:unconfined_service_t:s0

### 4. Case 2: Using setreuid with system (command 2)

C Code: Compilation and Permissions: Execution and Result: Analysis: setreuid sets both ruid and euid to 1000. system invokes bash, which maintains the user IDs due to their equality, effectively operating as frank.

```bash
oxdf@hacky$ gcc b.c -o /mnt/nfsshare/b; chmod 4755 /mnt/nfsshare/b
```

**Expected:** bash-4.2$ $ ./b uid=1000(frank) gid=99(nobody) groups=99(nobody) context=system_u:system_r:unconfined_service_t:s0

### 5. Case 3: Using setuid with execve

Objective: Exploring the interaction between setuid and execve. Execution and Result: Analysis: ruid remains 99, but euid is set to 1000, in line with setuid's effect. C Code Example 2 (Calling Bash): Execution and Result: Analysis: Although euid is set to 1000 by setuid, bash resets euid to ruid (99) due to the absence of -p. C Code Example 3 (Using bash -p): Execution and Result:

```bash
#define _GNU_SOURCE
#include 
#include 

int main(void) {
    setuid(1000);
    execve("/usr/bin/id", NULL, NULL);
    return 0;
}
```

**Expected:** bash-4.2$ $ ./c uid=99(nobody) gid=99(nobody) euid=1000(frank) groups=99(nobody) context=system_u:system_r:unconfined_service_t:s0 ... bash-4.2$ $ ./d bash-4.2$ $ id uid=99(nobody) gid=99(nobody) groups=99(nobody) context=system_u:system_r:unconfined_service_t:s0 ... bash-4.2$ $ ./e bash-4.2$ $ id uid=99(nobody) gid=99(nobody) euid=100

### 6. Case 3: Using setuid with execve (command 2)

Objective: Exploring the interaction between setuid and execve. Execution and Result: Analysis: ruid remains 99, but euid is set to 1000, in line with setuid's effect. C Code Example 2 (Calling Bash): Execution and Result: Analysis: Although euid is set to 1000 by setuid, bash resets euid to ruid (99) due to the absence of -p. C Code Example 3 (Using bash -p): Execution and Result:

```bash
#define _GNU_SOURCE
#include 
#include 

int main(void) {
    setuid(1000);
    execve("/bin/bash", NULL, NULL);
    return 0;
}
```

**Expected:** bash-4.2$ $ ./c uid=99(nobody) gid=99(nobody) euid=1000(frank) groups=99(nobody) context=system_u:system_r:unconfined_service_t:s0 ... bash-4.2$ $ ./d bash-4.2$ $ id uid=99(nobody) gid=99(nobody) groups=99(nobody) context=system_u:system_r:unconfined_service_t:s0 ... bash-4.2$ $ ./e bash-4.2$ $ id uid=99(nobody) gid=99(nobody) euid=100

### 7. Case 3: Using setuid with execve (command 3)

Objective: Exploring the interaction between setuid and execve. Execution and Result: Analysis: ruid remains 99, but euid is set to 1000, in line with setuid's effect. C Code Example 2 (Calling Bash): Execution and Result: Analysis: Although euid is set to 1000 by setuid, bash resets euid to ruid (99) due to the absence of -p. C Code Example 3 (Using bash -p): Execution and Result:

```bash
#define _GNU_SOURCE
#include 
#include 

int main(void) {
    char *const paramList[10] = {"/bin/bash", "-p", NULL};
    setuid(1000);
    execve(paramList[0], paramList, NULL);
    return 0;
}
```

**Expected:** bash-4.2$ $ ./c uid=99(nobody) gid=99(nobody) euid=1000(frank) groups=99(nobody) context=system_u:system_r:unconfined_service_t:s0 ... bash-4.2$ $ ./d bash-4.2$ $ id uid=99(nobody) gid=99(nobody) groups=99(nobody) context=system_u:system_r:unconfined_service_t:s0 ... bash-4.2$ $ ./e bash-4.2$ $ id uid=99(nobody) gid=99(nobody) euid=100

## Placeholders to review

`NULL`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
