# Hypervisor

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3DC04983F6047FE1`
> Repository: hax1ng/bcs-ctf-2026
> Original path: rev/hypervisor/README.md
> Source: https://github.com/hax1ng/bcs-ctf-2026/blob/0fa033bed8311d2d33e6f1ba4046f641ceefeefe/rev/hypervisor/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Bcs CTF 2026
**Difficulty:** 

## Description

We recovered a proprietary security binary used to gate access to the mainframe. Initial analysis suggests it runs an embedded virtual hypervisor to check the passkey. Can you dig deeper, analyze the nested machines, and recover the flag? That word "nested machines" (plural) turns out to be the real hint, not just flavor text — there's a VM inside the VM.

## Concept

Reproduce the documented solution for Hypervisor and recover the flag.

## Objective

Reproduce the documented solution for Hypervisor and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 4/8 snippets parsed; none executed.

## Indicators

- Initial Analysis / Recon
- Initial Analysis / Recon (command 2)
- Part 2 — the nested VM ("vms within vms")
- Part 2 — the nested VM ("vms within vms") (command 2)

## Tools

python, strings, file, radare2, dig

## Phases

### recon: Initial Analysis / Recon

We're handed two files (both included here under challenge/ for reproducibility): challenge — a stripped, dynamically-linked 64-bit ELF (22,552 bytes) challenge_vm.bin — a 10,496-byte (0x2900) blob of raw bytecode Start with the obvious: Stripped means no symbol names in the decompiler — we name everything ourselves. Running it confirms a flag-checker flow, and strings turns up the win/lose messages and not much else: Loading challenge into Binary Ninja and finding main, the HLIL (High Level IL

```bash
file challenge
challenge: ELF 64-bit LSB executable, x86-64, version 1 (SYSV), dynamically linked,
interpreter /lib64/ld-linux-x86-64.so.2, for GNU/Linux 3.2.0, stripped

