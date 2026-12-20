# Docker --privileged

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B83B4C22BE44BC92`
> Repository: shishirsub10/hacktricks
> Original path: linux-hardening/privilege-escalation/docker-security/docker-privileged.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/linux-hardening/privilege-escalation/docker-security/docker-privileged.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Unknown
**Difficulty:** 

## Description

When you run a container as privileged these are the protections you are disabling:

## Concept

When you run a container as privileged these are the protections you are disabling:

## Objective

Reproduce the documented solution for Docker --privileged and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Mount /dev
- Mount /dev (command 2)
- Read-only kernel file systems
- Read-only kernel file systems (command 2)

## Tools

file, docker

## Phases

### analysis: Mount /dev

In a privileged container, all the devices can be accessed in /dev/. Therefore you can escape by mounting the disk of the host. {% tabs %} {% tab title="Inside default container" %} {% tab title="Inside Privileged Container" %} {% endtabs %}

```bash
# docker run --rm -it alpine sh
ls /dev
console  fd       mqueue   ptmx     random   stderr   stdout   urandom
core     full     null     pts      shm      stdin    tty      zero
```

### analysis: Mount /dev (command 2)

In a privileged container, all the devices can be accessed in /dev/. Therefore you can escape by mounting the disk of the host. {% tabs %} {% tab title="Inside default container" %} {% tab title="Inside Privileged Container" %} {% endtabs %}

```bash
# docker run --rm --privileged -it alpine sh
ls /dev
cachefiles       mapper           port             shm              tty24            tty44            tty7
console          mem              psaux            stderr           tty25            tty45            tty8
core             mqueue           ptmx             stdin            tty26            tty46            tty9
cpu              nbd0             pts              stdout           tty27            tty47            ttyS0
[...]
```

### analysis: Read-only kernel file systems

Kernel file systems provide a mechanism for a process to modify the behavior of the kernel. However, when it comes to container processes, we want to prevent them from making any changes to the kernel. Therefore, we mount kernel file systems as read-only within the container, ensuring that the container processes cannot modify the kernel. {% tabs %} {% tab title="Inside default container" %} {% tab title="Inside Privileged Container" %} {% endtabs %}

```bash
# docker run --rm -it alpine sh
mount | grep '(ro'
sysfs on /sys type sysfs (ro,nosuid,nodev,noexec,relatime)
cpuset on /sys/fs/cgroup/cpuset type cgroup (ro,nosuid,nodev,noexec,relatime,cpuset)
cpu on /sys/fs/cgroup/cpu type cgroup (ro,nosuid,nodev,noexec,relatime,cpu)
cpuacct on /sys/fs/cgroup/cpuacct type cgroup (ro,nosuid,nodev,noexec,relatime,cpuacct)
```

### analysis: Read-only kernel file systems (command 2)

Kernel file systems provide a mechanism for a process to modify the behavior of the kernel. However, when it comes to container processes, we want to prevent them from making any changes to the kernel. Therefore, we mount kernel file systems as read-only within the container, ensuring that the container processes cannot modify the kernel. {% tabs %} {% tab title="Inside default container" %} {% tab title="Inside Privileged Container" %} {% endtabs %}

```bash
# docker run --rm --privileged -it alpine sh
mount  | grep '(ro'
```

### analysis: Masking over kernel file systems

The /proc file system is selectively writable but for security, certain parts are shielded from write and read access by overlaying them with tmpfs, ensuring container processes can't access sensitive areas. {% hint style="info" %} tmpfs is a file system that stores all the files in virtual memory. tmpfs doesn't create any files on your hard drive. So if you unmount a tmpfs file system, all the files residing in it are lost for ever. {% endhint %} {% tabs %} {% tab title="Inside default containe

```bash
# docker run --rm -it alpine sh
mount  | grep /proc.*tmpfs
tmpfs on /proc/acpi type tmpfs (ro,relatime)
tmpfs on /proc/kcore type tmpfs (rw,nosuid,size=65536k,mode=755)
tmpfs on /proc/keys type tmpfs (rw,nosuid,size=65536k,mode=755)
```

### analysis: Masking over kernel file systems (command 2)

The /proc file system is selectively writable but for security, certain parts are shielded from write and read access by overlaying them with tmpfs, ensuring container processes can't access sensitive areas. {% hint style="info" %} tmpfs is a file system that stores all the files in virtual memory. tmpfs doesn't create any files on your hard drive. So if you unmount a tmpfs file system, all the files residing in it are lost for ever. {% endhint %} {% tabs %} {% tab title="Inside default containe

```bash
# docker run --rm --privileged -it alpine sh
mount  | grep /proc.*tmpfs
```

### analysis: Linux capabilities

Container engines launch the containers with a limited number of capabilities to control what goes on inside of the container by default. Privileged ones have all the capabilities accesible. To learn about capabilities read: {% content-ref url="../linux-capabilities.md" %} linux-capabilities.md {% endcontent-ref %} {% tabs %} {% tab title="Inside default container" %} {% tab title="Inside Privileged Container" %} {% endtabs %} You can manipulate the capabilities available to a container without

```bash
# docker run --rm -it alpine sh
apk add -U libcap; capsh --print
[...]
Current: cap_chown,cap_dac_override,cap_fowner,cap_fsetid,cap_kill,cap_setgid,cap_setuid,cap_setpcap,cap_net_bind_service,cap_net_raw,cap_sys_chroot,cap_mknod,cap_audit_write,cap_setfcap=eip
Bounding set =cap_chown,cap_dac_override,cap_fowner,cap_fsetid,cap_kill,cap_setgid,cap_setuid,cap_setpcap,cap_net_bind_service,cap_net_raw,cap_sys_chroot,cap_mknod,cap_audit_write,cap_setfcap
[...]
```

### analysis: Linux capabilities (command 2)

Container engines launch the containers with a limited number of capabilities to control what goes on inside of the container by default. Privileged ones have all the capabilities accesible. To learn about capabilities read: {% content-ref url="../linux-capabilities.md" %} linux-capabilities.md {% endcontent-ref %} {% tabs %} {% tab title="Inside default container" %} {% tab title="Inside Privileged Container" %} {% endtabs %} You can manipulate the capabilities available to a container without

```bash
# docker run --rm --privileged -it alpine sh
apk add -U libcap; capsh --print
[...]
Current: =eip cap_perfmon,cap_bpf,cap_checkpoint_restore-eip
Bounding set =cap_chown,cap_dac_override,cap_dac_read_search,cap_fowner,cap_fsetid,cap_kill,cap_setgid,cap_setuid,cap_setpcap,cap_linux_immutable,cap_net_bind_service,cap_net_broadcast,cap_net_admin,cap_net_raw,cap_ipc_lock,cap_ipc_owner,cap_sys_module,cap_sys_rawio,cap_sys_chroot,cap_sys_ptrace,cap_sys_pacct,cap_sys_admin,cap_sys_boot,cap_sys_nice,cap_sys_resource,cap_sys_time,cap_sys_tty_config,cap_mknod,cap_lease,cap_audit_write,cap_audit_control,cap_setfcap,cap_mac_override,cap_mac_admin,cap_syslog,cap_wake_alarm,cap_block_suspend,cap_audit_read
[...]
```

### analysis: Seccomp

Seccomp is useful to limit the syscalls a container can call. A default seccomp profile is enabled by default when running docker containers, but in privileged mode it is disabled. Learn more about Seccomp here: {% content-ref url="seccomp.md" %} seccomp.md {% endcontent-ref %} {% tabs %} {% tab title="Inside default container" %} {% tab title="Inside Privileged Container" %} {% endtabs %} Also, note that when Docker (or other CRIs) are used in a Kubernetes cluster, the seccomp filter is disable

```bash
# docker run --rm -it alpine sh
grep Seccomp /proc/1/status
Seccomp:	2
Seccomp_filters:	1
```

### analysis: Seccomp (command 2)

Seccomp is useful to limit the syscalls a container can call. A default seccomp profile is enabled by default when running docker containers, but in privileged mode it is disabled. Learn more about Seccomp here: {% content-ref url="seccomp.md" %} seccomp.md {% endcontent-ref %} {% tabs %} {% tab title="Inside default container" %} {% tab title="Inside Privileged Container" %} {% endtabs %} Also, note that when Docker (or other CRIs) are used in a Kubernetes cluster, the seccomp filter is disable

```bash
# docker run --rm --privileged -it alpine sh
grep Seccomp /proc/1/status
Seccomp:	0
Seccomp_filters:	0
```

### analysis: Seccomp (command 3)

Seccomp is useful to limit the syscalls a container can call. A default seccomp profile is enabled by default when running docker containers, but in privileged mode it is disabled. Learn more about Seccomp here: {% content-ref url="seccomp.md" %} seccomp.md {% endcontent-ref %} {% tabs %} {% tab title="Inside default container" %} {% tab title="Inside Privileged Container" %} {% endtabs %} Also, note that when Docker (or other CRIs) are used in a Kubernetes cluster, the seccomp filter is disable

```bash
# You can manually disable seccomp in docker with
--security-opt seccomp=unconfined
```

### analysis: AppArmor

AppArmor is a kernel enhancement to confine containers to a limited set of resources with per-program profiles. When you run with the --privileged flag, this protection is disabled. {% content-ref url="apparmor.md" %} apparmor.md {% endcontent-ref %}

```bash
# You can manually disable seccomp in docker with
--security-opt apparmor=unconfined
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `linux-hardening/privilege-escalation/docker-security/docker-privileged.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/linux-hardening/privilege-escalation/docker-security/docker-privileged.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
