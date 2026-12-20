# TryHackMe — Reversing ELF

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8455BA03EC8ECD2E`
> Repository: Aymwvn/CTF-Writeups
> Original path: reverse-engineering/thm_reversing-elf/README.md
> Source: https://github.com/Aymwvn/CTF-Writeups/blob/ab5c7caad986ebdfcc99c1677aea89f82f12d053/reverse-engineering/thm_reversing-elf/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** TryHackMe
**Difficulty:** beginner

## Description

No x anywhere in the permission bits — Linux refuses to execute it: Why this "worked": nothing was cracked here — chmod 777 sets -rwxrwxrwx (read/write/execute for owner, group, and everyone), which simply gives the kernel permission to execute the file at all. The flag was already hardcoded inside the binary, waiting to print the moment it was allowed to run. This crackme's real lesson: check file permissions before assuming a binary is broken or protected. Flag:

## Concept

No x anywhere in the permission bits — Linux refuses to execute it: Why this "worked": nothing was cracked here — chmod 777 sets -rwxrwxrwx (read/write/execute for owner, group, and everyone), which simply gives the kernel permission to execute the file at all. The flag was already hardcoded inside the binary, waiting to print the moment it was allowed to run. This crackme's real lesson: check file permissions before assuming a binary is broken or protected. Flag:

## Objective

No x anywhere in the permission bits — Linux refuses to execute it: Why this "worked": nothing was cracked here — chmod 777 sets -rwxrwxrwx (read/write/execute for owner, group, and everyone), which simply gives the kernel permission to execute the file at all. The flag was already hardcoded inside the binary, waiting to print the moment it was allowed to run. This crackme's real lesson: check file permissions before assuming a binary is broken or protected. Flag:

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 8/10 snippets parsed; none executed.

## Indicators

- Linux File Permissions · Static String Analysis · Base64 Decoding · GDB Runtime Debugging · x86-64 Calling Convention · Manual Disassembly Reading · radare2 Static Analysis · Two's

## Tools

gdb, strings, file, ghidra, radare2

## Phases

### analysis: 🧠 The Core Mental Model (read this first)

Reverse engineering beginner crackmes almost always follow one decision path. Internalizing this flowchart is more valuable long-term than memorizing any single crackme's solution:

Documented artifact:
Binary
  |
  v
file program          → confirms file type (ELF? stripped? architecture?)
  |
  v
strings program        → is the password/flag just sitting there in plaintext?
  |
  +--> found it? → done
  |
  no
  |
  v
Look for clues in the strings output:
  strcmp? check_password? encode? atoi?
  |
  +--> comparison function (strcmp/strncmp/memcmp)
  |        |
  |        v
  |       GDB breakpoint on that function → inspect registers at the moment of comparison
  |
  +--> complicated/branching logic
           |
           v
          Ghidra or radare2 → read the disassembly, understand the structure

### analysis: 🔓 Crackme 1 — Permissions, Not Cracking

No x anywhere in the permission bits — Linux refuses to execute it: Why this "worked": nothing was cracked here — chmod 777 sets -rwxrwxrwx (read/write/execute for owner, group, and everyone), which simply gives the kernel permission to execute the file at all. The flag was already hardcoded inside the binary, waiting to print the moment it was allowed to run. This crackme's real lesson: check file permissions before assuming a binary is broken or protected. Flag:

```bash
ls -l crackme1
# -rw-r--r-- 1 aymwvn aymwvn 16384 Aug 6 crackme1
```

### analysis: 🔓 Crackme 1 — Permissions, Not Cracking (command 2)

No x anywhere in the permission bits — Linux refuses to execute it: Why this "worked": nothing was cracked here — chmod 777 sets -rwxrwxrwx (read/write/execute for owner, group, and everyone), which simply gives the kernel permission to execute the file at all. The flag was already hardcoded inside the binary, waiting to print the moment it was allowed to run. This crackme's real lesson: check file permissions before assuming a binary is broken or protected. Flag:

```bash
./crackme1
# Permission denied
```

### analysis: 🔓 Crackme 1 — Permissions, Not Cracking (command 3)

No x anywhere in the permission bits — Linux refuses to execute it: Why this "worked": nothing was cracked here — chmod 777 sets -rwxrwxrwx (read/write/execute for owner, group, and everyone), which simply gives the kernel permission to execute the file at all. The flag was already hardcoded inside the binary, waiting to print the moment it was allowed to run. This crackme's real lesson: check file permissions before assuming a binary is broken or protected. Flag:

```bash
chmod 777 crackme1
./crackme1
```

### exploitation: 🔓 Crackme 2 — `strings` Solves It Directly

strings pulled the password straight out as plaintext: super_secret_password. Passed it as an argument: Why this worked: the developer stored the password as a plain string literal in the source code, which gets compiled directly into the binary's data section — completely unprotected. This is the most common beginner-level vulnerability in crackmes (and, honestly, in real hardcoded-credential findings during actual pentests too). Flag:

```bash
strings crackme2 | grep "password"
```

### exploitation: 🔓 Crackme 2 — `strings` Solves It Directly (command 2)

strings pulled the password straight out as plaintext: super_secret_password. Passed it as an argument: Why this worked: the developer stored the password as a plain string literal in the source code, which gets compiled directly into the binary's data section — completely unprotected. This is the most common beginner-level vulnerability in crackmes (and, honestly, in real hardcoded-credential findings during actual pentests too). Flag:

```bash
./crackme2 super_secret_password
```

### analysis: 🔓 Crackme 3 — Encoded, Not Encrypted

This time strings didn't show a clean password — it showed a block of text that *looked* random: Why this isn't "encrypted": the character set (A-Z, a-z, 0-9, +, /, and = padding at the end) is the exact signature of Base64 encoding — an encoding scheme, not encryption. Encoding is reversible with zero secret key needed; it's meant for safely transmitting binary-safe text, not for hiding anything from someone who recognizes the pattern. Decoded straight to the real password:

```bash
strings crackme3
```

**Expected:** f0r_y0ur_5ec0nd_le5son_unbase64_4ll_7h3_7h1ngs

### analysis: 🔓 Crackme 3 — Encoded, Not Encrypted (command 2)

This time strings didn't show a clean password — it showed a block of text that *looked* random: Why this isn't "encrypted": the character set (A-Z, a-z, 0-9, +, /, and = padding at the end) is the exact signature of Base64 encoding — an encoding scheme, not encryption. Encoding is reversible with zero secret key needed; it's meant for safely transmitting binary-safe text, not for hiding anything from someone who recognizes the pattern. Decoded straight to the real password:  

<REDACTED_SECRET> artifact:
ZjByX3kwdXJfNWVjMG5kX2xlNTVvbl9bmJhc2U2NF80bGxfN2gzX3h1bmc=

**Expected:** f0r_y0ur_5ec0nd_le5son_unbase64_4ll_7h3_7h1ngs

### analysis: 🔓 Crackme 3 — Encoded, Not Encrypted (command 3)

This time strings didn't show a clean password — it showed a block of text that *looked* random: Why this isn't "encrypted": the character set (A-Z, a-z, 0-9, +, /, and = padding at the end) is the exact signature of Base64 encoding — an encoding scheme, not encryption. Encoding is reversible with zero secret key needed; it's meant for safely transmitting binary-safe text, not for hiding anything from someone who recognizes the pattern. Decoded straight to the real password:

```bash
echo "ZjByX3kwdXJfNWVjMG5kX2xlNTVvbl9bmJhc2U2NF80bGxfN2gzX3h1bmc=" | base64 -d
```

**Expected:** f0r_y0ur_5ec0nd_le5son_unbase64_4ll_7h3_7h1ngs

### analysis: 🔓 Crackme 4 — GDB Breakpoints on `strcmp`

Why strings failed here: the password exists at runtime, but it's not stored as a static string the way Crackme2's was — meaning we need to catch it *while the program is running*, not by reading the file at rest. The clue: the presence of strcmp in the strings output. strcmp(string1, string2) compares two strings — somewhere in this binary, it's comparing our input against the real password. If we can freeze the program at the exact moment that comparison happens, both strings will be sitting i

```bash
strings crackme4
```

**Expected:** output.

### analysis: 🔓 Crackme 4 — GDB Breakpoints on `strcmp` (command 2)

Why strings failed here: the password exists at runtime, but it's not stored as a static string the way Crackme2's was — meaning we need to catch it *while the program is running*, not by reading the file at rest. The clue: the presence of strcmp in the strings output. strcmp(string1, string2) compares two strings — somewhere in this binary, it's comparing our input against the real password. If we can freeze the program at the exact moment that comparison happens, both strings will be sitting i

```bash
gdb ./crackme4
(gdb) break strcmp
(gdb) run test
```

**Expected:** output.

### analysis: 🔓 Crackme 4 — GDB Breakpoints on `strcmp` (command 3)

Why strings failed here: the password exists at runtime, but it's not stored as a static string the way Crackme2's was — meaning we need to catch it *while the program is running*, not by reading the file at rest. The clue: the presence of strcmp in the strings output. strcmp(string1, string2) compares two strings — somewhere in this binary, it's comparing our input against the real password. If we can freeze the program at the exact moment that comparison happens, both strings will be sitting i

```bash
(gdb) x/s $rdi    →  "my_m0r3_secur3_pwd"   (the real password)
(gdb) x/s $rsi    →  "test"                 (my throwaway input)
```

**Expected:** output.

## Lessons Learned

- Looking back across all 8, there's a clear escalation in technique, which is worth keeping in mind as a mental checklist for any future binary: The single biggest takeaway: always follow the decision flowchart at the top — file → strings → look for clues → escalate to GDB or radare2 only when needed
- Reaching for the heaviest tool first wastes time; matching the tool to what the binary is actually hiding is the real skill.

## Source

- Repository: `Aymwvn/CTF-Writeups`
- Path: `reverse-engineering/thm_reversing-elf/README.md`
- Commit: `ab5c7caad986ebdfcc99c1677aea89f82f12d053`
- URL: https://github.com/Aymwvn/CTF-Writeups/blob/ab5c7caad986ebdfcc99c1677aea89f82f12d053/reverse-engineering/thm_reversing-elf/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
