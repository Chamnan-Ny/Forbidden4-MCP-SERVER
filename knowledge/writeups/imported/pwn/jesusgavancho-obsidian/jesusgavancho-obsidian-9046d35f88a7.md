# The Art of Software Security Assessment

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BD114F89415D12D4`
> Repository: jesusgavancho/obsidian
> Original path: books/taossa.md
> Source: https://github.com/jesusgavancho/obsidian/blob/74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc/books/taossa.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Unknown
**Difficulty:** 

## Description

[ ] Part 1: Introduction to Software Security Assessment [x] Chapter 1: Software Vulnerability Fundamentals [ ] Chapter 2: Design Review [ ] Part 2: Software Vulnerabilities [ ] Memory Corruption [ ] Part 3: Software Vulnerabilities in Practice

## Concept

Bugs are errors, mistakes, or oversights in programs that result in unexpected and typically undesirable behavior. Vulnerabilities are specific flaws or oversights in a piece of software that allow attackers to do something maliciousexpose or alter sensitive information, disrupt or destroy a system, or take control of a computer system or program. Exploiting is the process of attacking a vulnerability in a program. Exploit is an external program or script to perform an attack. Security Policy defines a system's security, it is simple a list of what's allowed and what's forbidden. From this perspective, a violation of a software system's security occurs when the system's security policy is vi

## Objective

Reproduce the documented solution for The Art of Software Security Assessment and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Buffer Overflows
- Off-by-One Errors
- Heap Overflows

## Tools

john

## Phases

### analysis: Buffer Overflows

Buffer overflow is a software bug in which data copied to a location in memory exceeds the size of the reserved destination area. Stack overflows Stack overflows are buffer overflows in which the target buffer is located on the runtime program stack. Note: Usually, functions are called before main() to set up the environment for the process. For example, glibc Linux systems usually begin with a function named _start(), which calls _libc_start_main(), which in turn calls main(). Local variables n

Documented artifact:
+--------------------------------------------------+      _
       .---|   pointer to previous _EXCEPTION_REGISTRATION    |      |
       |   +--------------------------------------------------+      |
       |   |                 SEH handler #3                   |      |
       |   +--------------------------------------------------+      |    current stack frame
       |   |                                                  |      |
       |   +--------------------------------------------------+      |
       |   |                                                  |      |
       |   +--------------------------------------------------+      ^
       `-> |   pointer to previous _EXCEPTION_REGISTRATION    |---.
           +--------------------------------------------------+   |
           |                 SEH handler #2                   |   |
           +--------------------------------------------------+   |
           |

**Expected:** mov edi,edi ; placeholder added to ease runtime patching for system monitoring and debugging
push ebp
mov ebp,esp

### analysis: Off-by-One Errors

strlen() counts everything apart from \0. OSes running on Intel x86 machines are off-by-one exploitable. You can overwrite the least significant byte of the saved frame pointer. If the overwritten base pointer points to user-controllable data, program is pwned. Off-by-one can also overwrite adjacent variables.

Documented artifact:
int get\_user(char \*user)
{
	char buf[1024];
	if(strlen(user) > sizeof(buf))
		die("error: user string too long\n");
	strcpy(buf, user);
...
}

### analysis: Heap Overflows

malloc() memory is fetched and returned to the user. free() memory is deallocated => the system must mark it as free. This state information is stored inline, a block is returned to the user. Block Size of current block Size of previous block Whether the block is free or in use Some additional flags Standard attack technique: 1. Free blocks have pointers to next and previous blocks in the free chunks list. 2. When a block is freed, it is coalesced with adjacent blocks. 3. Merge: removes next chu

Documented artifact:
int unlink(ListElement *element) {

	ListElement *next = element->next;
	ListElement *prev = element->prev;

	next->prev = prev;
	prev->next = next;

	return 0;
}

**Expected:** returned to the user.

## Source

- Repository: `jesusgavancho/obsidian`
- Path: `books/taossa.md`
- Commit: `74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc`
- URL: https://github.com/jesusgavancho/obsidian/blob/74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc/books/taossa.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
