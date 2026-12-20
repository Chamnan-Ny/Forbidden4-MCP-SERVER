# Baby (Obfuscated) Flag Checker — Write up (359 solves)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CC9D8EF2F0953C5D`
> Repository: quocbao210/UofTCTF-2026-WriteUp
> Original path: UofTCTF/Reverse/Baby (Obfuscated) Flag Checker/WRITEUP.md
> Source: https://github.com/quocbao210/UofTCTF-2026-WriteUp/blob/2fa6a29f1e60a85bdb174d9b7f10e5648166675d/UofTCTF/Reverse/Baby%20(Obfuscated)%20Flag%20Checker/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** UofTCTF
**Difficulty:** 

## Description

This challenge gives you a single Python script, baby.py. When you run it, it prints a banner, asks for a flag, then tells you whether you got it right. The “reverse” part is that the script is heavily obfuscated, so reading the checker directly is painful. The hint says you don’t need to fully deobfuscate it — that’s exactly what we’ll do.

## Concept

This challenge gives you a single Python script, baby.py. When you run it, it prints a banner, asks for a flag, then tells you whether you got it right. The “reverse” part is that the script is heavily obfuscated, so reading the checker directly is painful. The hint says you don’t need to fully deobfuscate it — that’s exactly what we’ll do.

## Objective

Reproduce the documented solution for Baby (Obfuscated) Flag Checker — Write up (359 solves) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Key observation (the leverage point)
- Key observation (the leverage point) (command 2)
- 1) Run the script once
- 2) Determine the required length

## Tools

python, strings, file

## Phases

### analysis: Key observation (the leverage point)

If you search for where your input (g0go) is used, you’ll find many checks that look like: This is important: g0G0SQuid is a deterministic transformation (in this file, it’s basically “reverse or don’t reverse” depending on key). The *same* transformation is applied to both sides with the *same* key. So the condition is equivalent to: That means we don’t need to understand key or the transform at all. We just need to learn: 1) start, 2) end, and 3) expected. And Python conveniently keeps those v

Documented artifact:
if g0G0SQuid(g0go[start:end], key) == g0G0SQuid(expected, key):
    ...

### analysis: Key observation (the leverage point) (command 2)

If you search for where your input (g0go) is used, you’ll find many checks that look like: This is important: g0G0SQuid is a deterministic transformation (in this file, it’s basically “reverse or don’t reverse” depending on key). The *same* transformation is applied to both sides with the *same* key. So the condition is equivalent to: That means we don’t need to understand key or the transform at all. We just need to learn: 1) start, 2) end, and 3) expected. And Python conveniently keeps those v

Documented artifact:
g0go[start:end] == expected

### analysis: 1) Run the script once

From the challenge folder: Enter anything and you’ll see it reject it.

```bash
python3 baby.py
```

### analysis: 2) Determine the required length

There’s a length check at baby.py:197: You can evaluate that expression by importing the module and calling the same helper functions (without running the whole program). One quick way (this is exactly what was used to solve it): Result: The flag length must be 74.

Documented artifact:
if len(g0go) == :

### analysis: 2) Determine the required length (command 2)

There’s a length check at baby.py:197: You can evaluate that expression by importing the module and calling the same helper functions (without running the whole program). One quick way (this is exactly what was used to solve it): Result: The flag length must be 74.

```py
import baby

length = baby.G0G0SQU1D(
    baby.gOg0sQuId(
        baby.g0GOsquiD(baby.G0g0sQu1D_116510(12775, 3349), baby.G0g0sQu1D_116510(15888, 6848)),
        baby.g0GOsquiD(baby.G0g0sQu1D_116510(13850, 8363), baby.G0g0sQu1D_116510(5053, 3980)),
    ),
    baby.gOg0sQuId(
        baby.g0GOsquiD(baby.G0g0sQu1D_116510(1034, 5173), baby.G0g0sQu1D_116510(12571, 8408)),
        baby.g0GOsquiD(baby.G0g0sQu1D_116510(2118, 5430), baby.G0g0sQu1D_116510(1969, 2517)),
    ),
)
print(length)
```

### exploitation: 5) Reproducible solver script (copy/paste)

Run this from the same folder as baby.py: When you run it, it prints the recovered flag.

```py
import builtins
import contextlib
import io
import linecache
import re
import sys

import baby

FLAG_LEN = 74
candidate = ["A"] * FLAG_LEN

class FoundMismatch(Exception):
    pass

slice_re = re.compile(r"g0go\\[(\\w+):(\\w+)\\]")
expected_re = re.compile(r"==\\s*g0G0SQuid\\((\\w+),")

for _ in range(1, 500):
    current = "".join(candidate)
    mismatch = [None]

    def fake_input(prompt=""):
        return current

    def tracer(frame, event, arg):
        if event != "line":
            return tracer

        filename = frame.f_code.co_filename
        if not filename.endswith("baby.py"):
            return tracer

        line = linecache.getline(filename, frame.f_lineno)
        if "if g0G0SQuid(g0go[" not in line:
            return tracer

        m_slice = slice_re.search(line)
        m_exp = expected_re.search(line)
        if not (m_slice and m_exp):
            return tracer

        start_var, end_var = m_slice.group(1), m_slice.group(2)
        expected_var = m_exp.group(1)

        start = frame.f_locals.get(start_var)
        end = frame.f_locals.get(end_var)
        expected = frame.f_locals.get(expected_var)

        if not isinstance(start, int) or not isinstance(end, int) or not isinstance(expected, str):
            return tracer

        if current[start:end] != expected:
            mismatch[0] = (start, end, expected)
            raise FoundMismatch

        return tracer

    old_input = builtins.input
    old_trace = sys.gettrace()
    builtins.input = fake_input
    sys.settrace(tracer)
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            baby.gog0sQu1D()
    except FoundMismatch:
        pass
    finally:
        sys.settrace(old_trace)
        builtins.input = old_input

    if mismatch[0] is None:
        break

    start, end, expected = mismatch[0]
    candidate[start:end] = list(expected)

print("".join(candidate))
```

### analysis: 6) Verify

Run the original program and paste the printed string: It prints: You got the flag!

```bash
python3 baby.py
```

## Source

- Repository: `quocbao210/UofTCTF-2026-WriteUp`
- Path: `UofTCTF/Reverse/Baby (Obfuscated) Flag Checker/WRITEUP.md`
- Commit: `2fa6a29f1e60a85bdb174d9b7f10e5648166675d`
- URL: https://github.com/quocbao210/UofTCTF-2026-WriteUp/blob/2fa6a29f1e60a85bdb174d9b7f10e5648166675d/UofTCTF/Reverse/Baby%20(Obfuscated)%20Flag%20Checker/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
