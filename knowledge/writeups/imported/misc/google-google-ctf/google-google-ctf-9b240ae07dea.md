# How Context Switching Works

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E179FAD98FC61D7E`
> Repository: google/google-ctf
> Original path: 2020/quals/sandbox-threading/attachments/threading/how_context_switching_works.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2020/quals/sandbox-threading/attachments/threading/how_context_switching_works.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2020
**Difficulty:** 

## Description

The information about a userland thread's state is stored in a POSIX structure called a ucontext_t. The contents of this structure are implementation-defined, but it stores all the information needed to descibe a thread, including its registers, program counter, and pointer to its stack.

## Concept

The information about a userland thread's state is stored in a POSIX structure called a ucontext_t. The contents of this structure are implementation-defined, but it stores all the information needed to descibe a thread, including its registers, program counter, and pointer to its stack.

## Objective

Reproduce the documented solution for How Context Switching Works and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Switching Contexts
- Suspension
- Incompatibility with pthread locking mechanisms

## Tools

gdb

## Phases

### analysis: Switching Contexts

POSIX provides a few functions for working with contexts. Notable functions include: getcontext: Save a snapshot of the current thread's registers, program counter, etc. into the specified context. If this context is loaded via setcontext, execution will pick up immediately after the getcontext call. setcontext: Load the specified context, and start executing it. This means the current native thread will no longer be doing whatever it was doing before; this function does not return. Instead, the

Documented artifact:
void swapcontext(ucontext_t* out, ucontext_t* in) {
    volatile bool first_pass_done = false;
    getcontext(out);
    if (!first_pass_done) {
        first_pass_done = true;
        setcontext(in);
    }
}

**Expected:** return.

### analysis: Suspension

Sometimes, the threading library has the opposite problem: it has too many pthreads and not enough userland threads to use them. When this occurs, the threading library needs to put that pthread to sleep. It does this with sigsuspend. The thread will stay suspended until the number of ready threads increases in the future (this can happen either because a new thread is created, or an existing thread is unblocked). When this occurs, one sleeping pthread will be awoken with a signal, and will swit

**Expected:** handle SIGUSR1 nostop noprint
handle SIGUSR2 nostop noprint

### analysis: Incompatibility with pthread locking mechanisms

This scheme is (somewhat) incompatible with other locking mechanisms. In particular, no other locking mechanism may be used both inside and outside of the threading library. Note that cout and cerr use locks. This means that if you add debugging prints inside the threading library, but also have prints outside the threading library, you might deadlock. Why? Well, consider the following ordering: You now have a deadlock between the guard and the stdout lock. Printing just outside the threading li

Documented artifact:
thread 1 calls cout << "foo" outside the library
thread 1 grabs the stdout lock
thread 2 calls sem.up();
thread 2 grabs the guard
thread 2 calls cout << "bar" inside the library
thread 2 waits on the stdout lock
thread 1 gets preempted
thread 1 waits on the guard

## Source

- Repository: `google/google-ctf`
- Path: `2020/quals/sandbox-threading/attachments/threading/how_context_switching_works.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2020/quals/sandbox-threading/attachments/threading/how_context_switching_works.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
