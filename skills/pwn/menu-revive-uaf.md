---
id: gap-pwn-menu-revive-uaf
name: Menu revive-after-free UAF and struct overlap
description: Detect free-without-null plus a revive command, reclaim the freed chunk as a new object struct, and turn the stale object into arbitrary read/write.
category: pwn
triggers: [recede, revive, reverse, dry, free without null, use after free, uaf, menu heap, gauge]
tools: [checksec, readelf, objdump, rizin, gdb, python3]
artifacts: []
requires: [attachment]
auto: true
trusted: true
priority: 94
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [pwn-category-overview, challenge-json-net-deserialization-7860f0]
references: [skill:pwn-category-overview, skill:challenge-json-net-deserialization-7860f0]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Menu revive-after-free UAF

## When to use

The menu has a free/delete/recede verb and a separate revive/reverse/restore
verb. The object struct keeps a live/dry bit, a length, a data pointer, and an
id/stamp. The free path calls `free(data)` but does not null the pointer; the
revive path only flips the live bit. Survey/edit then dereferences the stale
pointer.

## Steps

### 1. Map the object and the menu handlers

```bash
checksec --file="{attachment}" 2>/dev/null || true
strings -a "{attachment}" | grep -aiE 'free|delete|edit|show|revive|reverse|recede|dry|length|stamp' | head -80
objdump -d -M intel "{attachment}" 2>/dev/null | grep -B8 -A12 -E 'free@plt|malloc@plt' | head -200
```

Look for `mov rdi, [reg+0x10]; call free` followed by a later use of
`[reg+0x10]` without a zero store. The `pwn_triage` MCP tool reports these
free contexts and UAF hints automatically.

### 2. Match the size classes

If the object struct is `malloc(0x20)` (0x30 chunk), create the victim with a
data request of `0x21..0x28` bytes so the data chunk is also 0x30. After the
free, the next `malloc(0x20)` struct allocation reuses the freed data chunk.

### 3. Free, revive, reclaim

Free the victim, invoke the revive command with no intervening allocation, then
create a new object. The stale object's amend path now writes into the new
object's struct:

```python
payload = p64(1) + p64(0x1000) + p64(target) + p64(new_stamp)
amend(stale_stamp, payload)   # state=1, len=large, data=target, stamp=new
```

The new object now gives arbitrary read/write. Re-issue the stale amend to
change its data pointer and length.

### 4. Leak libc if needed

Free a chunk larger than 0x410 (for example 0x420 request -> 0x430 chunk) so it
lands in the unsorted bin. If it merges with top, free a small chunk first
(lazy-tcache glibc places the tcache struct after the large chunk) or allocate
a guard chunk after it. Read fd/bk for a main_arena pointer.

### 5. Escalate

Use the arbitrary write for FSOP (see the house-of-apple-2 skill), a return
address overwrite, or a libc function pointer target. Verify the primitive
first by reading an ELF header at a known mapped address.

## Expected

A freed data chunk reused as an object struct, a forged object with arbitrary
read/write, and a libc leak or direct FSOP path to a shell.
