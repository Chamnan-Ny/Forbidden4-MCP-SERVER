# Daybook

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-18DDA2E4D95CADEC`
> Repository: hax1ng/null-origin-ctf-2026
> Original path: crypto/daybook/README.md
> Source: https://github.com/hax1ng/null-origin-ctf-2026/blob/57584281593077d9fa43d9607d8e3ee7b9d4030a/crypto/daybook/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

A daybook is what you keep when you do not trust your memory of the day. This one stops mid-sentence. Stage 07-daybook of the Null Origin crypto chain. What you get: A core dump is a frozen photograph of a program's memory. The original daybook binary is missing, but anything it had loaded, generated, or was processing at the crash is still in the dump. That fits the flavor text: the process stopped, but its memory of the day survived. (daybook.sealed turns out to be a red herring — everything needed is in the core.)

## Concept

Reproduce the documented solution for Daybook and recover the flag.

## Objective

Reproduce the documented solution for Daybook and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- Initial Analysis
- The Vulnerability / Core Concept
- Exploitation

## Tools

python, objdump, strings, file

## Phases

### analysis: Initial Analysis

The reflex — strings / grep — finds flags, but they're all bait: So inspect the memory layout instead. readelf -l core.5711 shows two interesting regions: The first is an enormous writable allocation full of neat 64-byte journal records: The second is readable, writable and executable. Normal data doesn't need execute permission, so this is runtime-generated (JIT) machine code — the cipher the program built for itself.

```bash
grep -aob 'Null0rigin{' core.5711
196624:Null0rigin{
138050704:Null0rigin{
...
```

**Expected:** offset 0x00030000  VA 0x7f3294000000  size 0x19001000  RW    <- huge data arena
offset 0x19031000  VA 0x7f32ad001000  size 0x10000     RWE   <- JIT code!
...
ENT 0031ffff  q=eb59  p=fda5  ref=32f6ab\n

### analysis: The Vulnerability / Core Concept

Three pieces of the crashed process line up perfectly: 1. The ciphertext is pasted into the journal. Splitting the big arena into 64-byte records and scanning for the longest run that *isn't* the normal text format reveals a binary payload spanning records 0x320000..0x3203c1: The last 16 bytes are an authentication tag; the remaining 61,504 bytes are 61504 / 16 = 3844 cipher blocks — a clean block count, confirming we found the intended ciphertext. 2. The cipher is a reversible keystream. Disass

```python
arena = 0x30000
start = arena + 0x320000 * 64 + 16   # 0x0c830010
end   = arena + 0x3203c1 * 64 + 32   # 0x0c83f060
payload = core[start:end]            # 61,520 bytes
```

**Expected:** for each 16-byte block:
    state  = permutation(state)
    output = input XOR state[0:16]
...
4a 52 4e 4c ff ff ff ff 55 54 52 41 49 54 45 52
J  R  N  L              U  T  R  A  I  T  E  R

### exploitation: Exploitation

The permutation uses only reversible ops (XOR, rotations, boolean combos), so one inverse round undoes it exactly. inv.c implements the inverse rounds; solve.py maps the JIT bytes as executable memory, reverses the state via inv.so, and calls the recovered stream routine. The decrypted data is a stream of proper JRNL entries (see daybook.plain); the flag repeats across them, so it's not an accidental string. Note: core.5711 (401 MB) is the challenge's intrinsic data file and is too large to incl

```bash
gcc -shared -fPIC -O3 -o inv.so inv.c
python3 solve.py          # needs core.5711 in the working directory
day 1. the index went out this morning. three words on the notice.
day 2. the register is the wrong shape and I am leaving it that way.
day 3. not a confession. a specification. each flaw chosen and sized.
day 4. 
day 5. stage 03 -- the bench notes are on the wire, not in any file
...
```

## Lessons Learned

- A core dump is a crime scene with everything left in place. Ciphertext,
- RWE memory screams JIT. Writable *and* executable mappings are almost
- Reversible permutations run backwards. If every round op is invertible
- grep is not reverse engineering. The plaintext decoys were there to

## Source

- Repository: `hax1ng/null-origin-ctf-2026`
- Path: `crypto/daybook/README.md`
- Commit: `57584281593077d9fa43d9607d8e3ee7b9d4030a`
- URL: https://github.com/hax1ng/null-origin-ctf-2026/blob/57584281593077d9fa43d9607d8e3ee7b9d4030a/crypto/daybook/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
