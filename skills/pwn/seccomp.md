---
id: gap-pwn-seccomp
name: Seccomp policy triage
description: Identify seccomp filters and allowed syscalls before building an exploit.
category: pwn
triggers: [seccomp, sandbox, syscall filter, prctl]
tools: [strings, objdump, readelf, grep]
artifacts: []
requires: [attachment]
auto: true
trusted: true
priority: 84
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [pwn-category-overview, challenge-sqlmap-fc162f]
references: [skill:pwn-category-overview, skill:challenge-sqlmap-fc162f]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Seccomp

## Steps

### 1. Look for seccomp setup

```bash
strings -a "{attachment}" | grep -aiE 'seccomp|prctl|SECCOMP|sandbox|syscall' | head -60
objdump -d -M intel "{attachment}" 2>/dev/null | grep -B4 -A10 -E 'prctl|seccomp' | head -120
```

### 2. Check linked libraries and syscalls

```bash
readelf -sW "{attachment}" 2>/dev/null | grep -E 'prctl|seccomp|open|read|write|execve'
```

## Expected

A seccomp filter that allows only `read/write/open` or blocks `execve`.
