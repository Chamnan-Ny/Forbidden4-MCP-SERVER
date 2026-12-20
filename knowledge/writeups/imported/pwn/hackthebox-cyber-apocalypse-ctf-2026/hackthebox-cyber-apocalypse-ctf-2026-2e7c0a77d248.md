# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FDAB16948547A98B`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: pwn/Heavy is the Krown/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/pwn/Heavy%20is%20the%20Krown/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `heap_exploitation`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** 

## Description

Heavy is the Krown ​ 15th May 2026 ​ Prepared By: w3th4nds ​ Challenge Author(s): w3th4nds ​ Difficulty: Insane ​ Classification: Official ​

## Concept

Heavy is the Krown ​ 15th May 2026 ​ Prepared By: w3th4nds ​ Challenge Author(s): w3th4nds ​ Difficulty: Insane ​ Classification: Official ​

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Linux kernel module internals and character device ioctl interfaces.
- Understanding of the Linux slab allocator (kmalloc-512, kzalloc).
- Familiarity with x86-64 IDT structure and the sidt instruction.
- Kernel debugging with QEMU's gdbstub.
- Use-After-Free exploitation in kernel space.
- Arbitrary kernel read/write primitive construction.
- modprobe_path overwrite technique for post-exploitation.

## Tools

gdb, checksec, objdump, strings, file, ghidra, docker

## Phases

### analysis: Core Bugs (deterministic, no race)

Bug 1: Missing refcount increment on BIND Bug 2: Type-blind slot reuse on FORGE

```c
layout->seals[layout->seal_count++] = seal;
/* BUG: missing seal refcount increment */
```

### analysis: Core Bugs (deterministic, no race) (command 2)

Bug 1: Missing refcount increment on BIND Bug 2: Type-blind slot reuse on FORGE

```c
static struct krown_object *krown_alloc(int type)
{
    ...
    for (i = 0; i id = i;
            obj->type = type;
            ...
        }
    }
}
```

### analysis: Object Layout

Total size: 496 bytes → kmalloc-512. The crown_layout embedded in data[]: When a Seal is bound to a Crown, its pointer is stored at crown->data + 0x28 + seal_count*8.

```c
struct krown_object {
    int id;                 /* 0x00 */
    int type;               /* 0x04 */
    u64 cookie;             /* 0x08 */
    void *ptr;              /* 0x10 */
    size_t size;            /* 0x18 */
    void (*callback)(void); /* 0x20 */
    char data[456];         /* 0x28 */
};
```

### analysis: Object Layout (command 2)

Total size: 496 bytes → kmalloc-512. The crown_layout embedded in data[]: When a Seal is bound to a Crown, its pointer is stored at crown->data + 0x28 + seal_count*8.

```c
struct crown_layout {
    char name[32];                  /* 0x00 */
    int seal_count;                 /* 0x20 */
    int pad;                        /* 0x24 */
    struct krown_object *seals[16]; /* 0x28 */
};
```

### analysis: Step 2: Inspect the init script and module

Key observations: kptr_restrict=2: No /proc/kallsyms leaks. /sys/module/krown/sections/ has permissions 000: No module section addresses. The module is loaded from /lib/modules/krown.ko. /dev/krown is created with mode 666. The shell runs as uid 65534 (nobody). flag.txt is at the root with permissions 400.

```bash
cat init
#!/bin/sh
mount -t proc proc /proc
mount -t sysfs sysfs /sys
mount -t tmpfs -o noexec,nodev,nosuid tmpfs /tmp
echo 2 > /proc/sys/kernel/kptr_restrict
mknod /dev/ttyS0 c 4 64
insmod /lib/modules/krown.ko
chmod -R 000 /sys/module/krown/sections/
sleep 1
major=$(grep krown /proc/devices | awk '{print $1}')
mknod /dev/krown c $major 0
chmod 666 /dev/krown
...
exec setsid /bin/cttyhack setuidgid 65534 /bin/sh
```

### exfiltration: Step 3: Extract the kernel module

The module is not stripped, which makes reverse engineering significantly easier.

```bash
file lib/modules/krown.ko
lib/modules/krown.ko: ELF 64-bit LSB relocatable, x86-64, version 1 (SYSV), not stripped
```

### analysis: Step 5: Check kernel mitigations

Since this is a kernel challenge, there is no traditional checksec. Instead, we examine the kernel config and boot parameters: Or extract the config from the kernel: From the QEMU command line in run.sh:

```bash
strings vmlinuz | grep -E "CONFIG_SLAB_FREELIST|CONFIG_KASLR|CONFIG_RANDOMIZE"
CONFIG_SLAB_FREELIST_HARDENED=y
CONFIG_SLAB_FREELIST_RANDOM=y
CONFIG_RANDOMIZE_BASE=y
```

### analysis: Step 5: Check kernel mitigations (command 2)

Since this is a kernel challenge, there is no traditional checksec. Instead, we examine the kernel config and boot parameters: Or extract the config from the kernel: From the QEMU command line in run.sh:

```bash
./scripts/extract-vmlinux vmlinuz > vmlinux_extracted
strings vmlinux_extracted | grep "CONFIG_IKCONFIG_PROC"
# If present, /proc/config.gz exists at runtime
```

### analysis: Step 5: Check kernel mitigations (command 3)

Since this is a kernel challenge, there is no traditional checksec. Instead, we examine the kernel config and boot parameters: Or extract the config from the kernel: From the QEMU command line in run.sh:

```bash
cat run.sh
qemu-system-x86_64 \
  -cpu qemu64,+smep,+smap \
  -kernel ./vmlinuz \
  ...
```

### exfiltration: Step 1: Disassembling the module with objdump

Since the module is not stripped, we have full symbols: Let's find all the ioctl handlers:

```bash
objdump -d -M intel lib/modules/krown.ko > krown.asm
grep -n ":" krown.asm
1234:0000000000000000 :
```

### exfiltration: Step 1: Disassembling the module with objdump (command 2)

Since the module is not stripped, we have full symbols: Let's find all the ioctl handlers:

```bash
grep ":
0000000000000120 :
0000000000000260 :
0000000000000340 :
0000000000000420 :
0000000000000600 :
0000000000000760 :
0000000000000950 :
0000000000000b40 :
0000000000000c80 :
0000000000000e80 :
0000000000000f20 :
0000000000001060 :
```

### analysis: Step 2: Analyzing krown_bind (the missing refcount bug)

Key assembly: There is no kref_get, no atomic increment, nothing. The Seal pointer is stored raw. If the Seal is freed via krown_break, the Crown still has a dangling pointer.

```bash
objdump -d -M intel --start-address=0x420 --stop-address=0x600 lib/modules/krown.ko
```

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `pwn/Heavy is the Krown/README.md`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/pwn/Heavy%20is%20the%20Krown/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
