---
id: gap-reverse-angr-symbolic
name: angr symbolic execution
description: Use angr to find a path to a win/success symbol and print the required input.
category: reverse
triggers: [angr, symbolic execution, concolic, constraint]
tools: [python3, angr]
artifacts: []
requires: [attachment]
auto: true
trusted: true
priority: 84
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [reverse-category-overview, challenge-reloaded-4bf895]
references: [skill:reverse-category-overview, skill:challenge-reloaded-4bf895]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# angr symbolic execution

## Steps

### 1. Explore to a success symbol

```python
import angr

path = r"{attachment}"
project = angr.Project(path, auto_load_libs=False)
print("arch", project.arch, "entry", hex(project.entry))
for name in ("win", "success", "correct", "flag", "main"):
    symbol = project.loader.find_symbol(name)
    if symbol:
        print("symbol", name, hex(symbol.rebased_addr))
state = project.factory.entry_state()
simgr = project.factory.simgr(state)
symbol = project.loader.find_symbol("win") or project.loader.find_symbol("success")
if symbol:
    simgr.explore(find=symbol.rebased_addr)
    if simgr.found:
        found = simgr.found[0]
        print("stdin", found.posix.dumps(0))
        print("stdout", found.posix.dumps(1))
    else:
        print("no path found")
else:
    print("no win/success symbol; inspect functions and add an address")
```

## Expected

A concrete stdin that reaches the success path, or addresses for a custom
`find`/`avoid` pair.
