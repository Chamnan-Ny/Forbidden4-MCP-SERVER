# Escape CET Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8881106FBF2B62EF`
> Repository: hax1ng/r3ctf-2026-writeups
> Original path: pwn/Escape-CET.md
> Source: https://github.com/hax1ng/r3ctf-2026-writeups/blob/9fba9f3c4edbdf007c3b05ae0144795728fbf69e/pwn/Escape-CET.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `rop`
**Platform:** Unknown
**Difficulty:** 

## Description

This challenge is a pwn challenge about Intel CET, especially shadow stacks. The binary gives us three weird menu options: Ring: one 4-byte write into libc memory. Slab: a controlled mmap area where we can write a big payload. Bridge: an indirect function call, but guarded by a nasty integrity checker and CET/SDE. At first I tried treating the target like a normal CET bypass: fake context, setcontext, shadow-stack tricks, etc. Locally some ideas looked promising, but the remote was running under Intel SDE, which changed the rules. The final exploit abuses a glibc locale/gconv path to get a controlled write into the thread-local storage area, sets the CET feature bits, reaches setcontext, dis

## Concept

This challenge is a pwn challenge about Intel CET, especially shadow stacks. The binary gives us three weird menu options: Ring: one 4-byte write into libc memory. Slab: a controlled mmap area where we can write a big payload. Bridge: an indirect function call, but guarded by a nasty integrity checker and CET/SDE. At first I tried treating the target like a normal CET bypass: fake context, setcontext, shadow-stack tricks, etc. Locally some ideas looked promising, but the remote was running under Intel SDE, which changed the rules. The final exploit abuses a glibc locale/gconv path to get a controlled write into the thread-local storage area, sets the CET feature bits, reaches setcontext, dis

## Objective

Reproduce the documented solution for Escape CET Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The files
- 1. The Ring
- 2. The Slab
- Second wrong path: normal file read gives a fake key

## Tools

python, strings, file, pycryptodome

## Phases

### analysis: The files

The attachment had: The binary had all the annoying protections: PIE Full RELRO Canary NX CET properties: IBT + SHSTK Seccomp filter The challenge prompt hints at the three primitives: A ring that cuts one truth into stone, A slab that remembers every mark, A bridge that answers only when crossed. Those are not just flavor. They map directly to the three menu options.

**Expected:** pwn
libc.so.6
ld-linux-x86-64.so.2

### analysis: 1. The Ring

The ring lets us write a 32-bit value to an address inside libc's writable range. In simple terms: But only if addr is in a certain libc data/BSS window. Also, the ring is single-use. After we use it once, it is considered spent. This write also unlocks the bridge.

```c
*(uint32_t *)addr = value;
```

### analysis: 2. The Slab

The slab is a controlled memory area. The program maps a chunk of memory near libc and prints its address. The leak is very useful because the relationship between slab and libc is fixed: So the slab leak gives us libc base too. The slab is where we put fake objects, fake contexts, strings like /flag, SROP frames, and other data.

```python
libc = slab + 0x10000000 + span + 0xa000
```

**Expected:** gives us libc base too.

### analysis: Second wrong path: normal file read gives a fake key

Once arbitrary syscalls worked, I read /flag and got this: Then I read /home/ctf/key and got: That looked like the AES key, so I tried decrypting the flag with 32 literal * bytes. It failed. That was another bad assumption. The stars were not the real key; they were the result of output filtering/censoring.

**Expected:** your flag has been hacked by t1d！

encrypted flag (base64):
...

encryptor: /home/ctf/encryptor
key: /home/ctf/key
...
********************************

### analysis: Important offsets

The exploit used these libc offsets: And the remote libc base was recovered from the slab leak:

```python
GETW          = 0x8ff80      # getwchar
OFF_LOCALE_PTR = 0x213380   # locale pointer to overwrite
OBNEW         = 0xb6ee0      # _obstack_newchunk
H_ERRNO_LOC   = 0x146b00     # __h_errno_location
SETCONTEXT    = 0x4be80
ARCH_PRCTL    = 0x138480
POP_RAX       = 0xe5e47
SYSCALL_RET   = 0xa0c46
```

