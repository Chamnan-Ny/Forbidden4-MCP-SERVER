# Dead Network

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B18FD31FE0BA0DEE`
> Repository: hax1ng/bcs-ctf-2026
> Original path: pwn/dead-network/README.md
> Source: https://github.com/hax1ng/bcs-ctf-2026/blob/0fa033bed8311d2d33e6f1ba4046f641ceefeefe/pwn/dead-network/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Unknown
**Difficulty:** 

## Description

Year 2026. The dead internet theory won. What remains of the network is a perimeter of filter nodes that terminate machine traffic on sight. You found one node still serving its note vault. It speaks an undocumented handshake and kills anyone who hesitates. Server: nc CHALLENGE_HOST:PORT A note-vault service with a dramatic timed handshake. Two small bugs — an out-of-bounds read and a heap overflow — combine into a tcache-poisoning attack that lands a stack write.

## Concept

Reproduce the documented solution for Dead Network and recover the flag.

## Objective

Reproduce the documented solution for Dead Network and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- Initial Analysis / Recon
- The Vulnerability / Core Concept
- Exploitation
- Flag Retrieval

## Tools

netcat, python, docker

## Phases

### recon: Initial Analysis / Recon

The download (challenge/) contains the deadnet ELF, a Dockerfile / docker-compose.yml, the xinetd wrapper (ctf.xinetd, start.sh), and the target libc.so.6 — Ubuntu 22.04 / glibc 2.35. The bundled flag is a placeholder; the real one is on the server. The "undocumented handshake" from the flavor text is literal: on connect the program prints a 16-byte token as hex and demands a 16-byte reply within ten seconds ("kills anyone who hesitates"). The check is reply[i] ^ i ^ 0x13 == token[i], so: Send t

```python
reply = bytes(token[i] ^ i ^ 0x13 for i in range(16))
```

### analysis: The Vulnerability / Core Concept

Bug 1 — an unchecked print index (OOB read). The program keeps three parallel 0x20-byte heap arrays — note pointers, sizes, and tags — laid out contiguously. The *print one note* action uses our index into the note-pointer array with no bounds check, then treats the eight bytes it finds as a pointer and prints the C string there: Index 8 makes it dereference tags[0] — and tags are attacker-controlled 64-bit values set when adding a note — so we get an arbitrary read. Index 12 dereferences the fi

**Expected:** notes array    heap + 0x00    indices 0–2
sizes array    heap + 0x20    indices 4–6
tags array     heap + 0x40    indices 8–10
note 0's data  heap + 0x60    index 12 = its first 8 bytes

### exploitation: Exploitation

Full chains: solve_local.py (runs deadnet inside an ubuntu:22.04 Docker container against challenge/) and solve_remote.py (reads HOST/PORT). I solved it in Docker first, then pointed the same approach at the server. 1. Leak everything with the read bug. Three reads do the job: puts@GOT (PIE base + 0x4f48) → libc's real puts; subtract the puts offset 0x80e10 → libc base. the global notes pointer (PIE base + 0x5030) → heap base. libc's environ (libc base + 0x222200) → a stack address. (fgets can't

**Expected:** encoded_next = target_address ^ (note_1_address >> 12)
...
dummy saved frame pointer
ret                  # alignment
pop rdi; ret
pointer to "cat flag.txt"   # stored in the real note 1 chunk
system
exit

### flag_recovery: Flag Retrieval

Local sanity check (prints the bundled placeholder ): Against the server: which prints the real flag:

```bash
python3 solve_local.py
```

### flag_recovery: Flag Retrieval (command 2)

Local sanity check (prints the bundled placeholder ): Against the server: which prints the real flag:

```bash
HOST=CHALLENGE_HOST PORT=PORT python3 solve_remote.py
```

## Lessons Learned

- Two weak bugs beat one strong bug. An OOB *read* that leaks addresses plus a tiny-note *overflow* that corrupts tcache metadata is a complete chain — neither does anything alone.
- tcache poisoning on glibc 2.35 needs the heap base. Safe-linking XORs the fd pointer with chunk_addr >> 12, so you must leak the heap before you can forge a next pointer.
- Keep two chunks in the bin. Returning a poisoned pointer requires the tcache count to stay positive through the first allocation — a single freed chunk breaks the attack.
- Allocator-returned stack pointers dodge the canary. Making malloc return a stack slot lets you overwrite a return address through a normal "read into buffer" with no stack smashing, so the canary never triggers.

## Source

- Repository: `hax1ng/bcs-ctf-2026`
- Path: `pwn/dead-network/README.md`
- Commit: `0fa033bed8311d2d33e6f1ba4046f641ceefeefe`
- URL: https://github.com/hax1ng/bcs-ctf-2026/blob/0fa033bed8311d2d33e6f1ba4046f641ceefeefe/pwn/dead-network/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
