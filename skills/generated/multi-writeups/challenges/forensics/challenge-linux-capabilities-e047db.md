---
id: challenge-linux-capabilities-e047db
name: Linux Capabilities
description: Linux capabilities divide root privileges into smaller, distinct units, allowing processes to have a subset of privileges. This minimizes the risks by not granting full root privileges unnecessarily.
category: forensics
triggers: [linux capabilities, network_forensics, unknown, linux, capabilities]
tools: [netcat, python, gdb, file, tcpdump, john, openssl, docker]
artifacts: [.conf]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-4e001e4e0f95
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Linux Capabilities

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-4e001e4e0f95.json` (`TECH-8C64B97E6329883B`)
**Source validation:** `imported`

## When to use

- Linux Capabilities
- network_forensics
- Unknown

## Steps

### 1. Capability Sets:

1. Inherited (CapInh): Purpose: Determines the capabilities passed down from the parent process. Functionality: When a new process is created, it inherits the capabilities from its parent in this set. Useful for maintaining certain privileges across process spawns. Restrictions: A process cannot gain capabilities that its parent did not possess. 2. Effective (CapEff): Purpose: Represents the actual capabilities a process is utilizing at any moment. Functionality: It's the set of capabilities che

```python
# Code to demonstrate the interaction of different capability sets might look like this:
# Note: This is pseudo-code for illustrative purposes only.
def manage_capabilities(process):
    if process.has_capability('cap_setpcap'):
        process.add_capability_to_set('CapPrm', 'new_capability')
    process.limit_capabilities('CapBnd')
    process.preserve_capabilities_across_execve('CapAmb')
```

### 2. Processes Capabilities

To see the capabilities for a particular process, use the status file in the /proc directory. As it provides more details, let’s limit it only to the information related to Linux capabilities.\ Note that for all running processes capability information is maintained per thread, for binaries in the file system it’s stored in extended attributes. You can find the capabilities defined in /usr/include/linux/capability.h You can find the capabilities of the current process in cat /proc/self/status or

```bash
cat /proc/1234/status | grep Cap
cat /proc/$$/status | grep Cap #This will print the capabilities of the current process
```

**Expected:** return 5 lines on most systems.

### 3. Processes Capabilities (command 2)

To see the capabilities for a particular process, use the status file in the /proc directory. As it provides more details, let’s limit it only to the information related to Linux capabilities.\ Note that for all running processes capability information is maintained per thread, for binaries in the file system it’s stored in extended attributes. You can find the capabilities defined in /usr/include/linux/capability.h You can find the capabilities of the current process in cat /proc/self/status or

```bash
#These are the typical capabilities of a root owned process (all)
CapInh: 0000000000000000
CapPrm: 0000003fffffffff
CapEff: 0000003fffffffff
CapBnd: 0000003fffffffff
CapAmb: 0000000000000000
```

**Expected:** return 5 lines on most systems.

### 4. Processes Capabilities (command 3)

To see the capabilities for a particular process, use the status file in the /proc directory. As it provides more details, let’s limit it only to the information related to Linux capabilities.\ Note that for all running processes capability information is maintained per thread, for binaries in the file system it’s stored in extended attributes. You can find the capabilities defined in /usr/include/linux/capability.h You can find the capabilities of the current process in cat /proc/self/status or

```bash
capsh --decode=0000003fffffffff
0x0000003fffffffff=cap_chown,cap_dac_override,cap_dac_read_search,cap_fowner,cap_fsetid,cap_kill,cap_setgid,cap_setuid,cap_setpcap,cap_linux_immutable,cap_net_bind_service,cap_net_broadcast,cap_net_admin,cap_net_raw,cap_ipc_lock,cap_ipc_owner,cap_sys_module,cap_sys_rawio,cap_sys_chroot,cap_sys_ptrace,cap_sys_pacct,cap_sys_admin,cap_sys_boot,cap_sys_nice,cap_sys_resource,cap_sys_time,cap_sys_tty_config,cap_mknod,cap_lease,cap_audit_write,cap_audit_control,cap_setfcap,cap_mac_override,cap_mac_admin,cap_syslog,cap_wake_alarm,cap_block_suspend,37
```

**Expected:** return 5 lines on most systems.

### 5. Binaries Capabilities

Binaries can have capabilities that can be used while executing. For example, it's very common to find ping binary with cap_net_raw capability: You can search binaries with capabilities using:

```bash
getcap /usr/bin/ping
/usr/bin/ping = cap_net_raw+ep
```

### 6. Binaries Capabilities (command 2)

Binaries can have capabilities that can be used while executing. For example, it's very common to find ping binary with cap_net_raw capability: You can search binaries with capabilities using:

```bash
getcap -r / 2>/dev/null
```

### 7. Dropping capabilities with capsh

If we drop the CAP\_NET\_RAW capabilities for _ping_, then the ping utility should no longer work. Besides the output of _capsh_ itself, the _tcpdump_ command itself should also raise an error. /bin/bash: /usr/sbin/tcpdump: Operation not permitted The error clearly shows that the ping command is not allowed to open an ICMP socket. Now we know for sure that this works as expected.

```bash
capsh --drop=cap_net_raw --print -- -c "tcpdump"
```

**Expected:** output of _capsh_ itself, the _tcpdump_ command itself should also raise an error.

### 8. Remove Capabilities

You can remove capabilities of a binary with

```bash
setcap -r
```

### 9. User Capabilities

Apparently it's possible to assign capabilities also to users. This probably means that every process executed by the user will be able to use the users capabilities.\ Base on on this, this and this a few files new to be configured to give a user certain capabilities but the one assigning the capabilities to each user will be /etc/security/capability.conf.\ File example:

```bash
# Simple
cap_sys_ptrace               developer
cap_net_raw                  user1

