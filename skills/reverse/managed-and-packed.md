---
id: reverse-managed-and-packed
name: Managed code, WASM, and packed binaries
description: Route Android/Java, .NET, Python bytecode, WASM, and UPX-packed binaries to the right decompiler before falling back to Ghidra.
category: reverse
triggers: [apk, dex, jar, class, dotnet, dll, ilspy, pyc, python bytecode, wasm, webassembly, upx, packed, pyinstaller]
tools: []
requires: [attachment]
auto: true
trusted: true
priority: 93
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [reverse-category-overview, challenge-reloaded-4bf895]
references: [skill:reverse-category-overview, skill:challenge-reloaded-4bf895]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
optional_tools: [decompile_managed, wasm_triage, unpack_binary, pyinstaller_extract, binary_buildinfo, decompile_headless, pwn_decompile, flag_provenance, pwn_triage]
---
# Managed code, WASM, and packed binaries

Match the format before opening a decompiler.

## 1. Identify and route

```text
file <artifact>
strings -a <artifact> | head -100
unpack_binary(relative_path="<artifact>")
```

`unpack_binary` detects UPX and PyInstaller markers and unpacks UPX without
touching the original. If UPX succeeds, run the format check again on the
unpacked file.

```text
decompile_managed(relative_path="<artifact>")
```

- APK/DEX/JAR → jadx (or javap for a single `.class`).
- .NET `.dll`/`.exe` → ilspycmd.
- `.pyc`/`.pyo` → pycdc, then uncompyle6.
- `.wasm` → wasm2wat.

PyInstaller → `pyinstaller_extract` parses the CArchive, extracts the PYZ,
reconstructs pyc headers, and decompiles the main scripts.

Native ELF/PE → `decompile_headless` (Ghidra) or `pwn_decompile`.
`binary_buildinfo` reports Go modules, compiler markers, build ID, and packers.
`wasm_triage` adds imports/exports, strings, and flag candidates to the WAT
output.

## 2. Read the validation path

Look for:

- `flag`, `correct`, `wrong`, `success`, `fail`, `check`, `verify`, `decrypt`.
- Comparisons against a constant (XOR, subtract, reverse, AES key).
- Environment or debug-only strings; run `flag_provenance` before trusting a
  string printed at startup.
- For .NET, inspect `Main`, the button handler, and any `CryptoServiceProvider`.
- For Android, inspect `MainActivity`, native libs under `lib/`, and assets.
- For Python bytecode, constants and `co_code`; pycdc usually recovers the
  source for supported versions.

## 3. Dynamic confirmation

Use `local_oracle` with stdin/env/args, or `debug_trace` for a breakpoint on the
comparison. Use `run_solver` when a custom emulator or z3 model is faster.

## 4. Verify

A flag found in a decompiled branch is a candidate. Confirm it is reachable
from the normal success path; `flag_provenance` flags env/debug decoys.
