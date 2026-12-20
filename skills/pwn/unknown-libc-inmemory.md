---
id: gap-pwn-unknown-libc-inmemory
name: Unknown remote libc base and in-memory symbol resolution
description: Find the remote libc base by page-map binary search and resolve system/_IO symbols from the live ELF dynsym when no libc file is provided.
category: pwn
triggers: [unknown libc, no libc file, main_arena leak, libc version, remote libc, dynsym, in-memory elf]
tools: [python3, readelf, gdb]
artifacts: []
requires: [target]
auto: true
trusted: true
priority: 95
network: true
validation: authored
version: 1.0.0
level: technique
depends_on: [pwn-category-overview, challenge-dom-cloberring-d34ac1]
references: [skill:pwn-category-overview, skill:challenge-dom-cloberring-d34ac1]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Unknown remote libc

## When to use

You have a libc pointer leak (for example unsorted-bin `fd`/`bk`) and an
arbitrary read, but no matching `libc.so.6`, or local offsets fail. Do not guess
`system` offsets.

## Steps

### 1. Build a mapped-page test

Read exactly 4 bytes at a page-aligned address. A mapped page returns 4 bytes;
an unmapped page makes `write()` fault and return no data. In a menu client,
distinguish 4 data bytes plus the trailing newline from only the newline.

### 2. Binary-search the lowest mapped page

```python
hi = leak & ~0xfff
span = 0x400000
while mapped(hi - span):
    span *= 2
lo = hi - span
while lo + 0x1000 < hi:
    mid = ((lo + hi) // 2) & ~0xfff
    if mapped(mid):
        hi = mid
    else:
        lo = mid
base = hi
assert read(base, 4) == b"\x7fELF"
```

If a neighboring library is directly below libc, parse the found ELF; when
`system`/`_IO_wfile_jumps` are missing, scan upward for the next ELF magic.

### 3. Parse the live ELF

Read `e_phoff` (u64 at 0x20), `e_phentsize` (u16 at 0x36), `e_phnum` (u16 at
0x38), then the program headers. Find `PT_DYNAMIC` (type 2), read its entries,
and collect `DT_STRTAB=5`, `DT_SYMTAB=6`, `DT_STRSZ=10`, `DT_SYMENT=11`.
Dynamic pointers may be link-time virtual addresses or already relocated; use
`base+value` when the value is smaller than the base.

### 4. Resolve exported symbols

Read the dynsym in bulk (clamp to the containing PT_LOAD filesz). Each
`Elf64_Sym` is 24 bytes: `st_name` u32 at 0, `st_value` u64 at +8. Match the
NUL-terminated name from strtab and return `base + st_value`. Resolve at least
`system`, `_IO_wfile_jumps`, `_IO_2_1_stdout_`, `_IO_list_all`, `environ`.

### 5. Use the MCP resolver

The ctf-hunter server exposes this as `pwn_libc_resolve(session_id, leak,
read_code)`, where `read_code` defines `read(addr, n)` using the session. It
returns the base, delta, symbols, version string, build id, and segments.

## Expected

An exact libc base and symbol table for the remote build, with no local-libc
guesswork.
