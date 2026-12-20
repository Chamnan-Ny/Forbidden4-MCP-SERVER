# ropsynth

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D310653B95DFAE52`
> Repository: pwning/public-writeup
> Original path: secconquals2016/ropsynth/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/secconquals2016/ropsynth/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Secconquals 2016
**Difficulty:** 

## Description

The ropsynth challenge prompted competitors to rapidly solve 5 randomized instances of the same ROP exploitation exercise. (It was not a single binary; it was a Python harness around a C tool that enforced that you play the challenge as intended). This exercise was to write an open/read/write ropchain, from a specific provided pool of gadgets. These gadgets were exactly the pop rdi/rsi/rdx & syscall & push rax you'd want, except that each gadget also popped additional values off the stack and asserted that they matched randomized constants (lightly obfuscated with random sub/add/xors). Here's an example of the pop rdx gadget from a particular instance: Because of the time-limits in the challenge harness, the only viable solution was to automate the generation of a suitable rop payload from the provided gadget buffers. (That is, assuming the challenge harness itself could not be exploited

## Concept

The ropsynth challenge prompted competitors to rapidly solve 5 randomized instances of the same ROP exploitation exercise. (It was not a single binary; it was a Python harness around a C tool that enforced that you play the challenge as intended). This exercise was to write an open/read/write ropchain, from a specific provided pool of gadgets. These gadgets were exactly the pop rdi/rsi/rdx & syscall & push rax you'd want, except that each gadget also popped additional values off the stack and asserted that they matched randomized constants (lightly obfuscated with random sub/add/xors). Here's an example of the pop rdx gadget from a particular instance: Because of the time-limits in the challenge harness, the only viable solution was to automate the generation of a suitable rop payload from the provided gadget buffers. (That is, assuming the challenge harness itself could not be exploited

## Objective

Reproduce the documented solution for ropsynth and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python

## Phases

### exploitation: Solution

Although the ROP buffer is randomized, it always has the gadgets you need to do: (Helpfully, the challenge provides an R/W buffer buf == 0x00a00000, which initially contains the filename you're supposed to read.) The checks that come after each gadget always take some randomized form of pop–add/sub/xor–cmp–je (and the pops only use registers that don't interfere with your syscalls), so parsing the asm to generate a value that passes the check is straightforward to do directly. That's about it. O

Documented artifact:
fd = open(buf, O_RDONLY)
nbytes = read(fd, buf, 100)
write(STDOUT_FILENO, buf, nbytes)
exit(0)

## Source

- Repository: `pwning/public-writeup`
- Path: `secconquals2016/ropsynth/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/secconquals2016/ropsynth/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