### analysis: Important offsets (command 2)

The exploit used these libc offsets: And the remote libc base was recovered from the slab leak:

```python
libc = slab + 0x10000000 + span + 0xa000
```

### analysis: Building the fake slab data

The slab contained several important regions: The fake locale chain points eventually into a fake obstack object. _obstack_newchunk is abused because it copies data around and calls function pointers stored in the fake object. A controlled pattern was copied into TLS: The key result is that glibc's CET feature field is set in a way that lets the next stage work.

```python
O_LOC   = 0x500
O_PTR   = 0x540
O_COPY  = 0x560
O_A     = 0x1000
O_B     = 0x1800
O_CTX   = 0x2000
O_SRC   = 0x3000
O_FP    = 0x3900
O_STACK = 0x3a00
O_PATH  = 0x4600
O_HOW   = 0x4620
O_BUF   = 0x4700
```

### analysis: Building the fake slab data (command 2)

The slab contained several important regions: The fake locale chain points eventually into a fake obstack object. _obstack_newchunk is abused because it copies data around and calls function pointers stored in the fake object. A controlled pattern was copied into TLS: The key result is that glibc's CET feature field is set in a way that lets the next stage work.

```python
PAT = 0x0000000200000002
```

### analysis: Disabling CET

The fake context first jumps to: The exploit used: After this call, the fake stack contains SROP frames. SROP means “sigreturn oriented programming”. Instead of finding lots of tiny gadgets, we fake a signal frame and make the kernel restore all registers for us. That gives easy syscalls even with very few gadgets. The syscall chain for arbitrary file read was basically: On this remote, fds 3 through 9 were already used by the SDE/runtime, so our opened file landed at fd 10. That detail mattered

```c
arch_prctl(ARCH_CET_DISABLE, 2)
```

**Expected:** openat2(AT_FDCWD, path, &how, 24)
read(fd, buf, size)
write(1, buf, size)

### analysis: Disabling CET (command 2)

The fake context first jumps to: The exploit used: After this call, the fake stack contains SROP frames. SROP means “sigreturn oriented programming”. Instead of finding lots of tiny gadgets, we fake a signal frame and make the kernel restore all registers for us. That gives easy syscalls even with very few gadgets. The syscall chain for arbitrary file read was basically: On this remote, fds 3 through 9 were already used by the SDE/runtime, so our opened file landed at fd 10. That detail mattered

```python
ARCH_CET_DISABLE = 0x3002
```

**Expected:** openat2(AT_FDCWD, path, &how, 24)
read(fd, buf, size)
write(1, buf, size)

### analysis: Triggering the chain

The bridge function pointer is overwritten with getwchar: Then one byte is sent to stdin to make the wide-character path do work: That is enough to trigger the fake locale/gconv path and begin the chain.

```python
p.send(b'A' * 0x20 + p64(libc + GETW))
```

### analysis: Triggering the chain (command 2)

The bridge function pointer is overwritten with getwchar: Then one byte is sent to stdin to make the wide-character path do work: That is enough to trigger the fake locale/gconv path and begin the chain.

```python
p.send(b'Z')
```

## Lessons Learned

- The biggest mistakes were assumptions: 1.
- The remote was SDE, and that changed how glibc/CET behaved.
- Assuming the key file output was literal.
- /home/ctf/key was being censored when printed as a full string.
- Assuming new files open at fd 3.
- SDE already used several file descriptors, so our file was fd 10.

## Source

- Repository: `hax1ng/r3ctf-2026-writeups`
- Path: `pwn/Escape-CET.md`
- Commit: `9fba9f3c4edbdf007c3b05ae0144795728fbf69e`
- URL: https://github.com/hax1ng/r3ctf-2026-writeups/blob/9fba9f3c4edbdf007c3b05ae0144795728fbf69e/pwn/Escape-CET.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
