# Exploiting over Sockets

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0A31F40E65254E49`
> Repository: ir0nstone/cybersec-notes
> Original path: binexp/stack/exploiting-over-sockets/README.md
> Source: https://github.com/ir0nstone/cybersec-notes/blob/9606cbb4d8cbef2cc7f33cc85e3391d218e576fa/binexp/stack/exploiting-over-sockets/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** Unknown
**Difficulty:** 

## Description

File Descriptors are integers that represent conections to sockets or files or whatever you're connecting to. In Unix systems, there are 3 main file descriptors \(often abbreviated fd\) for each application: These are, as shown above, standard input, output and error. You've probably used them before yourself, for example to hide errors when running commands: Here you're piping stderr to /dev/null, which is the same principle.

## Concept

File Descriptors are integers that represent conections to sockets or files or whatever you're connecting to. In Unix systems, there are 3 main file descriptors \(often abbreviated fd\) for each application: These are, as shown above, standard input, output and error. You've probably used them before yourself, for example to hide errors when running commands: Here you're piping stderr to /dev/null, which is the same principle.

## Objective

Reproduce the documented solution for Exploiting over Sockets and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- File Descriptors and Sockets
- File Descriptors and Sockets (command 2)

## Tools

socat, python, file

## Phases

### analysis: File Descriptors and Sockets

Many binaries in CTFs use programs such as socat to redirect stdin and stdout \(and sometimes stderr\) to the user when they connect. These are super simple and often require no more than a replacement of With the line Others, however, implement their own socket programming in C. In these scenarios, stdin and stdout may not be shown back to the user. The reason for this is every new connection has a different fd. If you listen in C, since fd 0-2 is reserved, the listening socket will often be as

```python
p = process()
```

**Expected:** shown back to the user.

### analysis: File Descriptors and Sockets (command 2)

Many binaries in CTFs use programs such as socat to redirect stdin and stdout \(and sometimes stderr\) to the user when they connect. These are super simple and often require no more than a replacement of With the line Others, however, implement their own socket programming in C. In these scenarios, stdin and stdout may not be shown back to the user. The reason for this is every new connection has a different fd. If you listen in C, since fd 0-2 is reserved, the listening socket will often be as

```python
p = remote(host, port)
```

**Expected:** shown back to the user.

## Source

- Repository: `ir0nstone/cybersec-notes`
- Path: `binexp/stack/exploiting-over-sockets/README.md`
- Commit: `9606cbb4d8cbef2cc7f33cc85e3391d218e576fa`
- URL: https://github.com/ir0nstone/cybersec-notes/blob/9606cbb4d8cbef2cc7f33cc85e3391d218e576fa/binexp/stack/exploiting-over-sockets/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
