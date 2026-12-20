# Homemaker

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-34EF037E93359444`
> Repository: hax1ng/SunshineCTF-2026
> Original path: pwn/homemaker/README.md
> Source: https://github.com/hax1ng/SunshineCTF-2026/blob/f0ff67fee71c2224b2bd50ceef0e3c3a62e20620/pwn/homemaker/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `rop`
**Platform:** Unknown
**Difficulty:** 

## Description

A SERVANT IN EVERY HOME, BY 1975! APEX ATOMIC HOUSEHOLD INDUSTRIES, INC IS PROUD TO ANNOUNCE THE MODEL 7 "HOMEMAKER" DOMESTIC AUTOMATON. POWERED THROUGH USE OF PUNCH CARDS, THE MODEL 7 IS EQUIPPED WITH THOUSANDS OF BYTES OF MEMORY! THE FUTURE IS HERE, NOW! nc sunshinectf.games 26008 &nbsp;·&nbsp; file: homemaker

## Concept

Reproduce the documented solution for Homemaker and recover the flag.

## Objective

Reproduce the documented solution for Homemaker and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Initial analysis
- Core concept — an off-by-one that rewrites a length field
- Exploitation (see [`remote.py`](./remote.py) / [`exploit.py`](./exploit.py))
- Exploitation (see [`remote.py`](./remote.py) / [`exploit.py`](./exploit.py)) (command 2)

## Tools

netcat, python, file

## Phases

### analysis: Initial analysis

homemaker is a stripped 64-bit PIE binary. It prints the retro advertisement and asks for a "service key card" — but it wants a binary packet, not text: The first payload byte is a command number: The unlock key is compared against 0x1337c35f. The CRC is a simple byte-wise calc with polynomial 0x2f — integrity, not security. Protections include a stack canary and PIE.

**Expected:** ESC [ | 2-byte big-endian payload length | payload | 1-byte CRC | ESC \

### analysis: Core concept — an off-by-one that rewrites a length field

After unlocking, the buffer capacity is set to 0x100 (256). Command 2 checks the requested size against capacity — so far so safe. But the copy loop is off by one: i <= count copies 257 bytes when 256 were approved. The 257th byte is the packet's CRC byte, which lands exactly on the low byte of the capacity field living right after the 256-byte buffer. Send 256 data bytes whose CRC is 0xff and capacity changes from 0x0100 to 0x01ff (511). We control the CRC by tweaking one data byte (255 As + 0x

```c
count = packet_length - 1;      // minus the command byte
if (count > capacity) reject();
for (i = 0; i <= count; i++)    // BUG: should be i < count
    buffer[i] = packet_data[i];
```

**Expected:** 0x100 capacity (now 0x01ff)   0x108 canary
0x110 saved rbp               0x118 return addr (always PIE+0x1a9f)

### exploitation: Exploitation (see [`remote.py`](./remote.py) / [`exploit.py`](./exploit.py))

With capacity = 511, a second command 2 overflows far past the original buffer. We preserve the leaked canary and overwrite the return address with a short ROP chain built entirely from the binary itself — so it's libc-independent: Command 4 returns from main, execution follows the chain into system("/bin/sh"), and the shell keeps reading from the same socket. We send cat /ctf/flag.txt after the final packet.

Documented artifact:
ret               PIE + 0x1288     (stack alignment)
pop rdi; ret      PIE + 0x12aa
"/bin/sh" addr    PIE + 0x4875     (lives in the input-packet buffer)
system@plt        PIE + 0x10c0

**Expected:** return address with a short ROP chain built entirely from the binary itself — so it's libc-independent: Command 4 returns from main, execution follows the chain into system("/bin/sh"), and the shell keeps reading from the same socket.

### exploitation: Exploitation (see [`remote.py`](./remote.py) / [`exploit.py`](./exploit.py)) (command 2)

With capacity = 511, a second command 2 overflows far past the original buffer. We preserve the leaked canary and overwrite the return address with a short ROP chain built entirely from the binary itself — so it's libc-independent: Command 4 returns from main, execution follows the chain into system("/bin/sh"), and the shell keeps reading from the same socket. We send cat /ctf/flag.txt after the final packet.

```bash
python3 remote.py 'cat /ctf/flag.txt'
```

**Expected:** return address with a short ROP chain built entirely from the binary itself — so it's libc-independent: Command 4 returns from main, execution follows the chain into system("/bin/sh"), and the shell keeps reading from the same socket.

### flag_recovery: Flag retrieval

Perform the documented Flag retrieval step.

Documented artifact:

## Lessons Learned

- A single <= vs < off-by-one overwrote a length/capacity field, escalating a one-byte
- Leaking the canary and a return address from the same dump defeats both the stack
- A CRC validates integrity, not authenticity — it can't stop a logic bug, and you can
- Prefer a ROP chain made only of the target binary's own gadgets to stay independent of

## Source

- Repository: `hax1ng/SunshineCTF-2026`
- Path: `pwn/homemaker/README.md`
- Commit: `f0ff67fee71c2224b2bd50ceef0e3c3a62e20620`
- URL: https://github.com/hax1ng/SunshineCTF-2026/blob/f0ff67fee71c2224b2bd50ceef0e3c3a62e20620/pwn/homemaker/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
