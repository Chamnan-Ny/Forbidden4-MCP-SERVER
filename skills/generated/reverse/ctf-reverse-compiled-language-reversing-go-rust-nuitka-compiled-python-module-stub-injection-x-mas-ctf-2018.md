---
id: ctf-reverse-compiled-language-reversing-go-rust-nuitka-compiled-python-module-stub-injection-x-mas-ctf-2018
name: CTF Reverse - Compiled Language Reversing (Go, Rust) - Nuitka-Compiled Python — Module Stub Injection (X-MAS CTF 2018)
description: Nuitka turns Python sources into a monolithic native binary, but still uses the standard Python import machinery at runtime. Put a dummy base64.py / midi.py / whatever_module.py in the current working directory before executing the binary; the module system prefers CWD, so your stub is loaded instead of the embedded one. Log every attribute access and incrementally build a shim of the API the binary uses.
category: reverse
triggers: [nuitka-compiled python module stub injection x-mas ctf 2018, decompilation, reverse_engineering, ctf, reverse, compiled, language, reversing, rust, nuitka-compiled]
tools: [python, strings]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: tested
source_playbook: ljagiello-ctf-skills-ctf-reverse-compiled-language-reversing-nuitka-compiled-pyt
version: 1.0.0
level: advanced
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# CTF Reverse - Compiled Language Reversing (Go, Rust) - Nuitka-Compiled Python — Module Stub Injection (X-MAS CTF 2018)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-ctf-reverse-compiled-language-reversing--nuitka-compiled-python-module-stub-injection-x-mas-612b171.json` (`TECH-7A59B31B15B0D842`)
**Source validation:** `tested`

## When to use

- Nuitka-Compiled Python — Module Stub Injection (X-MAS CTF 2018)
- decompilation
- reverse_engineering

## Steps

### 1. Recognize Nuitka-Compiled Python — Module Stub Injection (X-MAS CTF 2018)

Nuitka turns Python sources into a monolithic native binary, but still uses the standard Python import machinery at runtime. Put a dummy base64.py / midi.py / whatever_module.py in the current working directory before executing the binary; the module system prefers CWD, so your stub is loaded instead of the embedded one. Log every attribute access and incrementally build a shim of the API the binary uses.

### 2. Nuitka-Compiled Python — Module Stub Injection (X-MAS CTF 2018)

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

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
