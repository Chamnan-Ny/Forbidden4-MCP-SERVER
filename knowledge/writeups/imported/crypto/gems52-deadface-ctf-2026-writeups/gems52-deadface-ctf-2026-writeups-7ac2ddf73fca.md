# Dangerous Capability

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-34EB52F608498621`
> Repository: Gems52/deadface-ctf-2026-writeups
> Original path: writeups/privilege-escalation/dangerous-capability.md
> Source: https://github.com/Gems52/deadface-ctf-2026-writeups/blob/ea9f891a7b86244656e60ddbad81cf3c8d8fe231/writeups/privilege-escalation/dangerous-capability.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Another privilege-escalation step on the same charon box. A "crypto tooling" binary left lying around was granted a Linux capability it should never have had. The task is to abuse that capability to become the next user in the chain and read their flag. Note from the challenge: charon is disposable, every web-shell session is a fresh copy of the box, so each flag must be grabbed as it is found. What is a Linux capability? Traditionally, Linux split the world into "root" (which can do anything) and "everyone else". Capabilities break root's power down into small, individually grantable pieces, for example cap_net_bind_service lets a program bind to a low-numbered network port without being fully root. cap_setuid specifically lets a program change its own user ID to *any* user, effectively a scoped-down version of root that only applies to the ability to "become someone else".

## Concept

Reproduce the documented solution for Dangerous Capability and recover the flag.

## Objective

Reproduce the documented solution for Dangerous Capability and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- Step 1: Find the binary with the dangerous capability
- Step 2: Try the binary, and hit a dead end with guessing
- Step 3: Trace its actual system calls
- Step 3: Trace its actual system calls (command 2)

## Tools

python, file, strace

## Phases

### analysis: Step 1: Find the binary with the dangerous capability

This single binary is explicitly allowed to call the setuid() system call to become a different user, something normal programs cannot do.

```bash
getcap -r / 2>/dev/null
# /opt/crypto/cryptctl cap_setuid=ep
```

### analysis: Step 2: Try the binary, and hit a dead end with guessing

Running the binary just printed: Many reasonable guesses were tried to influence which identity it assumes: environment variables like USER, LOGNAME, SUDO_USER, command-line arguments like --user root, renaming the binary (some programs behave differently depending on the name they were invoked as, like BusyBox). None of it changed the output. At this point, guessing blindly stops being efficient.

**Expected:** [cryptctl] assuming the crypto service identity.

### analysis: Step 3: Trace its actual system calls

Instead of continuing to guess, the next step was to watch exactly what the binary does at the syscall level. Since strace was not installed on the box, a very small syscall tracer was written in Python using the ptrace() system call directly via ctypes (the same underlying mechanism strace itself is built on): The output showed, immediately and unambiguously, the exact system call the binary makes: Beginner tip: 0x3ee is hexadecimal. Converting to decimal: 0x3ee = 1006. Checking /etc/passwd, UI

```bash
python3 /tmp/minitrace.py /opt/crypto/cryptctl
```

**Expected:** output showed, immediately and unambiguously, the exact system call the binary makes: Beginner tip: 0x3ee is hexadecimal.

### analysis: Step 3: Trace its actual system calls (command 2)

Instead of continuing to guess, the next step was to watch exactly what the binary does at the syscall level. Since strace was not installed on the box, a very small syscall tracer was written in Python using the ptrace() system call directly via ctypes (the same underlying mechanism strace itself is built on): The output showed, immediately and unambiguously, the exact system call the binary makes: Beginner tip: 0x3ee is hexadecimal. Converting to decimal: 0x3ee = 1006. Checking /etc/passwd, UI

Documented artifact:
>>> setuid(rdi=0x3ee, rsi=0x0, rdx=0x0)
<<< setuid returned 0

**Expected:** output showed, immediately and unambiguously, the exact system call the binary makes: Beginner tip: 0x3ee is hexadecimal.

### flag_recovery: Step 4: Use the capability and read the flag

Because the binary was about to switch the shell to the spookyboi identity, the next step was simply to run it and then read that user's flag file directly:

```bash
/opt/crypto/cryptctl
cat /home/spookyboi/flag.txt
```

### flag_recovery: Step 4: Use the capability and read the flag (command 2)

Because the binary was about to switch the shell to the spookyboi identity, the next step was simply to run it and then read that user's flag file directly:

Documented artifact:

### flag_recovery: Flag

← Back to index

Documented artifact:

## Source

- Repository: `Gems52/deadface-ctf-2026-writeups`
- Path: `writeups/privilege-escalation/dangerous-capability.md`
- Commit: `ea9f891a7b86244656e60ddbad81cf3c8d8fe231`
- URL: https://github.com/Gems52/deadface-ctf-2026-writeups/blob/ea9f891a7b86244656e60ddbad81cf3c8d8fe231/writeups/privilege-escalation/dangerous-capability.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
