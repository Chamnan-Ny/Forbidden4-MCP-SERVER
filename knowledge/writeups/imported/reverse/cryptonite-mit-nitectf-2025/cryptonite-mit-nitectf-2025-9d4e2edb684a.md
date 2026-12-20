# Empress

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C1A3835619C01818`
> Repository: Cryptonite-MIT/niteCTF-2025
> Original path: rev/empress/solution/README.md
> Source: https://github.com/Cryptonite-MIT/niteCTF-2025/blob/4843a9002bdabb7897a5a3d6ec8e225999dabf55/rev/empress/solution/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** NiteCTF 2025
**Difficulty:** 

## Description

We receive a stripped Linux ELF binary mario — a fully playable Super Mario Bros clone. However, running it immediately crashes: Objective: Understand the DRM protection scheme and craft a valid license file to play the game and reveal the hidden flag.

## Concept

We receive a stripped Linux ELF binary mario — a fully playable Super Mario Bros clone. However, running it immediately crashes: Objective: Understand the DRM protection scheme and craft a valid license file to play the game and reveal the hidden flag.

## Objective

Reproduce the documented solution for Empress and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge Overview
- Tracing the Crash
- Discovering the Encryption Key
- Decrypted License Format

## Tools

python, strings, file, openssl, ghidra, ida, strace

## Phases

### analysis: Challenge Overview

We receive a stripped Linux ELF binary mario — a fully playable Super Mario Bros clone. However, running it immediately crashes: Objective: Understand the DRM protection scheme and craft a valid license file to play the game and reveal the hidden flag.

```bash
file mario
mario: ELF 64-bit LSB executable, x86-64, version 1 (GNU/Linux),
       statically linked, BuildID[sha1]=..., stripped

