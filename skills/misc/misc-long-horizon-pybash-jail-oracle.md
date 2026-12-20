---
id: misc-long-horizon-pybash-jail-oracle
name: Long-horizon pyjail and shell-jail oracle probing
description: "Probe Python and shell jails systematically through object introspection, restricted builtins, file descriptors, environment, and encoding gadgets until command execution is proven."
category: misc
triggers: ["pyjail", "python jail", "bash jail", "rbash", "restricted shell", "sandbox escape", "jail", "eval sandbox", "exec filter"]
tools: ["python3"]
optional_tools: ["python3"]
artifacts: []
requires: []
auto: true
trusted: true
priority: 85
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [misc-category-overview, gap-misc-bash-jail]
references: [skill:misc-category-overview, skill:gap-misc-bash-jail]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/ljagiello/ctf-skills"
source_license: "MIT"
---
# Long-horizon pyjail and shell-jail oracle probing

Use when a service or challenge restricts Python/bash execution and asks for
the flag through a narrow filter. Probe methodically; one variable at a time.

## Workflow

1. **Characterize the jail**: language/version, allowed input characters,
   banned keywords/functions/builtins, timeout, output channel (stdout/error/
   blind), and whether network/target interaction is available.
2. **Map object reachability**: test available builtins, globals, imports,
   modules, classes, subclasses, frame/code objects, `__dict__`, `__globals__`,
   `warnings.catch_warnings`, built-in classes, repr/str, exception objects,
   and function defaults. Print types and available attributes via allowed
   syntax.
3. **Find a callable/file primitive**: `open` via subclasses, os/subprocess via
   imported modules, `eval`/`exec` alternatives, `breakpoint`, `help`,
   `pydoc`, `__import__`, ctypes, `linecache`, or shell builtins (`printf`,
   `read`, `mapfile`, redirection, `$IFS`, globbing, base64).
4. **Handle string/number filters** with encoding/concatenation tricks
   (`chr`, hex, octal, Unicode escapes, reverse slices, dict keys, glob
   expansion, variable indirection); validate each bypass with a harmless
   marker (`id`, `echo PWNED`, file read).
5. **Use an oracle loop**: if blind, exfil one bit/character at a time via
   exit status, DNS/HTTP callback, or timing; keep a stateful session when
   possible and record every probe.
6. **Verify** the final payload against a clean instance, then read the flag.

## Guardrails

Solve only the provided challenge sandbox; do not use these techniques against
real hosts without authorization. A crash/timeout is not evidence of escape.

## Research basis

- Source lead: https://github.com/ljagiello/ctf-skills (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Skill readiness check

```python
import hashlib
import shutil

optional = ["python3"]
print("stage_workflow_ready:", hashlib.sha256(b"misc-long-horizon-pybash-jail-oracle").hexdigest()[:12])
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
