---
id: reverse-python-bytecode-marshal
name: Python bytecode, .pyc, marshal, and PyInstaller reversing
description: "Identify Python version magic, unmarshal code objects, disassemble with dis, recover constants/names, deobfuscate nested code, and extract PyInstaller archives safely."
category: reverse
triggers: ["pyc", "python bytecode", "marshal", "dis.dis", "co_consts", "opcode", "pyinstaller", "python decompile", "bytecode"]
tools: ["python3"]
optional_tools: ["python3", "xdis", "uncompyle6", "decompyle3", "pycdc", "pycdas", "pyinstxtractor", "objdump"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 88
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [reverse-category-overview, gap-reverse-lua]
references: [skill:reverse-category-overview, skill:gap-reverse-lua]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://docs.python.org/3/library/marshal.html"
source_license: "Reference-documentation"
---
# Python bytecode, .pyc, marshal, and PyInstaller reversing

Use for `.pyc` files, extracted `PYZ`/`CArchive` payloads, Python interpreter snapshots, or bytecode embedded in another binary.

## Workflow

1. **Determine Python version.** Read the first 4 bytes (magic number) and compare with `importlib.util.MAGIC_NUMBER` of available interpreters or a magic table. Header size is 16 bytes for Python 3.7+, 12 bytes for 3.3-3.6, and 8 bytes earlier; payload is `marshal.loads`. Do not run unknown bytecode before inspecting it.
2. **Inspect code objects recursively.** Load the marshal payload with the matching Python (or `xdis` for cross-version) and walk `co_consts`, `co_names`, `co_varnames`, `co_code`, and nested code objects. Strings, constants, names, and line numbers often reveal the checker or flag transform immediately.
3. **Disassemble and decompile.** Use `dis.dis`/`dis.Bytecode` to read instructions and jumps. Try `uncompyle6`, `decompyle3`, `pycdc`/`pycdas`, or PyLingual by version; when decompilers fail, reconstruct logic from `co_consts` and controlled execution in an isolated process.
4. **Handle hardening.** Check for altered opcode tables or a custom interpreter, stripped constants, nested `marshal`/zlib/base64 layers, encrypted code objects, and PyInstaller `MEI\x0c\x0b\x0a\x0b\x0e` archive cookies. Extract CArchive entries, decompress `PYZ`, and recurse into embedded `.pyc` files.
5. **Verify statically.** Reimplement the check in Python and test candidate input without executing untrusted code on the host; when execution is needed, use the solver sandbox with no network. Record version magic, code object names, constants, and the derived flag/marker.

## Research basis

- Primary reference: https://docs.python.org/3/library/marshal.html and https://docs.python.org/3/library/dis.html
- Secondary reference: https://docs.python.org/3/library/importlib.html (magic numbers and .pyc headers)
- Original workflow synthesis; no third-party code or extended text copied.

## Safe local probe

```python
from pathlib import Path

path = Path(r"{attachment}")
data = path.read_bytes()[:4_000_000] if path.is_file() else b""
magic = data[:4].hex()
pyinstaller = bytes.fromhex("4d45490c0b0a0b0e") in data
markers = [term.decode() for term in [b"MEI", b"PYZ", b"pyi-", b"marshal", b"co_consts"] if term.lower() in data.lower()]
print("artifact:", path.name, "size:", path.stat().st_size if path.is_file() else 0, "magic_hex:", magic, "pyinstaller_cookie:", pyinstaller, "text_markers:", markers)
print("next: match magic to Python version, read header, unmarshal with matching interpreter or xdis, inspect co_consts/co_names")
```
