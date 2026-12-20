# The pyjail

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-82B94D93A361D0D2`
> Repository: hax1ng/the-few-chosen-ctf-2026
> Original path: misc/the-pyjail/README.md
> Source: https://github.com/hax1ng/the-few-chosen-ctf-2026/blob/05d15b328273d9b78e4d1a7f661c9691d075a513/misc/the-pyjail/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** The Few Chosen CTF 2026
**Difficulty:** 

## Description

We connect to a TCP service that asks us to "Send your code", stores whatever we send in a file called user_input, and then runs it inside a very restrictive Python sandbox. The whole challenge description is literally just the word pyjail, so all the hints live in the attached files. We're given three files (all in chall/): jail.py — the network server and the sandbox wrapper it generates. Dockerfile — how the service is built and run. run.sh — the launch command. The goal is to read /flag.txt. Flag format is the standard <REDACTED_FLAG>

## Concept

Reproduce the documented solution for The pyjail and recover the flag.

## Objective

Reproduce the documented solution for The pyjail and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 9/9 snippets parsed; none executed.

## Indicators

- Initial Analysis
- Initial Analysis (command 2)
- Step 1 — escape the fake builtins
- Step 1 — escape the fake builtins (command 2)

## Tools

python, file, docker, dig

## Phases

### analysis: Initial Analysis

Two things jump out immediately. The filter. Our input is filtered down to only these characters before it's eval'd: and then any code containing the substrings ass, typ, or als is rejected. That kills the usual escapes: No parentheses, quotes, digits, spaces, arithmetic, or = survive. class, type, and globals are all blocked by the substring blacklist (ass / typ / als). What *does* survive: subscription/slicing [...], attribute access ., lists, commas, colons, comprehensions, and lowercase iden

Documented artifact:
FROM python:3.15-rc-slim

**Expected:** abcdefghijklmnopqrstuvwxyz:_.[],

### analysis: Initial Analysis (command 2)

Two things jump out immediately. The filter. Our input is filtered down to only these characters before it's eval'd: and then any code containing the substrings ass, typ, or als is rejected. That kills the usual escapes: No parentheses, quotes, digits, spaces, arithmetic, or = survive. class, type, and globals are all blocked by the substring blacklist (ass / typ / als). What *does* survive: subscription/slicing [...], attribute access ., lists, commas, colons, comprehensions, and lowercase iden

```bash
docker run --rm --cap-add=SYS_PTRACE -p 1234:1234 python-jail
```

**Expected:** abcdefghijklmnopqrstuvwxyz:_.[],

### analysis: Step 1 — escape the fake builtins

The eval only exposes idk and sys, but idk was defined in the *real* user.py module, which still has its normal builtins attached: idk.module is "main", so this hands us the module's real builtins. From there we grab the preinstalled license helper: license is handy because it's an instance of _sitebuiltins._Printer — a plain Python class whose methods we can overwrite at runtime.

```python
sys.modules[idk.__module__].__builtins__
```

### analysis: Step 1 — escape the fake builtins (command 2)

The eval only exposes idk and sys, but idk was defined in the *real* user.py module, which still has its normal builtins attached: idk.module is "main", so this hands us the module's real builtins. From there we grab the preinstalled license helper: license is handy because it's an instance of _sitebuiltins._Printer — a plain Python class whose methods we can overwrite at runtime.

```python
sys.modules[idk.__module__].__builtins__.license
```

### exploitation: Step 2 — recover the `_Printer` class without saying `class`/`type`

We can't write license.class (ass is banned). Instead we follow the bound method back to its defining module and class name: Slicing the qualname's first 8 chars gives "_Printer", which we look up in the module's dict. But 8 is a digit — also filtered. Trick: a version-stable byte in the function's line table happens to equal 8: sys.version_info.major is 3, and byte 3 of that line table is 8 on the supplied Python 3.15 image (verified). So the class is: The solver names this whole expression C.

```python
license.__init__.__func__.__module__     # "_sitebuiltins"
license.__init__.__func__.__qualname__    # "_Printer.__init__"
```

### exploitation: Step 2 — recover the `_Printer` class without saying `class`/`type` (command 2)

We can't write license.class (ass is banned). Instead we follow the bound method back to its defining module and class name: Slicing the qualname's first 8 chars gives "_Printer", which we look up in the module's dict. But 8 is a digit — also filtered. Trick: a version-stable byte in the function's line table happens to equal 8: sys.version_info.major is 3, and byte 3 of that line table is 8 on the supplied Python 3.15 image (verified). So the class is: The solver names this whole expression C.

```python
license.__init__.__func__.__code__.co_linetable[sys.version_info.major]
```

### exploitation: Step 2 — recover the `_Printer` class without saying `class`/`type` (command 3)

We can't write license.class (ass is banned). Instead we follow the bound method back to its defining module and class name: Slicing the qualname's first 8 chars gives "_Printer", which we look up in the module's dict. But 8 is a digit — also filtered. Trick: a version-stable byte in the function's line table happens to equal 8: sys.version_info.major is 3, and byte 3 of that line table is 8 on the supplied Python 3.15 image (verified). So the class is: The solver names this whole expression C.

```python
sys.modules[license.__init__.__func__.__module__].__dict__[
    license.__init__.__func__.__qualname__[:8]
]
```

### analysis: Step 3 — make `license` behave like the integer 1 (PID 1)

Give _Printer an index that returns 1, so any API asking license for an integer index gets 1. [[]] is a one-element list, so [[]].len is a bound zero-arg method returning 1 — no digit needed: That comprehension-target assignment is equivalent to C.index = [[]].len.

**Expected:** [[]for[C.__index__]in[[[[]].__len__]]]

### analysis: Step 4 — install the call primitive

Now license[path] = sys.remote_exec triggers idk(license, path, sys.remote_exec), which runs sys.remote_exec(license, path), i.e. sys.remote_exec(1, path).

**Expected:** [[]for[C.__setitem__]in[[idk]]]      #  C.__setitem__ = idk

### analysis: Step 5 — build the string `"user_input"` without quotes

sys.remote_exec needs the filename. Quotes don't survive, but the filtered expression is stored in the module variable code, so we arrange for the text user_input to sit at a known offset and slice it back out. The payload begins: Characters 5–14 of the filtered string are exactly user_input. The slice bounds 5 and 15 come from digit-free constants: so the path is sys.modules[idk.module].code[sys.version_info.n_fields:sys.float_info.dig]. (The [[user_input]for[user_input]in[]] comprehension iter

```python
sys.version_info.n_fields   # 5
sys.float_info.dig          # 15
```

**Expected:** [],[[user_input]for[user_input]in[]],
...
[[]for[license[PATH]]in[[sys.remote_exec]]]

### analysis: Step 6 — the polyglot (the fun part)

At this point PID 1 can be told to execute user_input — but user_input currently contains our weird restricted expression, not a flag-reading script. Because the filter *deletes* characters instead of rejecting, we make the file valid in both interpretations at once: As raw Python (what PID 1 runs): lines 1 and 3 are # comments, so only the middle exec(bytes.fromhex(...)) executes. As the filtered eval expression (what user.py runs): #, spaces, quotes, parentheses, and the hex digits all vanish.

```python
#  [[
exec(bytes.fromhex(''))
# ]for[]in[]],
```

### analysis: Step 6 — the polyglot (the fun part) (command 2)

At this point PID 1 can be told to execute user_input — but user_input currently contains our weird restricted expression, not a flag-reading script. Because the filter *deletes* characters instead of rejecting, we make the file valid in both interpretations at once: As raw Python (what PID 1 runs): lines 1 and 3 are # comments, so only the middle exec(bytes.fromhex(...)) executes. As the filtered eval expression (what user.py runs): #, spaces, quotes, parentheses, and the hex digits all vanish.

```python
assert compile(raw_script, "user_input", "exec")            # valid raw Python
assert "".join(c for c in raw_script if c in ALLOWED) == payload  # == restricted stage 1
assert not any(s in payload for s in ("ass", "typ", "als"))
assert payload[5:15] == "user_input"
```

## Lessons Learned

- Deleting forbidden characters is not the same as safely parsing. Silent
- Assignment targets are a call primitive. Even with (, ), and = all
- Restricted eval builtins are toothless if any exposed object leads back to
- Digit-free integers exist everywhere: [[]].len → 1,
- Odd env details are deliberate hints. Python 3.15 + CAP_SYS_PTRACE was

## Source

- Repository: `hax1ng/the-few-chosen-ctf-2026`
- Path: `misc/the-pyjail/README.md`
- Commit: `05d15b328273d9b78e4d1a7f661c9691d075a513`
- URL: https://github.com/hax1ng/the-few-chosen-ctf-2026/blob/05d15b328273d9b78e4d1a7f661c9691d075a513/misc/the-pyjail/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
