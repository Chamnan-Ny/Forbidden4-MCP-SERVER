# CTF Pwn - MCP Server Integration - IDA / Ghidra MCP for Exploit Development

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-22369A9F469BB6DB`
> Repository: ljagiello/ctf-skills
> Original path: ctf-pwn/tools-mcp.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/tools-mcp.md#windbg-mcp-windows-crash-dumps-live-kernel-debugging
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Repository: https://github.com/svnscha/mcp-windbg (MIT). Bridges WinDbg's cdb.exe (user mode) and kd.exe (kernel mode) to the agent, so dump triage, live breakpoint-driven exploitation, and kernel debugging all run as tool calls.

## Concept

Repository: https://github.com/svnscha/mcp-windbg (MIT). Bridges WinDbg's cdb.exe (user mode) and kd.exe (kernel mode) to the agent, so dump triage, live breakpoint-driven exploitation, and kernel debugging all run as tool calls.

## Objective

Apply the documented WinDbg MCP (Windows Crash Dumps, Live & Kernel Debugging) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- Repository: https://github.com/svnscha/mcp-windbg (MIT). Bridges WinDbg's cdb.exe (user mode) and kd.exe (kernel mode) to the agent, so dump triage, live breakpoint-driven exploita
- WinDbg MCP (Windows Crash Dumps, Live & Kernel Debugging)
- Use the decompiler MCP servers from ../ctf-reverse/tools-mcp.md to find and understand the vulnerability before writing the exploit — pseudocode first, assembly only when it fails
- IDA / Ghidra MCP for Exploit Development

## Tools

file

## Phases

### analysis: Recognize IDA / Ghidra MCP for Exploit Development

Use the decompiler MCP servers from ../ctf-reverse/tools-mcp.md to find and understand the vulnerability before writing the exploit — pseudocode first, assembly only when it fails (same golden rule).

### exploitation: IDA / Ghidra MCP for Exploit Development

Apply the documented ida / ghidra mcp for exploit development technique with challenge-specific parameters and inspect the result.

**Expected:** list_strings filter="flag"          # free win: the flag or its file path, in one call
decompile_function         # spot the unchecked memcpy/gets/scanf("%s")
get_function_xrefs name=read_input  # every path that reaches the vulnerable buffer (by name)
get_xrefs_to address=     # ...or by hex address for a data buffer
decompile_function    # confirm a ret2win target + required args
list_methods offset=0 limit=100     # locate system/execve wrappers — page past 100!
disassemble_function address=  # ONLY when hunting exact bytes for gadgets

**Fallback:** (same golden rule). Pwn-specific queries: Where MCP helps most in pwn: Locating the bug: read the handler as pseudo-C to see the missing bounds check instead of eyeballing assembly. Finding ret2win / magic-value functions and their exact argument requirements. Recovering struct layouts (set_function_prototype, declare_c_type in IDA) so heap-overflow offsets are exact. Confirming the comparison direction for canary/flag checks before committing to an exploit strategy (see SKILL.md). Key insight:

## Failed Approaches / Negative Results

- (same golden rule). Pwn-specific queries: Where MCP helps most in pwn: Locating the bug: read the handler as pseudo-C to see the missing bounds check instead of eyeballing assembly. Finding ret2win / magic-value functions and their exact argument requirements. Recovering struct layouts (set_function_prototype, declare_c_type in IDA) so heap-overflow offsets are exact. Confirming the comparison direction for canary/flag checks before committing to an exploit strategy (see SKILL.md). Key insight:

## Lessons Learned

- (same golden rule). Pwn-specific queries: Where MCP helps most in pwn: Locating the bug: read the handler as pseudo-C to see the missing bounds check instead of eyeballing assembly. Finding ret2win / magic-value functions and their exact argument requirements. Recovering struct layouts (set_function

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-pwn/tools-mcp.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/tools-mcp.md#windbg-mcp-windows-crash-dumps-live-kernel-debugging
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/tools-mcp.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/tools-mcp.md#ida-ghidra-mcp-for-exploit-development

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
