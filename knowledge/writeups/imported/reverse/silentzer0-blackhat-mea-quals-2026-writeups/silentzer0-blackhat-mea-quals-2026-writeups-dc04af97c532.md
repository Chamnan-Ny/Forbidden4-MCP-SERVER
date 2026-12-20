# extended-license

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-975241C5081565E1`
> Repository: silentzer0/BlackHat-MEA-Quals-2026-Writeups
> Original path: reversing/extended-license/README.md
> Source: https://github.com/silentzer0/BlackHat-MEA-Quals-2026-Writeups/blob/5d4a24c41fa92d292ebdf54de5c030b1b0e54f78/reversing/extended-license/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** BlackHat MEA Quals 2026 · Category: Reversing · Author: FlagYard
**Difficulty:** 

## Description

A 34 MB stripped Linux ELF asks *"Do you have a license?"* and answers itself with *"I don't think so."* There is almost nothing to disassemble statically, because the whole validator is a chain of encrypted shellcode chunks. Each chunk is decrypted in place, one at a time, by an eBPF program that the binary loads itself: the handler issues openat(0x1337, page, len, …), a tp/syscalls/sys_enter_openat probe recognises the magic dirfd and rewrites the buffer with bpf_probe_write_user, and the chunk runs. Chunks chain to each other with int3. That design means it cannot be read — but it can be watched. The decryption request goes through libc's PLT, so a plain LD_PRELOAD interposition on syscal

## Concept

A 34 MB stripped Linux ELF asks *"Do you have a license?"* and answers itself with *"I don't think so."* There is almost nothing to disassemble statically, because the whole validator is a chain of encrypted shellcode chunks. Each chunk is decrypted in place, one at a time, by an eBPF program that the binary loads itself: the handler issues openat(0x1337, page, len, …), a tp/syscalls/sys_enter_openat probe recognises the magic dirfd and rewrites the buffer with bpf_probe_write_user, and the chunk runs. Chunks chain to each other with int3. That design means it cannot be read — but it can be watched. The decryption request goes through libc's PLT, so a plain LD_PRELOAD interposition on syscal

## Objective

Reproduce the documented solution for extended-license and recover the flag.

## Prerequisites

- Install: python3 -m pip install pycryptodome

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. First contact
- It needs privileges and tracefs
- 2. Getting the code to show itself
- 2. Getting the code to show itself (command 2)

## Tools

python, file, strace, docker

## Phases

### analysis: 1. First contact

Linked against libelf, libz, libcrypto, libzstd — the signature of libbpf. strace shows it trying to open /sys/kernel/tracing/events/syscalls/sys_enter_openat/id, so it wants to attach a tracepoint program.

```bash
file challenge
ELF 64-bit LSB pie executable, x86-64, dynamically linked, stripped
./challenge
===============================================
           Do you have a license?
===============================================

I don't think so
```

**Expected:** shows it trying to open /sys/kernel/tracing/events/syscalls/sys_enter_openat/id, so it wants to attach a tracepoint program.

### privilege_escalation: It needs privileges and tracefs

The challenge only progresses where it can load and attach eBPF: CAP_BPF / CAP_SYS_ADMIN, plus a mounted tracefs. That is exactly what solution/Dockerfile provides: Note SUDO_USER — the binary takes the account name from the environment.

```bash
docker build -t chalrun solution/
docker run --rm --privileged -v "$PWD":/w -w /w chalrun bash -c \
    'mount -t tracefs nodev /sys/kernel/tracing 2>/dev/null; \
     SUDO_USER=xorionxarcheryxseedx ./challenge'
