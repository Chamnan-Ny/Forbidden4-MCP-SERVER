---
id: ctf-reverse-anti-analysis-ctf-writeups-sigill-handler-for-execution-mode-switching-hack-lu-2015
name: CTF Reverse - Anti-Analysis CTF Writeups - SIGILL Handler for Execution Mode Switching (Hack.lu 2015)
description: Binaries may install SIGILL (illegal instruction) handlers to switch between x86 and x86-64 execution modes or implement custom opcode dispatch:
category: reverse
triggers: [sigill handler for execution mode switching hack.lu 2015, dynamic_analysis, reverse_engineering, ctf, reverse, anti-analysis, writeups, sigill, handler, execution]
tools: [gdb, strace]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: ljagiello-ctf-skills-ctf-reverse-anti-analysis-ctf-writeups-sigill-handler-for-e
source_type: technique
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# CTF Reverse - Anti-Analysis CTF Writeups - SIGILL Handler for Execution Mode Switching (Hack.lu 2015)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-ctf-reverse-anti-analysis-ctf-writeups-sigill-handler-for-execution-mode-switching-hack-l-d38a5ad.json` (`TECH-EEBF0E30E0264409`)
**Source validation:** `imported`

## When to use

- SIGILL Handler for Execution Mode Switching (Hack.lu 2015)
- dynamic_analysis
- reverse_engineering

## Steps

### 1. Recognize SIGILL Handler for Execution Mode Switching (Hack.lu 2015)

Binaries may install SIGILL (illegal instruction) handlers to switch between x86 and x86-64 execution modes or implement custom opcode dispatch:

### 2. SIGILL Handler for Execution Mode Switching (Hack.lu 2015)

Apply the documented sigill handler for execution mode switching (hack.lu 2015) technique with challenge-specific parameters and inspect the result.

```bash
// Signal handler decodes "illegal" instructions as custom opcodes
void sigill_handler(int sig, siginfo_t *info, void *ucontext) {
    ucontext_t *ctx = (ucontext_t *)ucontext;
    unsigned char *pc = (unsigned char *)ctx->uc_mcontext.gregs[REG_RIP];
    // Decode custom opcode from bytes at PC
    // Advance PC past the custom instruction
    ctx->uc_mcontext.gregs[REG_RIP] += opcode_length;
}
```

## Placeholders to review

`REG_RIP`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
