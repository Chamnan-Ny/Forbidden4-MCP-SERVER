# chall.bpf

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-514BEFB363FC9B1B`
> Repository: aymanbenayad/MCSC2026-CTF
> Original path: rev/calls/chall.bpf.c
> Source: https://github.com/aymanbenayad/MCSC2026-CTF/blob/5aa8c46c6475c32779b0983423874246b7aa6ff8/rev/calls/chall.bpf.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** MCSC 2026 CTF
**Difficulty:** 

## Description

include "vmlinux.h" include  include  define TARGET_SYSCALL 146 define NUM_INPUTS 52

## Concept

include "vmlinux.h" include  include  define TARGET_SYSCALL 146 define NUM_INPUTS 52

## Objective

Use the documented chall.bpf script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- chall.bpf
- reverse_engineering

## Tools

file, radare2

## Phases

### analysis: Review the documented script

include "vmlinux.h" include  include  define TARGET_SYSCALL 146 define NUM_INPUTS 52

**Expected:** The script's inputs and assumptions match the target.

### exploitation: chall.bpf

Run the documented chall.bpf script with challenge-specific values.

```c
#include "vmlinux.h"
#include 
#include 

//bpftool btf dump file /sys/kernel/btf/vmlinux format c > vmlinux.h
//clang -g -O2 -target bpf -c chall.bpf.c -o chall.bpf.o
//bpftool gen skeleton chall.bpf.o > chall.skel.h

#define TARGET_SYSCALL 146
#define NUM_INPUTS 52

struct {
    __uint(type, BPF_MAP_TYPE_ARRAY);
    __uint(max_entries, 1);
    __type(key, u32);
    __type(value, u32);
} filter_map SEC(".maps");

struct {
    __uint(type, BPF_MAP_TYPE_ARRAY);
    __uint(max_entries, 1);
    __type(key, u32);
    __type(value, u32);
} idx_map SEC(".maps");

struct {
    __uint(type, BPF_MAP_TYPE_ARRAY);
    __uint(max_entries, 1);
    __type(key, u32);
    __type(value, u16);
} fixed_key_map SEC(".maps");

struct {
    __uint(type, BPF_MAP_TYPE_ARRAY);
    __uint(max_entries, NUM_INPUTS);
    __type(key, u32);
    __type(value, u8);
} comm_channel SEC(".maps");

SEC("raw_tracepoint/sys_enter")
int handle_syscall(struct bpf_raw_tracepoint_args *ctx)
{
    u64 pid_tgid = bpf_get_current_pid_tgid();
    u32 pid = pid_tgid >> 32;
    u32 zero = 0;

    u32 *target_pid = bpf_map_lookup_elem(&filter_map, &zero);
    if (!target_pid || *target_pid != pid) {
        return 0;
    }

    if (ctx->args[1] != TARGET_SYSCALL) {
        return 0;
    }

    u32 *idx = bpf_map_lookup_elem(&idx_map, &zero);
    if (!idx) return 0;
    
    u32 i = *idx;
    if (i >= NUM_INPUTS) return 0;

    u16 *fixed_key_ptr = bpf_map_lookup_elem(&fixed_key_map, &zero);
    if (!fixed_key_ptr) return 0;
    u16 fixed_key = *fixed_key_ptr;

    struct pt_regs *regs = (struct pt_regs *)ctx->args[0];
    u64 arg_rdi = 0;
    
    bpf_probe_read_kernel(&arg_rdi, sizeof(arg_rdi), &regs->di);

    u32 rand_key_32 = bpf_get_prandom_u32();
    u8 r1 = (u8)(rand_key_32 & 0xFF);
    u8 r2 = (u8)((rand_key_32 >> 8) & 0xFF);
    
    u8 f1 = (u8)(fixed_key & 0xFF);
    u8 f2 = (u8)((fixed_key >> 8) & 0xFF);

    u8 val_in = (u8)arg_rdi;
    
    u8 processed_val = (((val_in + r1) ^ f1) + (r2 * (i + 1))) ^ f2;

    bpf_map_update_elem(&comm_channel, &i, &processed_val, BPF_ANY);

    i++;
    bpf_map_update_elem(&idx_map, &zero, &i, BPF_ANY);

    return 0;
}

char LICENSE[] SEC("license") = "GPL";
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `aymanbenayad/MCSC2026-CTF`
- Path: `rev/calls/chall.bpf.c`
- Commit: `5aa8c46c6475c32779b0983423874246b7aa6ff8`
- URL: https://github.com/aymanbenayad/MCSC2026-CTF/blob/5aa8c46c6475c32779b0983423874246b7aa6ff8/rev/calls/chall.bpf.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
