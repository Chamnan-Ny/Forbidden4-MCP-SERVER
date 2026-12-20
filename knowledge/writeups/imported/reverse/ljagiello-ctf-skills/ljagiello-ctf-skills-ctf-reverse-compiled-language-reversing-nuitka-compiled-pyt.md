# CTF Reverse - Compiled Language Reversing (Go, Rust) - Nuitka-Compiled Python — Module Stub Injection (X-MAS CTF 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7A59B31B15B0D842`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/languages-compiled.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/languages-compiled.md#nuitka-compiled-python-module-stub-injection-x-mas-ctf-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Nuitka turns Python sources into a monolithic native binary, but still uses the standard Python import machinery at runtime. Put a dummy base64.py / midi.py / whatever_module.py in the current working directory before executing the binary; the module system prefers CWD, so your stub is loaded instead of the embedded one. Log every attribute access and incrementally build a shim of the API the binary uses.

## Concept

Apply the documented Nuitka-Compiled Python — Module Stub Injection (X-MAS CTF 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented Nuitka-Compiled Python — Module Stub Injection (X-MAS CTF 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Nuitka turns Python sources into a monolithic native binary, but still uses the standard Python import machinery at runtime. Put a dummy base64.py / midi.py / whatever_module.py in
- Nuitka-Compiled Python — Module Stub Injection (X-MAS CTF 2018)

## Tools

python, strings

## Phases

### analysis: Recognize Nuitka-Compiled Python — Module Stub Injection (X-MAS CTF 2018)

Nuitka turns Python sources into a monolithic native binary, but still uses the standard Python import machinery at runtime. Put a dummy base64.py / midi.py / whatever_module.py in the current working directory before executing the binary; the module system prefers CWD, so your stub is loaded instead of the embedded one. Log every attribute access and incrementally build a shim of the API the binary uses.

### exploitation: Nuitka-Compiled Python — Module Stub Injection (X-MAS CTF 2018)

Apply the documented nuitka-compiled python — module stub injection (x-mas ctf 2018) technique with challenge-specific parameters and inspect the result.

```python
# base64.py next to the binary
class _Trace:
    def __getattr__(self, name):
        def f(*a, **k):
            print(f'base64.{name}({a!r}, {k!r})')
            return b''
        return f
import sys; sys.modules[__name__] = _Trace()
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/languages-compiled.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/languages-compiled.md#nuitka-compiled-python-module-stub-injection-x-mas-ctf-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
