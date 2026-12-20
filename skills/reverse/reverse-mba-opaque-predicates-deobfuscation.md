---
id: reverse-mba-opaque-predicates-deobfuscation
name: MBA, opaque predicates, and deobfuscation
description: "Simplify mixed boolean-arithmetic expressions, remove opaque predicates and control-flow flattening, and recover original program logic."
category: reverse
triggers: ["mba", "mixed boolean arithmetic", "opaque predicate", "obfuscation", "control flow flattening", "deobfuscation", "expression simplification", "llvm obfuscation"]
tools: ["python3"]
optional_tools: ["ghidra", "rizin", "radare2", "gdb", "z3", "msynth", "triton", "angr"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 88
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [reverse-category-overview, ctf-reverse-anti-analysis-ctf-writeups-instruction-trace-inversion-with-keystone-and-unicorn-meepwn-ctf-2017]
references: [skill:reverse-category-overview, skill:ctf-reverse-anti-analysis-ctf-writeups-instruction-trace-inversion-with-keystone-and-unicorn-meepwn-ctf-2017]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/ljagiello/ctf-skills"
source_license: "MIT"
---
# MBA, opaque predicates, and deobfuscation

Use when decompiler output is dominated by mixed boolean-arithmetic,
control-flow flattening, bogus branches, or heavy instruction substitution.

## Workflow

1. **Capture exact semantics** with a decompiler plus dynamic trace on known
   inputs; mark inputs, outputs, and constant/data-flow dependencies.
2. **Simplify expressions**: canonicalize via truth-table/bitvector synthesis
   (msynth-style) or Z3 equivalence checks (`simplify` + model comparison on
   bitvectors); detect identities like `(x^y)+2*(x&y)=x+y` and linear/affine
   encodings.
3. **Recover CFG**: detect dispatcher state variables and flattening switches;
   use dynamic traces to resolve real successors, mark opaque predicates as
   never/always branches, and rebuild the natural loop/if structure.
4. **Trace-based lifting**: run Triton/angr or custom emulation to propagate
   symbolic expressions through indirect jumps; use concrete traces to
   resolve self-modifying code and handler tables.
5. **Verify equivalence**: for every rewritten function, check output equality
   against the original on random/boundary inputs and the challenge validator.

## Guardrails

Do not rely on a single decompiler pseudocode line when flags/state are
mutated; prove each simplification with a bitvector solver or differential
tests. Save the recovered clean expression and validation result.

## Research basis

- Source lead: https://github.com/ljagiello/ctf-skills (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["xor", "and", "or", "not", "neg", "shl", "shr", "while", "switch", "state", "opaque", "dispatch"]
optional = ["ghidra", "rizin", "radare2", "gdb", "z3", "msynth", "triton", "angr"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
