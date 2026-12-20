# Print Print Revolution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4B02580607E3A625`
> Repository: hax1ng/SunshineCTF-2026
> Original path: pwn/print-print-revolution/README.md
> Source: https://github.com/hax1ng/SunshineCTF-2026/blob/f0ff67fee71c2224b2bd50ceef0e3c3a62e20620/pwn/print-print-revolution/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `format_string`
**Platform:** SunshineCTF 2026
**Difficulty:** 

## Description

The arcade's score printer has been spitting out strange tickets all week. Step up to the renderer and see what it's really printing. nc chal.sunshinectf.games 26002 &nbsp;·&nbsp; file: revolution

## Concept

Reproduce the documented solution for Print Print Revolution and recover the flag.

## Objective

Reproduce the documented solution for Print Print Revolution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Core concept — custom format string with an arbitrary-write specifier
- Core concept — custom format string with an arbitrary-write specifier (command 2)
- Flag retrieval

## Tools

netcat, python, file

## Phases

### analysis: Core concept — custom format string with an arbitrary-write specifier

The renderer is handed our text as its format string with no real variadic arguments, and it doesn't check — so positional specifiers walk into the caller's stack, where our input lives. For this call: So a short format in the first 16 bytes can reference two controlled 8-byte values placed right after it. A NUL terminates the *visible* format string, but read() still accepts the numbers after it: The killer is %w: in positional form %8$w does *(uint64_t*)arg8 = arg9 — an arbitrary write.

Documented artifact:
arg 6 = buf+0    arg 7 = buf+8    arg 8 = buf+16    arg 9 = buf+24

### analysis: Core concept — custom format string with an arbitrary-write specifier (command 2)

The renderer is handed our text as its format string with no real variadic arguments, and it doesn't check — so positional specifiers walk into the caller's stack, where our input lives. For this call: So a short format in the first 16 bytes can reference two controlled 8-byte values placed right after it. A NUL terminates the *visible* format string, but read() still accepts the numbers after it: The killer is %w: in positional form %8$w does *(uint64_t*)arg8 = arg9 — an arbitrary write.

```python
def payload(spec, arg8, arg9=0):
    return spec.ljust(15, b"Z") + b"\0" + p64(arg8) + p64(arg9) + b"\n"
```

### flag_recovery: Flag retrieval

Tested locally first with solve_local.py (different local libc offsets), then against the service. The shell started in /ctf:

Documented artifact:
<REDACTED_FLAG>

## Lessons Learned

- Rolling your own printf doesn't dodge format-string bugs — a formatter that reads
- No PIE + Partial RELRO → overwrite a GOT entry (strlen → system) and let an ordinary
- Place controlled values *after* a NUL-terminated format: the formatter stops reading at

## Source

- Repository: `hax1ng/SunshineCTF-2026`
- Path: `pwn/print-print-revolution/README.md`
- Commit: `f0ff67fee71c2224b2bd50ceef0e3c3a62e20620`
- URL: https://github.com/hax1ng/SunshineCTF-2026/blob/f0ff67fee71c2224b2bd50ceef0e3c3a62e20620/pwn/print-print-revolution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
