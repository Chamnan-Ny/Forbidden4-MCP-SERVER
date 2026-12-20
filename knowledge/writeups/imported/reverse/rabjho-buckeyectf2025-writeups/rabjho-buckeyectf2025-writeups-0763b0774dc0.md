# Befuddled / Befucked

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D13FDA61FF49D2A6`
> Repository: Rabjho/BuckeyeCTF2025-Writeups
> Original path: rev-befuddled_befucked.md
> Source: https://github.com/Rabjho/BuckeyeCTF2025-Writeups/blob/9b93fe63c9d3ac2c6520fd15ca8eb9c1ee4f706f/rev-befuddled_befucked.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

We got this binary from another dimension! We're honestly not even sure how it was produced... Authors: fisher792, jm8 Category: rev Solves: 34 Decompiling the binary regularly reveals nothing of use. We try Ghidra, Cutter, Ida, Binja, all the usual suspects. Not one of them give anything really useful. Some give a main function, some give a handful of functions total, others give a lot. What is going on? And why does it look like a rop chain? None of this is making sense. By running strings on the binary we find NOPE!!!!!! and CORRECT!!!. Looks like its a flag checker then. Can we quickly use angr with the strings as constraints and one-shot the flag? Answer: No the simplest angr-script on

## Concept

We got this binary from another dimension! We're honestly not even sure how it was produced... Authors: fisher792, jm8 Category: rev Solves: 34 Decompiling the binary regularly reveals nothing of use. We try Ghidra, Cutter, Ida, Binja, all the usual suspects. Not one of them give anything really useful. Some give a main function, some give a handful of functions total, others give a lot. What is going on? And why does it look like a rop chain? None of this is making sense. By running strings on the binary we find NOPE!!!!!! and CORRECT!!!. Looks like its a flag checker then. Can we quickly use angr with the strings as constraints and one-shot the flag? Answer: No the simplest angr-script on

## Objective

Reproduce the documented solution for Befuddled / Befucked and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Befuddled
- Panic
- Neuron activation

## Tools

python, pwntools, gdb, checksec, strings, ghidra

## Phases

### analysis: Befuddled

We got this binary from another dimension! We're honestly not even sure how it was produced... Authors: fisher792, jm8 Category: rev Solves: 34 Decompiling the binary regularly reveals nothing of use. We try Ghidra, Cutter, Ida, Binja, all the usual suspects. Not one of them give anything really useful. Some give a main function, some give a handful of functions total, others give a lot. What is going on? And why does it look like a rop chain? None of this is making sense. By running strings on

```python
from pwn import *

elf = context.binary = ELF("befuddled", checksec=False)
context.log_level = 'info'

def start(argv=[], *a, **kw):
    if args.GDB:
        return gdb.debug(elf.path, gdbscript=gdbscript)
    elif args.REMOTE:
        return remote("address", 12345)
    else:
        return process(elf.path)

# b *0x40100f
# b *0x401092
# b *0x4010d4
# b *0x4011da

"""
b *0x4011a9
b *0x4011c2

b *0x401010
b *0x401093
b *0x4010d5
b *0x4011aa
b *0x4011c3
b *0x4011db
b *0x4012a0
b *0x4012bb
"""

# b *0x401238 sys_write
# b *0x401263 sys_read
# b *0x4012f9 sys_exit

"""
b *0x40116c
b *0x40100f
b *0x401092
b *0x4010d4
"""

gdbscript = '''
init-pwndbg
b *0x40129f
b *0x4011da
b *0x4012ba

b *0x4011c2
b *0x4011a9

b *0x401010
b *0x401093
b *0x4010d5
b *0x4011aa
b *0x4011c3
b *0x4011db
b *0x4012a0
b *0x4012bb

b *0x40100f
b *0x401092
b *0x4010d4
b *0x4011da

continue
c
c
c
c
c
c
c
c
c
c
c
c
c
c
c
c
'''.format(**locals())

io = start()

#key = b"\x6c\x33\x7d\x0a\x7d\x0a"
#key = b"\x6d\x70\x31\x6c\x61\x62\x6c\x33\x7d\x0a"
key = b"\x44\x6a\x6d\x50\x49\x6c\x65" + b"\x5f\x54\x68\x33" + b"\x5f\x75\x6e\x43\x30\x6d\x70\x31\x6c\x61\x62\x6c\x33\x7d\x0a"
#key = b"\x0a\x7d\x33\x6c\x62\x61\x6c\x31\x70\x6d"
#key += key