# Multiple capablities
cap_net_admin,cap_net_raw    jrnetadmin
# Identical, but with numeric values
12,13                        jrnetadmin

# Combining names and numerics
cap_sys_admin,22,25          jrsysadmin
```

### 10. Environment Capabilities

Compiling the following program it's possible to spawn a bash shell inside an environment that provides capabilities. {% code title="ambient.c" %} Inside the bash executed by the compiled ambient binary it's possible to observe the new capabilities (a regular user won't have any capability in the "current" section). {% hint style="danger" %} You can only add capabilities that are present in both the permitted and the inheritable sets. {% endhint %}

```bash
/*
 * Test program for the ambient capabilities
 *
 * compile using:
 * gcc -Wl,--no-as-needed -lcap-ng -o ambient ambient.c
 * Set effective, inherited and permitted capabilities to the compiled binary
 * sudo setcap cap_setpcap,cap_net_raw,cap_net_admin,cap_sys_nice+eip ambient
 *
 * To get a shell with additional caps that can be inherited do:
 *
 * ./ambient /bin/bash
 */

#include 
#include 
#include 
#include 
#include 
#include 
#include 

static void set_ambient_cap(int cap) {
  int rc;
  capng_get_caps_process();
  rc = capng_update(CAPNG_ADD, CAPNG_INHERITABLE, cap);
  if (rc) {
    printf("Cannot add inheritable cap\n");
    exit(2);
  }
  capng_apply(CAPNG_SELECT_CAPS);
  /* Note the two 0s at the end. Kernel checks for these */
  if (prctl(PR_CAP_AMBIENT, PR_CAP_AMBIENT_RAISE, cap, 0, 0)) {
    perror("Cannot set cap");
    exit(1);
  }
}
void usage(const char * me) {
  printf("Usage: %s [-c caps] new-program new-args\n", me);
  exit(1);
}
int default_caplist[] = {
  CAP_NET_RAW,
  CAP_NET_ADMIN,
  CAP_SYS_NICE,
  -1
};
int * get_caplist(const char * arg) {
  int i = 1;
  int * list = NULL;
  char * dup = strdup(arg), * tok;
  for (tok = strtok(dup, ","); tok; tok = strtok(NULL, ",")) {
    list = realloc(list, (i + 1) * sizeof(int));
    if (!list) {
      perror("out of memory");
      exit(1);
    }
    list[i - 1] = atoi(tok);
    list[i] = -1;
    i++;
  }
  return list;
}
int main(int argc, char ** argv) {
  int rc, i, gotcaps = 0;
  int * caplist = NULL;
  int index = 1; // argv index for cmd to start
  if (argc < 2)
    usage(argv[0]);
  if (strcmp(argv[1], "-c") == 0) {
    if (argc <= 3) {
      usage(argv[0]);
    }
    caplist = get_caplist(argv[2]);
    index = 3;
  }
  if (!caplist) {
    caplist = (int * ) default_caplist;
  }
  for (i = 0; caplist[i] != -1; i++) {
    printf("adding %d to ambient list\n", caplist[i]);
    set_ambient_cap(caplist[i]);
  }
  printf("Ambient forking shell\n");
  if (execv(argv[index], argv + index))
    perror("Cannot exec");
  return 0;
}
```

### 11. Environment Capabilities (command 2)

Compiling the following program it's possible to spawn a bash shell inside an environment that provides capabilities. {% code title="ambient.c" %} Inside the bash executed by the compiled ambient binary it's possible to observe the new capabilities (a regular user won't have any capability in the "current" section). {% hint style="danger" %} You can only add capabilities that are present in both the permitted and the inheritable sets. {% endhint %}

```bash
gcc -Wl,--no-as-needed -lcap-ng -o ambient ambient.c
sudo setcap cap_setpcap,cap_net_raw,cap_net_admin,cap_sys_nice+eip ambient
./ambient /bin/bash
```

### 12. Environment Capabilities (command 3)

Compiling the following program it's possible to spawn a bash shell inside an environment that provides capabilities. {% code title="ambient.c" %} Inside the bash executed by the compiled ambient binary it's possible to observe the new capabilities (a regular user won't have any capability in the "current" section). {% hint style="danger" %} You can only add capabilities that are present in both the permitted and the inheritable sets. {% endhint %}

```bash
capsh --print
Current: = cap_net_admin,cap_net_raw,cap_sys_nice+eip
```

## Placeholders to review

`CAPNG_ADD`, `CAPNG_INHERITABLE`, `CAPNG_SELECT_CAPS`, `PR_CAP_AMBIENT`, `PR_CAP_AMBIENT_RAISE`, `CAP_NET_RAW`, `CAP_NET_ADMIN`, `CAP_SYS_NICE`, `NULL`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
