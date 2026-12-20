# macOS Thread Injection via Task port

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2E18CED61B61405C`
> Repository: shishirsub10/hacktricks
> Original path: macos-hardening/macos-security-and-privilege-escalation/macos-proces-abuse/macos-ipc-inter-process-communication/macos-thread-injection-via-task-port.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/macos-hardening/macos-security-and-privilege-escalation/macos-proces-abuse/macos-ipc-inter-process-communication/macos-thread-injection-via-task-port.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @carlospolopm. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos.

## Concept

Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @carlospolopm. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos.

## Objective

Reproduce the documented solution for macOS Thread Injection via Task port and recover the flag.

## Prerequisites

- The objective is to establish shared memory between local and remote tasks, simplifying data transfer and facilitating the calling of functions with multiple arguments. The approach involves leveraging libxpc and its OS_xpc_shmem object type, which is built upon Mach memory entries.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Memory Reading and Writing Using Execute Primitive
- Memory Reading and Writing Using Execute Primitive (command 2)
- Memory Reading and Writing Using Execute Primitive (command 3)
- Identifying Suitable Functions

## Tools

file

## Phases

### analysis: Memory Reading and Writing Using Execute Primitive

The goal is to perform memory reading and writing using specific functions. For reading memory, functions resembling the following structure are used: And for writing to memory, functions similar to this structure are used: These functions correspond to the given assembly instructions:

```c
uint64_t read_func(uint64_t *address) {
    return *address;
}
```

### analysis: Memory Reading and Writing Using Execute Primitive (command 2)

The goal is to perform memory reading and writing using specific functions. For reading memory, functions resembling the following structure are used: And for writing to memory, functions similar to this structure are used: These functions correspond to the given assembly instructions:

```c
void write_func(uint64_t *address, uint64_t value) {
    *address = value;
}
```

### analysis: Memory Reading and Writing Using Execute Primitive (command 3)

The goal is to perform memory reading and writing using specific functions. For reading memory, functions resembling the following structure are used: And for writing to memory, functions similar to this structure are used: These functions correspond to the given assembly instructions:

Documented artifact:
_read_func:
    ldr x0, [x0]
    ret
_write_func:
    str x1, [x0]
    ret

### analysis: Identifying Suitable Functions

A scan of common libraries revealed appropriate candidates for these operations: 1. Reading Memory: The property_getName() function from the Objective-C runtime library is identified as a suitable function for reading memory. The function is outlined below: This function effectively acts like the read_func by returning the first field of objc_property_t. 2. Writing Memory: Finding a pre-built function for writing memory is more challenging. However, the _xpc_int64_set_value() function from libxp

```c
const char *property_getName(objc_property_t prop) {
      return prop->name;
}
```

**Expected:** revealed appropriate candidates for these operations: 1.

### analysis: Identifying Suitable Functions (command 2)

A scan of common libraries revealed appropriate candidates for these operations: 1. Reading Memory: The property_getName() function from the Objective-C runtime library is identified as a suitable function for reading memory. The function is outlined below: This function effectively acts like the read_func by returning the first field of objc_property_t. 2. Writing Memory: Finding a pre-built function for writing memory is more challenging. However, the _xpc_int64_set_value() function from libxp

```c
__xpc_int64_set_value:
    str x1, [x0, #0x18]
    ret
```

**Expected:** revealed appropriate candidates for these operations: 1.

### analysis: Identifying Suitable Functions (command 3)

A scan of common libraries revealed appropriate candidates for these operations: 1. Reading Memory: The property_getName() function from the Objective-C runtime library is identified as a suitable function for reading memory. The function is outlined below: This function effectively acts like the read_func by returning the first field of objc_property_t. 2. Writing Memory: Finding a pre-built function for writing memory is more challenging. However, the _xpc_int64_set_value() function from libxp

```c
_xpc_int64_set_value(address - 0x18, value)
```

**Expected:** revealed appropriate candidates for these operations: 1.

### analysis: Additional Code Snippets

For memory allocation and shared memory object creation: For creating and correcting the shared memory object in the remote process: Remember to handle the details of Mach ports and memory entry names correctly to ensure that the shared memory setup functions properly.

```c
mach_vm_allocate();
xpc_shmem_create();
```

### analysis: Additional Code Snippets (command 2)

For memory allocation and shared memory object creation: For creating and correcting the shared memory object in the remote process: Remember to handle the details of Mach ports and memory entry names correctly to ensure that the shared memory setup functions properly.

```c
malloc(); // for allocating memory remotely
thread_set_special_port(); // for inserting send right
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `macos-hardening/macos-security-and-privilege-escalation/macos-proces-abuse/macos-ipc-inter-process-communication/macos-thread-injection-via-task-port.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/macos-hardening/macos-security-and-privilege-escalation/macos-proces-abuse/macos-ipc-inter-process-communication/macos-thread-injection-via-task-port.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