key = b"\x62\x63\x74\x66\x7b" + b"\x63\x30\x6d\x50\x49\x6c\x65" + b"\x5f\x54\x68\x33" + b"\x5f\x75\x6e\x43\x30\x6d\x70\x31\x6c\x61\x62\x6c\x33\x7d\x0a"

io.sendafter(b": ", key)

print(key)

io.interactive()
```

**Expected:** reveals nothing of use.

### analysis: Panic

We get 1, 2, then 3, then 4 bytes of nonsense. Panic sets in about here: Did the authors fix the challenge? Did we follow the same solution as before? Are we fucked? Until we after 6 total bytes of nonsense see a byte we love 0x7b, our beloved {, the ending of the beginning, now slightly less panicked. The next 4 bytes we can confirm with our test oracle are bctf as we expect. But, we're still left at <REDACTED_FLAG>. For thoroughness and torture of you, here is the script, now with even more c

```python
from pwn import *

elf = context.binary = ELF("befucked", checksec=False)
context.log_level = 'info'

def start(argv=[], *a, **kw):
    if args.GDB:
        return gdb.debug(elf.path, gdbscript=gdbscript)
    elif args.REMOTE:
        return remote("address", 12345)
    else:
        return process(elf.path)

# b *0x00401238 sys_write
# b *0x00401263 sys_read
# b *0x004012f9 sys_exit (presumed)

gdbscript = """
init-pwndbg
b *0x0040100f
b *0x00401010
b *0x00401092

b *0x00401093
b *0x004010d4

b *0x004010d5
b *0x004011a9
b *0x004011aa
b *0x004011c2
b *0x004011c3
b *0x004011da
b *0x004011db
b *0x0040129f

b *0x004012a0
b *0x004012ba
b *0x004012bb
b *0x00401404

continue
c
c
c
c
c
c
c
c
c
c
c
c
c
c
c
c
c
c
c
c
c
c
c
c
c
c
c
c
c
c
c
c
c
c

""".format(**locals())

io = start()

# Partial key
# key = b"\x62\x63\x74\x66\x7b" b"\x36\x35\x34\x33\x32\x31" b"\x77\x73" + b"\x32\x31" + b"\x7d\x0a"

key = b"\x62\x63\x74\x66\x7b" b"\x36\x35\x34\x33\x4d\x65" b"\x77\x73" + b"\x6b\x69" + b"\x7d\x0a"

io.sendafter(b": ", key)

print(key)

io.recvall()
```

### analysis: Neuron activation

The ws we know are two bytes away from the end, that fits with the flag ending in Mewski. Also maybe the flag starts with fuck like the challenge hints? A LLM-slop itertools-script and a short while later with looking for casing and leetspeak variants of all the unknown letters, we know that is not the case... Slop script, not for sore eyes: Okay so we try with love as that is probably more realistic ❤️. That's not it either ffs. Neither hate, help and so on.

```python
#!/usr/bin/env python3

import itertools
import os

from pwn import *

def generate_leet_char_variants(char):
    """Generate leet speak variants for a single character"""
    leet_map = {
        "a": ["a", "@", "4", "A"],
        "e": ["e", "3", "E", "&"],
        "i": ["i", "1", "!", "I"],
        "o": ["o", "0", "O"],
        "s": ["s", "5", "$", "S"],
        "t": ["t", "7", "T"],
        "l": ["l", "1", "L", "7", "2", "€", "|"],
        "g": ["g", "9", "G"],
        "b": ["b", "6", "B"],
        "z": ["z", "2", "Z"],
        "u": ["u", "U"],
        "c": ["c", "C", "(", "["],
        "k": ["k", "K"],
        "f": ["f", "F"],
        "m": ["m", "M"],
        "w": ["w", "W"],
        "n": ["n", "N"],
        "r": ["r", "R"],
        "d": ["d", "D"],
        "p": ["p", "P"],
        "v": ["v", "V"],
        "h": ["h", "H"],
        "j": ["j", "J"],
        "q": ["q", "Q"],
        "x": ["x", "X"],
        "y": ["y", "Y"],
    }

    char_lower = char.lower()
    if char_lower in leet_map:
        return leet_map[char_lower]
    else:
        return [char.lower(), char.upper()]