./mario
Segmentation fault (core dumped)
```

**Expected:** reveal the hidden flag.

### analysis: Tracing the Crash

Using strace to understand what the binary does before crashing: Finding #1: The binary attempts to open .game_license and crashes when it doesn't exist. Let's try creating an empty file: Still crashes. The file format matters.

```bash
touch .game_license
./mario
Segmentation fault (core dumped)
```

### recon: Discovering the Encryption Key

The XOR key and HMAC key are the same. We find it by locating the string reference in the decryption loop: Or in the decompiled code, the key is loaded from .rodata at a specific offset and used in both the XOR loop and HMAC call.

```bash
strings mario | grep "@"
ihatevms@2025
```

### exploitation: Decrypted License Format

After XOR decryption, the license is a newline-separated text: The SECURE_CONSTANTS field contains comma-separated integers that control the DRM and game behavior.

Documented artifact:
LICENSE_KEY=XXXX-XXXX-XXXX-XXXX
HARDWARE_FP=
ISSUE_DATE=1702500000
EXPIRY_DATE=9999999999
IS_PERPETUAL=1
IS_ACTIVATED=1
MAX_ACTIVATIONS=1
CURRENT_ACTIVATIONS=1
SECURE_CONSTANTS=val0,val1,val2,...,valN

### analysis: sub_6C1C8 — Fingerprint Collection

The binary collects extensive hardware information to create a machine-unique fingerprint:

```c
unsigned __int64 __fastcall sub_6C1C8(__int64 fp_obj) {
    char buffer[4096];
    FILE *f;
    struct utsname uts;
    struct sysinfo si;
    struct ifaddrs *ifap, *ifa;

    // 1. CPU Information from /proc/cpuinfo
    f = fopen("/proc/cpuinfo", "r");
    while (fgets(buffer, sizeof(buffer), f)) {
        if (strstr(buffer, "model name")) {
            // Extract CPU model
            append_to_fingerprint(fp_obj, parse_value(buffer));
        }
        if (strstr(buffer, "cpu cores")) {
            append_to_fingerprint(fp_obj, parse_value(buffer));
        }
    }
    fclose(f);

    // 2. System memory
    sysinfo(&si);
    sprintf(buffer, "%lu", si.totalram);
    append_to_fingerprint(fp_obj, buffer);

    // 3. Kernel information
    uname(&uts);
    append_to_fingerprint(fp_obj, uts.machine);

    // 4. Network interfaces (MAC addresses)
    getifaddrs(&ifap);
    for (ifa = ifap; ifa; ifa = ifa->ifa_next) {
        if (ifa->ifa_addr && ifa->ifa_addr->sa_family == AF_PACKET) {
            // Extract MAC address
            struct sockaddr_ll *s = (struct sockaddr_ll*)ifa->ifa_addr;
            format_mac(buffer, s->sll_addr);
            append_to_fingerprint(fp_obj, buffer);
        }
    }
    freeifaddrs(ifap);

    // 5. Disk serial numbers
    // Reads from /sys/block/*/device/serial or uses hdparm
    collect_disk_serials(fp_obj);

    // Final fingerprint is concatenated string of all values
}
```

### analysis: sub_6D392 — djb2 Hash Function

The fingerprint string is hashed using the classic djb2 algorithm: Key constant: The initial value 5381 is a well-known djb2 signature, making this algorithm easy to identify during reverse engineering.

```c
uint32_t __fastcall sub_6D392(__int64 fingerprint_str) {
    uint32_t hash = 5381;
    char *str = (char*)fingerprint_str;
    char c;

    while ((c = *str++) != 0) {
        hash = ((hash << 5) + hash) + (uint32_t)c;
        // Equivalent to: hash = hash * 33 + c
    }

    return hash;
}
```

### analysis: sub_6D530 — Setting Up Entanglement

The first 7 values in SECURE_CONSTANTS are hardware-entangled values:

```c
void __fastcall sub_6D530(__int64 license_data) {
    uint32_t hw_hash = sub_6D392(current_fingerprint);  // djb2 hash
    int entangled_sum = 0;
    int delta;

    // XOR each constant with a portion of the hardware hash
    for (int i = 0; i > (i * 3)) & 0xFF;
        int entangled_val = license_constants[i] ^ hw_component;
        entangled_sum += entangled_val;
    }

    // Store the divisor (used later for crash/no-crash)
    g_entangled_divisor = entangled_sum + 1;

    // Compute pointer offset
    const int MAGIC_SUM = 33;  // Expected: 10+5+6+6+2+3+1 = 33
    delta = entangled_sum - MAGIC_SUM;

    // Pointer arithmetic for crash
    uintptr_t valid_addr = (uintptr_t)&g_entangled_target;
    uintptr_t computed_addr = valid_addr + (uintptr_t)(delta * 0x1000);
    g_entangled_write_ptr = (volatile int*)computed_addr;
}
```

### analysis: sub_6D5C6 — The Entangled Operation

This function is called during game initialization and will crash on wrong hardware:

```c
int __fastcall sub_6D5C6() {
    volatile int result;

    // Division - crashes if g_entangled_divisor is 0
    // (happens when entangled_sum = -1, which is unlikely but possible)
    result = 1000000 / g_entangled_divisor;

    // Memory write - crashes if pointer is invalid
    // On wrong hardware: delta != 0, so pointer = valid_addr + garbage
    // This points into unmapped memory, causing SIGSEGV
    *g_entangled_write_ptr = 0xDEAD;

    return result;
}
```

### analysis: Why This is Unpatchable

Traditional DRM: Entanglement DRM: You cannot patch out arithmetic. The crash is inherent in the mathematics.

```c
if (!license_valid) {
    exit(1);  // Can be NOPed out
}
```

### analysis: Why This is Unpatchable (command 2)

Traditional DRM: Entanglement DRM: You cannot patch out arithmetic. The crash is inherent in the mathematics.

```c
// No conditional branches!
divisor = entangled_sum + 1;
result = 1000000 / divisor;  // Arithmetic, not a branch
*computed_ptr = 0xDEAD;       // Pointer math, not a branch
```

### analysis: sub_74236 — Movement Physics

On wrong hardware, de-entanglement produces garbage values: maxMoveSpeed could be 0 (can't move) or 255 (flies off screen) gravityMultiplier could be 50.0 (instant fall) or 0.01 (floats forever) Even if you somehow bypass the crash, the game is unplayable.

```c
MovementPhysics __fastcall sub_74236(float *player, __int64 license_data) {
    MovementPhysics physics;
    uint32_t hw_hash = sub_6D392(current_fingerprint);

    // Constants at indices [17-22] are physics values
    // They're stored XOR'd with hw_hash components

    int raw_maxMove = license_constants[17] ^
                      ((hw_hash >> ((0 + 7) % 32)) & 0xFF);
    int raw_jumpSpeed = license_constants[18] ^
                        ((hw_hash >> ((1 + 7) % 32)) & 0xFF);
    int raw_gravity = license_constants[19] ^
                      ((hw_hash >> ((2 + 7) % 32)) & 0xFF);
    int raw_decayFast = license_constants[20] ^
                        ((hw_hash >> ((3 + 7) % 32)) & 0xFF);
    int raw_decaySlow = license_constants[21] ^
                        ((hw_hash >> ((4 + 7) % 32)) & 0xFF);
    int raw_minJump = license_constants[22] ^
                      ((hw_hash >> ((5 + 7) % 32)) & 0xFF);

    // Convert to floats
    physics.maxMoveSpeed = raw_maxMove;                    // Expected: 4
    physics.startJumpSpeed = raw_jumpSpeed / 100.0f;       // Expected: 10.0
    physics.gravityMultiplier = raw_gravity / 100.0f;      // Expected: 1.05
    physics.jumpDecayFast = raw_decayFast / 1000.0f;       // Expected: 0.850
    physics.jumpDecaySlow = raw_decaySlow / 1000.0f;       // Expected: 0.950
    physics.minJumpSpeed = raw_minJump / 100.0f;           // Expected: 2.5

    // Sanity check for valid ranges
    if (physics.maxMoveSpeed >= 1 && physics.maxMoveSpeed = 5.0f && physics.startJumpSpeed <= 20.0f) {
        physics.isValid = true;
    } else {
        physics.isValid = false;  // Broken physics
    }

    return physics;
}
```

### analysis: Rolling Opcode Encryption

The VM opcodes are XOR-encrypted with a rolling key: This makes static analysis harder — you can't just look up opcode values without simulating the key evolution.

Documented artifact:
Initial key: 0xAA
Instruction 1: real_op = (encrypted_op ^ 0xAA) % 120; key += encrypted_op
Instruction 2: real_op = (encrypted_op ^ new_key) % 120; key += encrypted_op
...

## Source

- Repository: `Cryptonite-MIT/niteCTF-2025`
- Path: `rev/empress/solution/README.md`
- Commit: `4843a9002bdabb7897a5a3d6ec8e225999dabf55`
- URL: https://github.com/Cryptonite-MIT/niteCTF-2025/blob/4843a9002bdabb7897a5a3d6ec8e225999dabf55/rev/empress/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
