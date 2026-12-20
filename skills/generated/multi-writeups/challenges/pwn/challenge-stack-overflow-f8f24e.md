---
id: challenge-stack-overflow-f8f24e
name: Stack Overflow
description: A stack overflow is a vulnerability that occurs when a program writes more data to the stack than it is allocated to hold. This excess data will overwrite adjacent memory space, leading to the corruption of valid data, control flow disruption, and potentially the execution of malicious code. This issue often arises due to the use of unsafe functions that do not perform bounds checking on input. The main problem of this overwrite is that the saved instruction pointer (EIP/RIP) and the saved base pointer (EBP/RBP) to return to the previous function are stored on the stack. Therefore, an attacker
category: pwn
triggers: [stack overflow, buffer_overflow, unknown, stack, overflow]
tools: [python, pwntools, gdb]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-fbdd796f9c9e
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Stack Overflow

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-fbdd796f9c9e.json` (`TECH-D79CCE7AC76A821E`)
**Source validation:** `imported`

## When to use

- Stack Overflow
- buffer_overflow
- Unknown

## Steps

### 1. What is a Stack Overflow

A stack overflow is a vulnerability that occurs when a program writes more data to the stack than it is allocated to hold. This excess data will overwrite adjacent memory space, leading to the corruption of valid data, control flow disruption, and potentially the execution of malicious code. This issue often arises due to the use of unsafe functions that do not perform bounds checking on input. The main problem of this overwrite is that the saved instruction pointer (EIP/RIP) and the saved base

```bash
void vulnerable() {
    char buffer[128];
    printf("Enter some text: ");
    gets(buffer); // This is where the vulnerability lies
    printf("You entered: %s\n", buffer);
}
```

**Expected:** return to the previous function are stored on the stack.

### 2. Finding Stack Overflows offsets

The most common way to find stack overflows is to give a very big input of As (e.g. python3 -c 'print("A"*1000)') and expect a Segmentation Fault indicating that the address 0x41414141 was tried to be accessed. Moreover, once you found that there is Stack Overflow vulnerability you will need to find the offset until it's possible to overwrite the return address, for this it's usually used a De Bruijn sequence. Which for a given alphabet of size _k_ and subsequences of length _n_ is a cyclic sequ

```python
from pwn import *

# Generate a De Bruijn sequence of length 1000 with an alphabet size of 256 (byte values)
pattern = cyclic(1000)

# This is an example value that you'd have found in the EIP/IP register upon crash
eip_value = p32(0x6161616c)
offset = cyclic_find(eip_value)  # Finds the offset of the sequence in the De Bruijn pattern
print(f"The offset is: {offset}")
```

**Expected:** return address, for this it's usually used a De Bruijn sequence.

### 3. Finding Stack Overflows offsets (command 2)

The most common way to find stack overflows is to give a very big input of As (e.g. python3 -c 'print("A"*1000)') and expect a Segmentation Fault indicating that the address 0x41414141 was tried to be accessed. Moreover, once you found that there is Stack Overflow vulnerability you will need to find the offset until it's possible to overwrite the return address, for this it's usually used a De Bruijn sequence. Which for a given alphabet of size _k_ and subsequences of length _n_ is a cyclic sequ

```bash
#Patterns
pattern create 200 #Generate length 200 pattern
pattern search "avaaawaa" #Search for the offset of that substring
pattern search $rsp #Search the offset given the content of $rsp
```

**Expected:** return address, for this it's usually used a De Bruijn sequence.

## Placeholders to review

`EIP`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