def test_flag(flag):
    """Test a flag against the binary"""
    try:
        p = process("./befucked", level="error")  # Suppress output
        p.recvuntil(b": ")
        p.sendline(flag.encode())

        response = p.recvall(timeout=1)
        p.close()

        return response
    except Exception:
        return b""

def main():
    # Template: <REDACTED_FLAG>
    # Known:    <REDACTED_FLAG>
    # So X positions are: f,u,c,k,M,e at positions 0-5, and s,k at positions 8-9

    # The known flag is: fuckMewski
    # Template positions: fuckMe ws ki
    # X positions:        012345    89

    known_flag = "fuckMewski"
    x_positions = [0, 1, 2, 3, 4, 5, 8, 9]  # positions of X in the template
    x_chars = [known_flag[i] for i in x_positions]  # ['f','u','c','k','M','e','s','k']

    print("[*] Original characters at X positions:", "".join(x_chars))
    print("[*] Generating variants for each position...")

    # Generate variants for each X position
    variants_per_position = []
    for i, char in enumerate(x_chars):
        variants = generate_leet_char_variants(char)
        variants_per_position.append(variants)
        print(
            f"    Position {x_positions[i]} ('{char}'): {len(variants)} variants {variants}"
        )

    # Calculate total combinations
    total = 1
    for variants in variants_per_position:
        total *= len(variants)

    print(f"\n[*] Total combinations to test: {total:,}")

    if total > 50000:
        print("[!] Warning: Large number of combinations. Consider reducing variants.")
        response = input("Continue? (y/n): ")
        if response.lower() != "y":
            return

    print("[*] Starting brute force attack...\n")

    count = 0
    start_time = time.time()

    # Generate all combinations
    for combo in itertools.product(*variants_per_position):
        count += 1

        # Construct the flag
        # Template: <REDACTED_FLAG>
        # Positions: 012345  89
        flag_chars = list("fuckMewski")
        for i, new_char in enumerate(combo):
            flag_chars[x_positions[i]] = new_char

        flag = "<REDACTED_FLAG>"

        if count % 500 == 0 or count  0 else 0
            print(
                f"[*] {count:,}/{total:,} ({count / total * 100:.1f}%) - {rate:.0f}/sec - Current: {flag}"
            )

        response = test_flag(flag)

        # Check for success indicator
        if b"NOPE" not in response:
            print(f"\n[+] SUCCESS! Found correct flag: {flag}")
            print(f"[+] Response: {response}")
            return flag

        # Check for any other interesting responses (optional debugging)
        elif (
            response and len(response.strip()) > 5 and count <= 20
        ):  # Only show first few for debugging
            print(f"[?] Response for {flag}: {response}")

    elapsed = time.time() - start_time
    print(
        f"\n[*] Completed {total:,} attempts in {elapsed:.1f} seconds ({count / elapsed:.0f} attempts/sec)"
    )
    print("[-] No success found in tested variants.")
    return None

if __name__ == "__main__":
    import time

    # Test if binary exists first
    if not os.path.exists("./befucked"):
        print("[!] Binary './befucked' not found!")
        print("[!] Make sure the binary is in the current directory")
        exit(1)

    print("[*] Testing basic connectivity with original flag...")
    test_response = test_flag("<REDACTED_FLAG>")
    print(f"[*] Response to original flag: {test_response}")
    if b"Correct!!!" in test_response:
        print("[!] Original flag is already correct!")

    print()

    result = main()
    if result:
        print(f"\n[+] Found working flag: {result}")
    else:
        print("\n[-] No working flag found in variants tested")
```

## Source

- Repository: `Rabjho/BuckeyeCTF2025-Writeups`
- Path: `rev-befuddled_befucked.md`
- Commit: `9b93fe63c9d3ac2c6520fd15ca8eb9c1ee4f706f`
- URL: https://github.com/Rabjho/BuckeyeCTF2025-Writeups/blob/9b93fe63c9d3ac2c6520fd15ca8eb9c1ee4f706f/rev-befuddled_befucked.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
