# PWNlemetry

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D2D5040227A92E1C`
> Repository: WuerthPhoenix/wpctf2025
> Original path: challenges/pwn/medium/pwnlemetry/walkthrough.md
> Source: https://github.com/WuerthPhoenix/wpctf2025/blob/8dfbc16c6dcc43976fcd225208d5e466def5781a/challenges/pwn/medium/pwnlemetry/walkthrough.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Wpctf 2025
**Difficulty:** 

## Description

The challenge binary is a telemetry agent that can run in either client or server mode. The client collects system information and sends it to the server, which stores the data. The information is collected through a text-based connection. Various commands can be sent to the server: REGISTER: register a new host to the service UPDATE: add a new data point for a registered host EDIT: modify the hostname of a registered host VIEW: inspect the data for a registered host DUMP: retrieve the list of all registered hosts and their data PING: pong

## Concept

The challenge binary is a telemetry agent that can run in either client or server mode. The client collects system information and sends it to the server, which stores the data. The information is collected through a text-based connection. Various commands can be sent to the server: REGISTER: register a new host to the service UPDATE: add a new data point for a registered host EDIT: modify the hostname of a registered host VIEW: inspect the data for a registered host DUMP: retrieve the list of all registered hosts and their data PING: pong

## Objective

Reproduce the documented solution for PWNlemetry and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Quick root-cause summary
- Quick root-cause summary (command 2)
- Quick root-cause summary (command 3)

## Tools

pwntools, checksec, ghidra

## Phases

### analysis: Quick root-cause summary

Using the checksec utility from pwntools, we can start to understand what we are analyzing: The binary is a 64-bit ELF compiled without PIE, with full RELRO and stack canaries enabled. The lack of PIE means that the binary and its functions will be loaded at a fixed address, which simplifies exploitation. Using tools like Ghidra to decompile and analyze binaries, we can start understanding the functionalities of it. Diving into the code, we can spot the monitors global variable, probably used to

```bash
checksec pwnlemetry
    Arch:       amd64-64-little
    RELRO:      Full RELRO
    Stack:      Canary found
    NX:         NX enabled
    PIE:        No PIE (0x400000)
    SHSTK:      Enabled
    IBT:        Enabled
    Stripped:   No
```

### analysis: Quick root-cause summary (command 2)

Using the checksec utility from pwntools, we can start to understand what we are analyzing: The binary is a 64-bit ELF compiled without PIE, with full RELRO and stack canaries enabled. The lack of PIE means that the binary and its functions will be loaded at a fixed address, which simplifies exploitation. Using tools like Ghidra to decompile and analyze binaries, we can start understanding the functionalities of it. Diving into the code, we can spot the monitors global variable, probably used to

```c
struct monitor {
  char hostname[64];              // hostname
  void (*fn)(char *,
             struct monitor *);   // function pointer
  char token[32];                 // registration token (hex)
  double field1;                  // data
  double field2;                  // data
};
```

### analysis: Quick root-cause summary (command 3)

Using the checksec utility from pwntools, we can start to understand what we are analyzing: The binary is a 64-bit ELF compiled without PIE, with full RELRO and stack canaries enabled. The lack of PIE means that the binary and its functions will be loaded at a fixed address, which simplifies exploitation. Using tools like Ghidra to decompile and analyze binaries, we can start understanding the functionalities of it. Diving into the code, we can spot the monitors global variable, probably used to

```c
void get_host_view(char *buf, struct Host *h);
```

## Source

- Repository: `WuerthPhoenix/wpctf2025`
- Path: `challenges/pwn/medium/pwnlemetry/walkthrough.md`
- Commit: `8dfbc16c6dcc43976fcd225208d5e466def5781a`
- URL: https://github.com/WuerthPhoenix/wpctf2025/blob/8dfbc16c6dcc43976fcd225208d5e466def5781a/challenges/pwn/medium/pwnlemetry/walkthrough.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
