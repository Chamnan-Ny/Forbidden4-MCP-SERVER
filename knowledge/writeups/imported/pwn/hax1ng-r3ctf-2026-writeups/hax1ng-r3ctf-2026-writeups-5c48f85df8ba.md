# R3CTF 2026 - ezvpn Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D860B72338600CC2`
> Repository: hax1ng/r3ctf-2026-writeups
> Original path: pwn/ezvpn.md
> Source: https://github.com/hax1ng/r3ctf-2026-writeups/blob/9fba9f3c4edbdf007c3b05ae0144795728fbf69e/pwn/ezvpn.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `rop`
**Platform:** Unknown
**Difficulty:** 

## Description

This challenge was a tiny fake SSL VPN server. At first it looked like the flag was hidden behind a special client string, but that path only gave a decoy flag. The real bug was in the way the server parsed client info records. It checked that key_len + value_len <= 0x100, but then allocated the chunk using only the low byte of that sum. So if we used lengths that added up to exactly 0x100, the server allocated a tiny chunk and then copied a huge amount of data into it. That gave us a heap overflow. From there we poisoned tcache, overwrote the global stdout pointer with a fake FILE object, and used glibc FSOP to jump into setcontext. Finally, a small ROP chain opened flag, read it, and wrote

## Concept

This challenge was a tiny fake SSL VPN server. At first it looked like the flag was hidden behind a special client string, but that path only gave a decoy flag. The real bug was in the way the server parsed client info records. It checked that key_len + value_len <= 0x100, but then allocated the chunk using only the low byte of that sum. So if we used lengths that added up to exactly 0x100, the server allocated a tiny chunk and then copied a huge amount of data into it. That gave us a heap overflow. From there we poisoned tcache, overwrote the global stdout pointer with a fake FILE object, and used glibc FSOP to jump into setcontext. Finally, a small ROP chain opened flag, read it, and wrote

## Objective

Reproduce the documented solution for R3CTF 2026 - ezvpn Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Files
- Understanding the protocol
- The leak
- The bug

## Tools

python, checksec, file

## Phases

### analysis: Files

Important files from the attachment: The binary was protected pretty heavily: So this was not a simple ret2win. We had to use the heap and libc internals.

**Expected:** attachment/eazyvpn
attachment/lib/libc.so.6
attachment/lib/libcrypto.so.3
attachment/lib/libssl.so.3
...
PIE enabled
NX enabled
Full RELRO
Stack canary
SHSTK / IBT shown by checksec

### analysis: Understanding the protocol

When connecting over TLS, the server sends: Then the client sends a 4-byte big-endian length, followed by that many bytes of client info data. The client info data is a list of tiny TLV-style records: So a normal record might look like: There was also a special FOR_AGENT path. Sending: made the server leak a libc pointer and print: But this was fake. The checker rejected it, even after lowercasing it.

**Expected:** CLIENTINFO:
...
[key_len:1][value_len:1][key bytes][value bytes]
...
09 0a "FOR_AGENT" "R3CTF2026!"
...
FOR_AGENT:R3CTF2026!
...
<REDACTED_FLAG>

### analysis: The leak

The FOR_AGENT path was still useful because it leaked _IO_2_1_stderr_, which is inside libc. The relevant offset was: So: The trick was to keep this leak connection open. If we closed it, the heap layout changed. Keeping it stuck at the auth prompt made the second connection much more predictable.

```python
libc_base = leaked_stderr - 0x2134a0
```

**Expected:** _IO_2_1_stderr_ = libc + 0x2134a0

### analysis: The bug

The vulnerable parser checked something like: The important mistake is this cast: If we choose: Then the check passes because 256 <= 256. But after casting to an 8-bit value: So the server effectively does: Then it copies about 257 bytes into that tiny allocation. That is the heap overflow.

```c
if (key_len + value_len <= 0x100) {
    size = (uint8_t)(key_len + value_len);
    ptr = malloc(size ? size : 1);
    memcpy(ptr, key, key_len);
    ptr[key_len] = 0;
    memcpy(ptr + key_len + 1, value, value_len);
}
```

**Expected:** key_len   = 246
value_len = 10
sum       = 256 = 0x100
...
(uint8_t)0x100 = 0

### analysis: The bug (command 2)

The vulnerable parser checked something like: The important mistake is this cast: If we choose: Then the check passes because 256 <= 256. But after casting to an 8-bit value: So the server effectively does: Then it copies about 257 bytes into that tiny allocation. That is the heap overflow.