file challenge_vm.bin
challenge_vm.bin: data
```

**Expected:** return value 0 ⇒ "Access Granted.

### recon: Initial Analysis / Recon (command 2)

We're handed two files (both included here under challenge/ for reproducibility): challenge — a stripped, dynamically-linked 64-bit ELF (22,552 bytes) challenge_vm.bin — a 10,496-byte (0x2900) blob of raw bytecode Start with the obvious: Stripped means no symbol names in the decompiler — we name everything ourselves. Running it confirms a flag-checker flow, and strings turns up the win/lose messages and not much else: Loading challenge into Binary Ninja and finding main, the HLIL (High Level IL

```bash
./challenge
=== BCS CTF: Hypervisor Challenge ===
Enter flag:
[-] Access Denied! Invalid flag.
```

**Expected:** return value 0 ⇒ "Access Granted.

### analysis: Part 2 — the nested VM ("vms within vms")

Here's where it gets interesting. Stepping through the bytecode *program* (not the outer interpreter), the first chunk is: Decoded against the opcode table: MOV r0, 0x2800 / MOV r1, 0x3800 / then a tight loop that LOAD8s a byte from [r0], STORE8s it to [r1], bumps both pointers and loops 256 times — a copy loop moving 256 bytes from 0x2800 to 0x3800. Right after: MOV r1, 0x2000 / MOV r2, 0x3000 / MOV r6, 0x3800 / MOV r7, 0x4000, followed by *another* byte-dispatch loop that reads a byte from 0x2

Documented artifact:
0704 0028 0705 0038 0700 0001 1703 0418
0503 0504 0505 0600 0a00 0000 1d0c 0007
0100 2007 0200 3007 0600 3807 0700 4017
0301 0501 0a03 0000 1cdb 000a 0301 001c

### analysis: Part 2 — the nested VM ("vms within vms") (command 2)

Here's where it gets interesting. Stepping through the bytecode *program* (not the outer interpreter), the first chunk is: Decoded against the opcode table: MOV r0, 0x2800 / MOV r1, 0x3800 / then a tight loop that LOAD8s a byte from [r0], STORE8s it to [r1], bumps both pointers and loops 256 times — a copy loop moving 256 bytes from 0x2800 to 0x3800. Right after: MOV r1, 0x2000 / MOV r2, 0x3000 / MOV r6, 0x3800 / MOV r7, 0x4000, followed by *another* byte-dispatch loop that reads a byte from 0x2

```bash
xxd -s 0x2880 -l 48 challenge_vm.bin
00002880: 290c f711 41a7 d66c 8082 eb17 1a32 b6f6  )...A..l.....2..
00002890: 37ce 1d6b 0099 210b 17c0 d4a9 fdae 2358  7..k..!.......#X
000028a0: 27d8 7244 a9d0 a7a0 1689 1440 90f2 0000  '.rD.......@....
```

### analysis: The shortcut — an instruction-count side channel

Instead of untangling the inner VM's math, ask a simpler question: does the checker bail out early on a wrong byte, or always run the full comparison? Hand-rolled byte comparisons usually short-circuit (for each byte: if mismatch, fail) because that's the natural way to write the loop. If so, a totally wrong flag hits the "fail" branch almost immediately, while a partially-correct one chews through more instructions before finding the first mismatch. We test it directly by tallying executed inst

Documented artifact:
"<REDACTED_FLAG>"  (correct 7-char prefix, garbage after) -> 10346 steps
"XXXXXXXX..."      (totally wrong)                        ->  2919 steps

**Fallback:** if mismatch, fail) because that's the natural way to write the loop.

### analysis: Step 1 — the emulator (`emu.py`)

emu.py is a line-by-line Python port of the outer-VM switch, which in turn runs the whole nested machine. A representative slice of the fetch-decode-execute loop: The self.steps += 1 at the top of the loop is the entire key to the challenge. Two subtle semantics had to match the binary bit-for-bit: ROL rotates only the low byte and zero-extends back to 16 bits — get this wrong and register values silently drift after a few iterations. DIV/MOD guard divide-by-zero by writing 0 instead of crashing

```python
def run(self, maxsteps=50_000_000, trace=False):
    mem = self.mem
    reg = self.reg
    while True:
        self.steps += 1                       #  maxsteps:
            raise RuntimeError("too many steps at pc=%x" % self.pc)
        pc = self.pc
        op = mem[pc]
        if op > 0x1f:
            return 0xffffffff
        ...
        elif op == 0x0a:  # CMP reg, imm16
            r = mem[pc+1] & 7; imm = mem[pc+2] | (mem[pc+3]  return reg
            r = mem[pc+1] & 7
            return reg[r]
```

**Expected:** returns 0 for the real flag.

### analysis: Step 1 — the emulator (`emu.py`) (command 2)

emu.py is a line-by-line Python port of the outer-VM switch, which in turn runs the whole nested machine. A representative slice of the fetch-decode-execute loop: The self.steps += 1 at the top of the loop is the entire key to the challenge. Two subtle semantics had to match the binary bit-for-bit: ROL rotates only the low byte and zero-extends back to 16 bits — get this wrong and register values silently drift after a few iterations. DIV/MOD guard divide-by-zero by writing 0 instead of crashing

```python
class VM:
    def __init__(self, flag):
        self.mem = bytearray(0x10000)
        self.mem[0:len(PROG)] = PROG
        fb = flag.encode() if isinstance(flag, str) else flag
        self.mem[0x4000:0x4000+len(fb)] = fb
        ...
```

**Expected:** returns 0 for the real flag.

### exploitation: Step 2 — greedy byte-recovery (`solve.py`)

Flag length (46, from the 0x2880 target region) and format (bcsctf{...}) are known, so the solver scaffolds a template and fixes one position at a time: For each unknown position, try every printable character, run the emulator, keep whichever makes the VM run the *most* instructions. Because the checker fails at the first wrong byte, the correct character always yields a strictly higher step count — it lets execution reach pos+1 before dying. That makes this a greedy, position-by-position searc

```python
from emu import VM
import string

N = 46
base = list("<REDACTED_FLAG>")
CHARS = string.printable

def steps_for(flagchars):
    vm = VM(bytes(bytearray(ord(c) for c in flagchars)))
    try:
        vm.run()
    except Exception:
        pass
    return vm.steps

for pos in range(7, N):
    best_c, best_s = base[pos], steps_for(base)
    for c in CHARS:
        if c in "\r\n\x0b\x0c\t": continue
        trial = base[:]
        trial[pos] = c
        s = steps_for(trial)
        if s > best_s:
            best_s = s; best_c = c
    base[pos] = best_c
    print(f"pos {pos:2d} -> {best_c!r} steps={best_s}  flag_so_far={''.join(base[:pos+1])}")
```

### flag_recovery: Flag Retrieval

The solver chews through the flag one character at a time. Watch the step count climb a consistent ~1061 each time a byte gets nailed: (~32 seconds, all pure Python.) Each position adds a clean jump — exactly the confirmation that the oracle behaves. The final } adds no steps over c: once the second-to-last byte is right there's nothing left to fail on, so the closing brace is "free" (and we already knew it from the flag format anyway). Moment of truth against the real binary: And the flag reads

```bash
python3 solve.py
baseline steps: 10346
pos  7 -> 'v' steps=11407  flag_so_far=<REDACTED_FLAG>
pos  8 -> 'm' steps=12468  flag_so_far=<REDACTED_FLAG>
pos  9 -> 's' steps=13529  flag_so_far=<REDACTED_FLAG>
pos 10 -> '_' steps=14590  flag_so_far=<REDACTED_FLAG>
pos 11 -> 'w' steps=15651  flag_so_far=<REDACTED_FLAG>
pos 12 -> '1' steps=16712  flag_so_far=<REDACTED_FLAG>
...
pos 22 -> '4' steps=27322  flag_so_far=<REDACTED_FLAG>
pos 23 -> 'l' steps=28383  flag_so_far=<REDACTED_FLAG>
pos 24 -> 'l' steps=29444  flag_so_far=<REDACTED_FLAG>
...
pos 43 -> '1' steps=49603  flag_so_far=<REDACTED_FLAG>
pos 44 -> 'c' steps=51064  flag_so_far=<REDACTED_FLAG>' steps=51064  flag_so_far=<REDACTED_FLAG>
FLAG: <REDACTED_FLAG>
final result: 0
verify result: 0 (0=granted)
```

### flag_recovery: Flag Retrieval (command 2)

The solver chews through the flag one character at a time. Watch the step count climb a consistent ~1061 each time a byte gets nailed: (~32 seconds, all pure Python.) Each position adds a clean jump — exactly the confirmation that the oracle behaves. The final } adds no steps over c: once the second-to-last byte is right there's nothing left to fail on, so the closing brace is "free" (and we already knew it from the flag format anyway). Moment of truth against the real binary: And the flag reads

```bash
echo "<REDACTED_FLAG>" | ./challenge
=== BCS CTF: Hypervisor Challenge ===
Enter flag:
[+] Access Granted! Flag verified successfully.
```

## Lessons Learned

- VMs-inside-VMs are a "peel the onion" recon exercise. A memset of a suspiciously round buffer (64 KiB ⇒ 16-bit address space) followed by a memcpy of embedded data screams bytecode interpreter — then check whether *the bytecode itself* re-implements the pattern one level down.
- A faithful emulator hands you free side channels. Instruction counts, register traces, and memory-access logs are trivial to instrument in a Python port and invisible/noisy against a live process. If a comparison loop might short-circuit, measure the work done before reversing a whole second ISA.
- Early-exit comparisons are a recurring vulnerability class. Architecturally this is the same bug as non-constant-time credential checks that enable real-world timing attacks. The fix in both cases: constant-work comparison so nothing (time, cycles, instructions) leaks how much of the guess was right
- Greedy character-by-character recovery wins whenever you have a monotonic oracle. "More correct byte at position N" ⇒ "better oracle score" means you solve an N-char secret in ~N × alphabet_size queries instead of alphabet_size^N.
- Emulator gotcha: get the small semantics right (byte- vs word-width rotate, divide-by-zero handling, which ops set which flags) — tiny mismatches silently desync your emulator from the binary after enough instructions.

## Source

- Repository: `hax1ng/bcs-ctf-2026`
- Path: `rev/hypervisor/README.md`
- Commit: `0fa033bed8311d2d33e6f1ba4046f641ceefeefe`
- URL: https://github.com/hax1ng/bcs-ctf-2026/blob/0fa033bed8311d2d33e6f1ba4046f641ceefeefe/rev/hypervisor/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
