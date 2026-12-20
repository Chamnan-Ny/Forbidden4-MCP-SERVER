# Quizploit

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0DA88D48BBFD0114`
> Repository: La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC
> Original path: Binary Exploitation/quizploit.md
> Source: https://github.com/La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC/blob/d7983165cb1784b022a2faaf485b62fcc30280e2/Binary%20Exploitation/quizploit.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Unknown
**Difficulty:** 

## Description

Solve the quiz. The challenge provides a C source file and a compiled ELF binary. Instead of exploiting the binary directly, the remote service asks a series of questions about the binary’s properties and potential vulnerabilities. The quiz contains 0xD (13) questions, which must all be answered correctly to receive the flag.

## Concept

The provided source code is: Important observations: The binary contains three functions: win(), vuln(), and main() main() calls vuln() win() is never called fgets() reads 0x90 bytes into a 0x15-byte buffer, creating a buffer overflow vulnerability

## Objective

Reproduce the documented solution for Quizploit and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Initial Analysis
- Binary Inspection
- Q1 — Architecture
- Q2 — Linking Type

## Tools

checksec, objdump, file

## Phases

### analysis: Initial Analysis

The provided source code is: Important observations: The binary contains three functions: win(), vuln(), and main() main() calls vuln() win() is never called fgets() reads 0x90 bytes into a 0x15-byte buffer, creating a buffer overflow vulnerability

```c
#include 
#include 

void win(){
        system("cat flag.txt");
}

void vuln(){
        char buffer[0x15] = {0};
        fprintf(stdout, "\nEnter payload: ");
        fgets(buffer, 0x90, stdin);
}

void main(){
        vuln();
}
```

### analysis: Binary Inspection

Run the following commands to inspect the binary: These reveal the binary characteristics needed to answer the quiz.

```bash
file vuln
checksec --file=vuln
objdump -d vuln
```

**Expected:** reveal the binary characteristics needed to answer the quiz.

### analysis: Q1 — Architecture

Command: Output shows: Answer:

```bash
file vuln
```

**Expected:** ELF 64-bit LSB executable, x86-64
...
64-bit

### analysis: Q2 — Linking Type

The program uses standard library functions (fprintf, fgets, system), which come from libc. Since no -static flag was used during compilation, the binary is:

**Expected:** dynamic

### analysis: Q3 — Stripped or Not

The binary contains symbol names like win, vuln, and main. Therefore:

**Expected:** not stripped

### analysis: Q4 — Buffer Size

From the source: Answer:

**Expected:** char buffer[0x15];
...
0x15

### analysis: Q5 — Bytes Read by fgets

Answer:

**Expected:** fgets(buffer, 0x90, stdin);
...
0x90

### analysis: Q6 — Is There a Buffer Overflow?

The program reads 0x90 bytes into a 0x15-byte buffer, which allows overwriting stack memory. Answer:

**Expected:** yes

### analysis: Q7 — Function Causing the Overflow

The unsafe input function is:

**Expected:** fgets

### analysis: Q8 — Unused Function

The win() function exists but is never called in the program. Answer:

**Expected:** win

### exploitation: Q9 — Exploitation Type

The vulnerability allows overwriting stack memory and control flow. Answer:

**Expected:** buffer overflow

### analysis: Q10 — Maximum Overflow Size

Subtract buffer size from input size: Answer:

Documented artifact:
0x90 - 0x15 = 0x7B

**Expected:** 0x7B

## Lessons Learned

- Understanding binary protections is critical for exploitation.
- Static analysis tools like file, checksec, and objdump reveal useful binary metadata.
- Even small programs can contain exploitable vulnerabilities such as stack buffer overflows.
- Hidden functions like win() are commonly used in CTF challenges for ret2win-style exploits.

## Source

- Repository: `La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC`
- Path: `Binary Exploitation/quizploit.md`
- Commit: `d7983165cb1784b022a2faaf485b62fcc30280e2`
- URL: https://github.com/La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC/blob/d7983165cb1784b022a2faaf485b62fcc30280e2/Binary%20Exploitation/quizploit.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