```c
(uint8_t)(key_len + value_len)
```

**Expected:** key_len   = 246
value_len = 10
sum       = 256 = 0x100
...
(uint8_t)0x100 = 0

### analysis: The bug (command 3)

The vulnerable parser checked something like: The important mistake is this cast: If we choose: Then the check passes because 256 <= 256. But after casting to an 8-bit value: So the server effectively does: Then it copies about 257 bytes into that tiny allocation. That is the heap overflow.

```c
malloc(1)
```

**Expected:** key_len   = 246
value_len = 10
sum       = 256 = 0x100
...
(uint8_t)0x100 = 0

### analysis: Turning the overflow into control

The target used modern glibc, so heap exploitation involved tcache safe-linking. The server kindly leaked the heap input buffer pointer before reading our client info, so we knew enough heap addresses to compute the protected tcache pointers. The rough plan was: 1. Open the special FOR_AGENT connection. 2. Leak libc. 3. Keep that connection open. 4. Open a second connection. 5. Use the tiny-allocation overflow to corrupt a nearby free chunk. 6. Poison tcache so future allocations return controll

**Expected:** stderr/stdout/stdin pointer variables = libc + 0x213660

### analysis: Why `stdout` matters

After parsing client info, the server asks for auth: If auth fails, it prints a message using printf. Since printf writes to stdout, and we replaced stdout, glibc starts operating on our fake FILE structure. This is a classic FSOP technique. FSOP means "File Stream Oriented Programming". In simple terms: glibc's FILE objects contain lots of pointers and function tables. If we can fake one well enough, glibc will call a function pointer we control.

**Expected:** AUTH:

**Fallback:** If auth fails, it prints a message using printf.

### analysis: The fake FILE object

We used _IO_wfile_jumps because its wide-character path eventually calls through a pointer at: Instead of calling system, the final exploit used setcontext. A first attempt with: worked locally for short commands, but it was not good enough for the real solve because accepted sockets were created with SOCK_CLOEXEC. That means file descriptors vanish across execve, so spawning /bin/sh lost the socket. So the final exploit avoided execve completely. It stayed inside the current process and used sy

**Expected:** wide_vtable + 0x68
...
system("sh&6")

### lateral_movement: setcontext pivot

The fake FILE triggered: setcontext restores registers from memory. That let us set: So first it did: Then the ROP chain did: This avoids shell spawning entirely, so SOCK_CLOEXEC no longer matters.

```c
open("flag", 0)
```

**Expected:** setcontext(fake_file)
...
rdi = pointer to "flag"
rsi = 0
rip = open
rsp = controlled ROP stack

### lateral_movement: setcontext pivot (command 2)

The fake FILE triggered: setcontext restores registers from memory. That let us set: So first it did: Then the ROP chain did: This avoids shell spawning entirely, so SOCK_CLOEXEC no longer matters.

```c
read(flag_fd, buffer, 0x100)
write(socket_fd, buffer, 0x100)
```

**Expected:** setcontext(fake_file)
...
rdi = pointer to "flag"
rsi = 0
rip = open
rsp = controlled ROP stack

### analysis: Remote heap offset gotcha

The local and remote heap layouts were almost identical, but the remote input buffer was shifted by 0x10. Originally I used a fixed arena offset: That worked locally, but failed remotely. The remote showed: The stable relation was actually: After changing the exploit to compute P relative to the leaked input buffer pointer, it worked on the new remote port.

```python
P = arena + 0x14fe0
```

**Expected:** B = arena + 0x1c290
P = arena + 0x14fd0

## Lessons Learned

- A length check is not enough if the allocation size uses a smaller integer type.
- Decoy flags are rude, but leaks hidden near them are useful.
- Keeping a connection open can stabilize heap layout in threaded servers.
- system("sh") is not always the answer, especially when sockets are CLOEXEC.
- FSOP is scary-looking, but the idea is simple: fake a libc FILE object until libc calls a pointer for you.

## Source

- Repository: `hax1ng/r3ctf-2026-writeups`
- Path: `pwn/ezvpn.md`
- Commit: `9fba9f3c4edbdf007c3b05ae0144795728fbf69e`
- URL: https://github.com/hax1ng/r3ctf-2026-writeups/blob/9fba9f3c4edbdf007c3b05ae0144795728fbf69e/pwn/ezvpn.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
