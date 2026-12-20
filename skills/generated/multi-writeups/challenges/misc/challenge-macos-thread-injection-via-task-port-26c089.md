---
id: challenge-macos-thread-injection-via-task-port-26c089
name: macOS Thread Injection via Task port
description: Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @carlospolopm. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos.
category: misc
triggers: [macos thread injection via task port, general, unknown, macos, thread, injection, task, port]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-4067fccca107
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# macOS Thread Injection via Task port

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-4067fccca107.json` (`TECH-2E18CED61B61405C`)
**Source validation:** `imported`

## When to use

- macOS Thread Injection via Task port
- general
- Unknown

## Steps

### 1. Memory Reading and Writing Using Execute Primitive

The goal is to perform memory reading and writing using specific functions. For reading memory, functions resembling the following structure are used: And for writing to memory, functions similar to this structure are used: These functions correspond to the given assembly instructions:

```bash
uint64_t read_func(uint64_t *address) {
    return *address;
}
```

### 2. Memory Reading and Writing Using Execute Primitive (command 2)

The goal is to perform memory reading and writing using specific functions. For reading memory, functions resembling the following structure are used: And for writing to memory, functions similar to this structure are used: These functions correspond to the given assembly instructions:

```bash
void write_func(uint64_t *address, uint64_t value) {
    *address = value;
}
```

### 3. Memory Reading and Writing Using Execute Primitive (command 3)

The goal is to perform memory reading and writing using specific functions. For reading memory, functions resembling the following structure are used: And for writing to memory, functions similar to this structure are used: These functions correspond to the given assembly instructions: Documented artifact: _read_func: ldr x0, [x0] ret _write_func: str x1, [x0] ret

### 4. Identifying Suitable Functions

A scan of common libraries revealed appropriate candidates for these operations: 1. Reading Memory: The property_getName() function from the Objective-C runtime library is identified as a suitable function for reading memory. The function is outlined below: This function effectively acts like the read_func by returning the first field of objc_property_t. 2. Writing Memory: Finding a pre-built function for writing memory is more challenging. However, the _xpc_int64_set_value() function from libxp

```bash
const char *property_getName(objc_property_t prop) {
      return prop->name;
}
```

**Expected:** revealed appropriate candidates for these operations: 1.

### 5. Identifying Suitable Functions (command 2)

A scan of common libraries revealed appropriate candidates for these operations: 1. Reading Memory: The property_getName() function from the Objective-C runtime library is identified as a suitable function for reading memory. The function is outlined below: This function effectively acts like the read_func by returning the first field of objc_property_t. 2. Writing Memory: Finding a pre-built function for writing memory is more challenging. However, the _xpc_int64_set_value() function from libxp

```bash
__xpc_int64_set_value:
    str x1, [x0, #0x18]
    ret
```

**Expected:** revealed appropriate candidates for these operations: 1.

### 6. Identifying Suitable Functions (command 3)

A scan of common libraries revealed appropriate candidates for these operations: 1. Reading Memory: The property_getName() function from the Objective-C runtime library is identified as a suitable function for reading memory. The function is outlined below: This function effectively acts like the read_func by returning the first field of objc_property_t. 2. Writing Memory: Finding a pre-built function for writing memory is more challenging. However, the _xpc_int64_set_value() function from libxp

```bash
_xpc_int64_set_value(address - 0x18, value)
```

**Expected:** revealed appropriate candidates for these operations: 1.

### 7. Additional Code Snippets

For memory allocation and shared memory object creation: For creating and correcting the shared memory object in the remote process: Remember to handle the details of Mach ports and memory entry names correctly to ensure that the shared memory setup functions properly.

```bash
mach_vm_allocate();
xpc_shmem_create();
```

### 8. Additional Code Snippets (command 2)

For memory allocation and shared memory object creation: For creating and correcting the shared memory object in the remote process: Remember to handle the details of Mach ports and memory entry names correctly to ensure that the shared memory setup functions properly.

```bash
malloc(); // for allocating memory remotely
thread_set_special_port(); // for inserting send right
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
