# calls

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A92C45BF9A88C3DE`
> Repository: aymanbenayad/MCSC2026-CTF
> Original path: rev/calls/solve/README.md
> Source: https://github.com/aymanbenayad/MCSC2026-CTF/blob/5aa8c46c6475c32779b0983423874246b7aa6ff8/rev/calls/solve/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** MCSC 2026 CTF
**Difficulty:** 

## Description

Description: "not the most realistic context ik" The file calls was provided.

## Concept

Description: "not the most realistic context ik" The file calls was provided.

## Objective

Reproduce the documented solution for calls and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup
- Writeup (command 2)

## Tools

python, file, ghidra, radare2, strace

## Phases

### analysis: Writeup

The binary is quite large (22 MB), which makes static analysis with Ghidra or other decompilers difficult; still possible but inefficient. Executing the binary does nothing and exits immediately. Running it under strace reveals the reason: The binary is a eBPF loader. An eBPF program is a secure and efficient program executed in the kernel, and in this case the loader fails because it requires administrator privileges. Extracting the eBPF program is straightforward using bpftool: with sudo bpfto

Documented artifact:
int handle_syscall(struct bpf_raw_tracepoint_args * ctx):
; int handle_syscall(struct bpf_raw_tracepoint_args *ctx)
   0: (bf) r6 = r1
; u64 pid_tgid = bpf_get_current_pid_tgid();
   1: (85) call bpf_get_current_pid_tgid#225616
   2: (bf) r7 = r0
   3: (b7) r1 = 0
; u32 zero = 0;
   4: (63) *(u32 *)(r10 -4) = r1
   5: (bf) r2 = r10
   6: (07) r2 += -4
; u32 *target_pid = bpf_map_lookup_elem(&filter_map, &zero);
   7: (18) r1 = map[id:26]
   9: (07) r1 += 272
  10: (61) r0 = *(u32 *)(r2 +0)
  11: (35) if r0 >= 0x1 goto pc+3
  12: (67) r0 > 32;
  17: (77) r7 >>= 32
; if (!target_pid || *target_pid != pid) {
  18: (61) r1 = *(u32 *)(r0 +0)
; if (!target_pid || *target_pid != pid) {
  19: (5d) if r1 != r7 goto pc+70
; if (ctx->args[1] != TARGET_SYSCALL) {
  20: (79) r1 = *(u64 *)(r6 +8)
; if (ctx->args[1] != TARGET_SYSCALL) {
  21: (55) if r1 != 0x92 goto pc+68
  22: (bf) r2 = r10
  23: (07) r2 += -4
; u32 *idx = bpf_map_lookup_elem(&idx_map, &zero);
  24: (18) r1 =

**Expected:** reveals the reason: The binary is a eBPF loader.

### analysis: Writeup (command 2)

The binary is quite large (22 MB), which makes static analysis with Ghidra or other decompilers difficult; still possible but inefficient. Executing the binary does nothing and exits immediately. Running it under strace reveals the reason: The binary is a eBPF loader. An eBPF program is a secure and efficient program executed in the kernel, and in this case the loader fails because it requires administrator privileges. Extracting the eBPF program is straightforward using bpftool: with sudo bpfto

```python
import sys

data = [
    0x13, 0xb8, 0xbd, 0x6f, 0x8d, 0x45, 0xee, 0x3a, 0xb8, 0xbe, 
    0xc9, 0xbd, 0x20, 0x7d, 0x58, 0xe9, 0x12, 0xfe, 0xc0, 0x6f, 
    0x89, 0x1e, 0x59, 0xe9, 0xfc, 0xfd, 0x60, 0x6f, 0x1c, 0x1d, 
    0xef, 0xe9, 0xfe, 0x9c, 0x9e, 0x78, 0x7d, 0x30, 0x59, 0xdc, 
    0xb7, 0xcb, 0x5e, 0xbb, 0x5a, 0x38, 0x49, 0x10, 0xff, 0xd8, 
    0xcd, 0x87
]

F1 = 0xAA
F2 = 0xFA
prefix = b"INSEC{"

for r1 in range(256):
    for r2 in range(256):
        valid = True
        
        for i in range(len(prefix)):
            val_in = data[i]
            step1 = (val_in + r1) & 0xFF
            step2 = step1 ^ F1
            step3 = (step2 + (r2 * (i + 1))) & 0xFF
            decoded_char = step3 ^ F2
            
            if decoded_char != prefix[i]:
                valid = False
                break
        
        if valid:
            flag = ""
            for i, x in enumerate(data):
                step1 = (x + r1) & 0xFF
                step2 = step1 ^ F1
                step3 = (step2 + (r2 * (i + 1))) & 0xFF
                dec = step3 ^ F2
                flag += chr(dec)
            
            print(f"[+] KEY FOUND: r1=<REDACTED_FLAG>, r2=<REDACTED_FLAG>")
            print(f"[+] FLAG: {flag}")
```

**Expected:** reveals the reason: The binary is a eBPF loader.

## Source

- Repository: `aymanbenayad/MCSC2026-CTF`
- Path: `rev/calls/solve/README.md`
- Commit: `5aa8c46c6475c32779b0983423874246b7aa6ff8`
- URL: https://github.com/aymanbenayad/MCSC2026-CTF/blob/5aa8c46c6475c32779b0983423874246b7aa6ff8/rev/calls/solve/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