```

### analysis: 2. Getting the code to show itself

The self-decryption primitive is: The eBPF probe spots dirfd 0x1337 and overwrites *page_ptr with plaintext via bpf_probe_write_user. By the time the syscall returns, the page is executable code. Because the SIGTRAP handler reaches libc through the PLT, symbol interposition is enough: Each decrypted page lands in dump/chunk_NNN.bin with its address and length printed, so consecutive pages can be stitched back into whole chunks.

```c
syscall(SYS_openat, 0x1337, page_ptr, page_len, 0, 0);
```

**Expected:** returns, the page is executable code.

### analysis: 2. Getting the code to show itself (command 2)

The self-decryption primitive is: The eBPF probe spots dirfd 0x1337 and overwrites *page_ptr with plaintext via bpf_probe_write_user. By the time the syscall returns, the page is executable code. Because the SIGTRAP handler reaches libc through the PLT, symbol interposition is enough: Each decrypted page lands in dump/chunk_NNN.bin with its address and length printed, so consecutive pages can be stitched back into whole chunks.

```c
/* solution/dump_chunks.c — LD_PRELOAD */
long syscall(long n, ...) {
    /* if n == SYS_openat && arg0 == 0x1337: call through, then dump *arg1 */
}
```

**Expected:** returns, the page is executable code.

### analysis: 2. Getting the code to show itself (command 3)

The self-decryption primitive is: The eBPF probe spots dirfd 0x1337 and overwrites *page_ptr with plaintext via bpf_probe_write_user. By the time the syscall returns, the page is executable code. Because the SIGTRAP handler reaches libc through the PLT, symbol interposition is enough: Each decrypted page lands in dump/chunk_NNN.bin with its address and length printed, so consecutive pages can be stitched back into whole chunks.

```bash
gcc -O2 -fPIC -shared -o dump_chunks.so solution/dump_chunks.c -ldl
mkdir -p dump && LD_PRELOAD=$PWD/dump_chunks.so ./challenge
```

**Expected:** returns, the page is executable code.

### exploitation: 3. Recovering the licence format

The validator burns one chunk per prefix byte. Chunk *N* contains a single with rsi = ctx+0x98 (the licence buffer), and only chains to chunk *N+1* if the byte matches. Because chunks are decrypted lazily, immediately before executing, "which chunks got decrypted" is a perfect progress oracle — and better still, the freshly decrypted chunk *literally contains the byte it is about to demand*. No 256-way brute force per position: one run reveals the next byte. solution/scan_cmp.c is dump_chunks.c

```asm
cmp BYTE PTR [rsi + N], imm8      ; 80 7e NN VV
```

**Expected:** reveals the next byte.

### exploitation: 3. Recovering the licence format (command 2)

The validator burns one chunk per prefix byte. Chunk *N* contains a single with rsi = ctx+0x98 (the licence buffer), and only chains to chunk *N+1* if the byte matches. Because chunks are decrypted lazily, immediately before executing, "which chunks got decrypted" is a perfect progress oracle — and better still, the freshly decrypted chunk *literally contains the byte it is about to demand*. No 256-way brute force per position: one run reveals the next byte. solution/scan_cmp.c is dump_chunks.c

```bash
gcc -O2 -fPIC -shared -o scan.so solution/scan_cmp.c -ldl
python3 solution/extract_prefix.py
[ 0] byte 0 = 0x42 'B'  -> b'B'
[ 1] byte 1 = 0x48 'H'  -> b'BH'
...
PREFIX: b'BHLCNS_'
```

**Expected:** reveals the next byte.

### exploitation: 3. Recovering the licence format (command 3)

The validator burns one chunk per prefix byte. Chunk *N* contains a single with rsi = ctx+0x98 (the licence buffer), and only chains to chunk *N+1* if the byte matches. Because chunks are decrypted lazily, immediately before executing, "which chunks got decrypted" is a perfect progress oracle — and better still, the freshly decrypted chunk *literally contains the byte it is about to demand*. No 256-way brute force per position: one run reveals the next byte. solution/scan_cmp.c is dump_chunks.c

Documented artifact:
"BHLCNS_"  +  64-byte payload  +  "!"      = 72 bytes, and '!' must not occur inside the payload

**Expected:** reveals the next byte.

### analysis: 4. Leaking the target constant

The final verifier (chunks 31–34) compares the transformed payload against a hard-coded 512-bit constant one bit at a time, and it announces each comparison through an invalid syscall used purely as a side channel: Bits are emitted LSB-first across the 64 output bytes, so a single run leaks the entire constant. solution/bit_oracle.c installs a seccomp filter that traps only syscall 0x1337 — cheap enough that the rdtsc budget still passes, unlike strace: 512 events → 64 bytes: solve.py --target-f

```c
syscall(0x1337, computed_bit, mode, ...);   /* mode 1 => expect 1, mode 2 => expect 0 */
```

**Expected:** 5865ae6b9ab3837b261c1051d1bb1ee6
9e5d9ae4580d42f1d867ca7d9d9229e3
8fb236f04e2012894f66f96f573ef8b0
0ec30ceb7388b9684a38ee408c9e7504

### analysis: 4. Leaking the target constant (command 2)

The final verifier (chunks 31–34) compares the transformed payload against a hard-coded 512-bit constant one bit at a time, and it announces each comparison through an invalid syscall used purely as a side channel: Bits are emitted LSB-first across the 64 output bytes, so a single run leaks the entire constant. solution/bit_oracle.c installs a seccomp filter that traps only syscall 0x1337 — cheap enough that the rdtsc budget still passes, unlike strace: 512 events → 64 bytes: solve.py --target-f

```bash
gcc -O2 -fPIC -shared -o bit_oracle.so solution/bit_oracle.c -ldl
LD_PRELOAD=$PWD/bit_oracle.so ./challenge 2>oracle.log
```

**Expected:** 5865ae6b9ab3837b261c1051d1bb1ee6
9e5d9ae4580d42f1d867ca7d9d9229e3
8fb236f04e2012894f66f96f573ef8b0
0ec30ceb7388b9684a38ee408c9e7504

### analysis: 5. The username gate

The account name comes from SUDO_USER and is gated on CRC32, with a length subtlety: The length is not cosmetic. A name that fills the whole 20-byte buffer takes the finalize path that returns the plain CRC32. A shorter name leaves an early NUL, which selects a different path that additionally mixes in rdtsc >> 32 — i.e. becomes time-dependent and unusable. So the username must be exactly 20 bytes.

```python
assert len(USERNAME) == 20
assert zlib.crc32(USERNAME) == 0xBF2B0FA2
USERNAME = b"xorionxarcheryxseedx"
```

**Expected:** returns the plain CRC32.

### analysis: 6. The transform

The payload passes through 8 independent 8-byte blocks, 4 Feistel rounds each: A Feistel network is invertible regardless of the round function, so recovering the payload is mechanical once the 32 round keys are known.

```python
(L, R) -> (R, L ^ mix(R + k))          mix(t) = t ^ (t > 9)      # 32-bit
```

## Source

- Repository: `silentzer0/BlackHat-MEA-Quals-2026-Writeups`
- Path: `reversing/extended-license/README.md`
- Commit: `5d4a24c41fa92d292ebdf54de5c030b1b0e54f78`
- URL: https://github.com/silentzer0/BlackHat-MEA-Quals-2026-Writeups/blob/5d4a24c41fa92d292ebdf54de5c030b1b0e54f78/reversing/extended-license/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
