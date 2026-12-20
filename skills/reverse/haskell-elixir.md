---
id: gap-reverse-haskell-elixir
name: Haskell and Elixir reversing
description: Identify Haskell/Elixir/Erlang binaries and extract closures/atoms/strings.
category: reverse
triggers: [haskell, elixir, erlang, beam]
tools: [file, strings, binwalk]
artifacts: [.beam, .bin, .exe]
requires: [attachment]
auto: true
trusted: true
priority: 81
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
# Haskell / Elixir

## Steps

### 1. Identify the runtime

```bash
file "{attachment}"
strings -a "{attachment}" | grep -aiE 'GHC|haskell|Elixir|Erlang|BEAM|flag' | head -80
binwalk "{attachment}" 2>/dev/null | head -40
```

### 2. Extract constants

```bash
strings -a -n 3 "{attachment}" | grep -aE 'flag|correct|wrong|:ok|:error' | head -60
```

## Expected

Haskell closure names, Erlang atoms, or the flag.
