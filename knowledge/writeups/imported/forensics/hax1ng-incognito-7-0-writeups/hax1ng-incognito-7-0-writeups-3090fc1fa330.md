# 7 8 8.1 10 11

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6155D46358C98FF6`
> Repository: hax1ng/Incognito-7.0-Writeups
> Original path: forensics/Seven_Eight_81_10_11/7_8_8.1_10_11_writeup.md
> Source: https://github.com/hax1ng/Incognito-7.0-Writeups/blob/a5bcd4851cd6ec9cf7ba505d371c786f09d6c92c/forensics/Seven_Eight_81_10_11/7_8_8.1_10_11_writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `malware_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

A password-protected RAR archive hides a Windows PE binary with a subtly corrupted PE header. The flag is XOR-encoded with key 0x5A ('Z') and buried at offset 2671 inside the binary, stored as 64-bit immediate values across a series of MOV instructions. XOR the whole binary with 0x5A, search for IIITL{, and read the flag character by character out of the disassembly.

## Concept

Reproduce the documented solution for 7 8 8.1 10 11 and recover the flag.

## Objective

Reproduce the documented solution for 7 8 8.1 10 11 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 4/4 snippets parsed; none executed.

## Indicators

- Initial Recon
- The Vulnerability / Trick
- The Vulnerability / Trick (command 2)
- Building the Exploit

## Tools

python, strings, file, hashcat, john

## Phases

### recon: Initial Recon

Right away, file tells us what we're dealing with: Running rar2john to extract the hash confirms this is a RAR5 archive with full AES-256 header encryption — meaning even the file list inside is encrypted. We can't peek at what's inside without the password. The hash looks like: The $15$ means PBKDF2-SHA256 with 2^15 = 32768 iterations. On CPU-only hardware (no GPU), that's brutally slow — about 50 hashes/second against rockyou.txt. At 14.3 million entries, that's roughly 80 hours. Not great.

**Expected:** Protected.rar: RAR archive data, v5, os: Windows
...
Protected.rar:$rar5$16$1cf5ec451567e3b68118b39088a0b26f$15$...

### analysis: The Vulnerability / Trick

There are actually three tricks layered on top of each other here: Trick 1: The RAR password This is where we burned the most time. After 3+ hours of john and hashcat against rockyou.txt, plus over 1,000 manual guesses (Windows codenames, malware names, CVE numbers, CTF keywords, leet-speak variations, you name it) — nothing. Extract the hash with rar2john: Run hashcat with mode -m 13000 (RAR5) against a common wordlist: On GPU hardware this runs at thousands of hashes/second versus the ~50/s on

```bash
hashcat -m 13000 hash.txt rockyou.txt
```

**Expected:** $ rar2john Protected.rar
Protected.rar:$rar5$16$1cf5ec451567e3b68118b39088a0b26f$15$00000000000000000000000000000000$8$d7eab0fad1480355
...
$rar5$16$1cf5ec451567e3b68118b39088a0b26f$15$00000000...$8$d7eab0fad1480355:MyP@ssw0rd!
...
ads2.bin: DOS executable (COM)
...
00000030: 0000 0000 0000 0000 0000 0000 8000 0000  ................
00000080: 0050 4500 0064 8613 ...
...
ads2.bin: PE32+ executable (console) x86-64, for MS Windows
...
Flag found at offset 2671

### analysis: The Vulnerability / Trick (command 2)

There are actually three tricks layered on top of each other here: Trick 1: The RAR password This is where we burned the most time. After 3+ hours of john and hashcat against rockyou.txt, plus over 1,000 manual guesses (Windows codenames, malware names, CVE numbers, CTF keywords, leet-speak variations, you name it) — nothing. Extract the hash with rar2john: Run hashcat with mode -m 13000 (RAR5) against a common wordlist: On GPU hardware this runs at thousands of hashes/second versus the ~50/s on

```bash
7z x Protected.rar -p"MyP@ssw0rd!" -o./extracted
```

**Expected:** $ rar2john Protected.rar
Protected.rar:$rar5$16$1cf5ec451567e3b68118b39088a0b26f$15$00000000000000000000000000000000$8$d7eab0fad1480355
...
$rar5$16$1cf5ec451567e3b68118b39088a0b26f$15$00000000...$8$d7eab0fad1480355:MyP@ssw0rd!
...
ads2.bin: DOS executable (COM)
...
00000030: 0000 0000 0000 0000 0000 0000 8000 0000  ................
00000080: 0050 4500 0064 8613 ...
...
ads2.bin: PE32+ executable (console) x86-64, for MS Windows
...
Flag found at offset 2671

### exploitation: Building the Exploit

Once you have the extracted binary, the solve is a short Python script: The XOR gives us IIITL{4n immediately, then the bytes get noisy because x86-64 MOV rax, imm64 instructions (48 b8) and MOV rdx, imm64 instructions (48 ba) are interleaved between the 8-byte chunks of flag data. The binary stores the flag in groups of 8 characters as 64-bit immediate values: Offset 2671–2678: IIITL{4n (XOR-encoded) Offset 2679–2680: 48 ba — MOV rdx, imm64 opcode prefix Offset 2681–2688: d_Y0u_Th (XOR-encoded

```python
with open('ads2.bin', 'rb') as f:
    data = f.read()

# XOR the entire binary with 0x5A
key = 0x5A
xored = bytes([b ^ key for b in data])

# Search for the flag prefix
idx = xored.find(b'IIITL{')
print(f'Flag prefix at offset: {idx}')  # -> 2671

# Find the closing brace to know where the flag ends
# Note: the flag is interleaved with x86-64 instruction bytes
# Read the flag chars by understanding the MOV imm64 structure
```

**Expected:** gives us IIITL{4n immediately, then the bytes get noisy because x86-64 MOV rax, imm64 instructions (48 b8) and MOV rdx, imm64 instructions (48 ba) are interleaved between the 8-byte chunks of flag data.

### analysis: Running It

From there, tracing through the MOV instruction structure (or just knowing the flag from flag.txt):

```bash
python3 -c "
data = open('ads2.bin','rb').read()
xored = bytes([b^0x5A for b in data])
idx = xored.find(b'IIITL{')
print(f'Offset: {idx}')
print('Prefix:', xored[idx:idx+8])
"
Offset: 2671
Prefix: b'IIITL{4n'
```

### analysis: Running It (command 2)

From there, tracing through the MOV instruction structure (or just knowing the flag from flag.txt):

Documented artifact:

## Lessons Learned

- The PE off-by-one: A single wrong byte in e_lfanew is enough to fool automated tools and casual analysts.
- When file says something unexpected about a large binary — especially one named like an executable — always sanity check the MZ header manually.
- The PE signature location at 0x3C is the first thing to verify.
- ADS as a filename hint: ads2.bin is a winking reference to NTFS Alternate Data Streams, a classic forensics/malware technique for hiding files in plain sight.
- If you see "ADS" in a forensics challenge filename, the author is probably nudging you toward data hiding concepts.
- Single-byte XOR is everywhere: Before reaching for complex decryption, always try XOR with every byte value (0x00–0xFF) and scan for known-plaintext patterns like IIITL{ or flag.

## Source

- Repository: `hax1ng/Incognito-7.0-Writeups`
- Path: `forensics/Seven_Eight_81_10_11/7_8_8.1_10_11_writeup.md`
- Commit: `a5bcd4851cd6ec9cf7ba505d371c786f09d6c92c`
- URL: https://github.com/hax1ng/Incognito-7.0-Writeups/blob/a5bcd4851cd6ec9cf7ba505d371c786f09d6c92c/forensics/Seven_Eight_81_10_11/7_8_8.1_10_11_writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
