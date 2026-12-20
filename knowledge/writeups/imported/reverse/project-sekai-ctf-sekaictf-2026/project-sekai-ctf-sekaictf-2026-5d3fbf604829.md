# recover metaalu semantics

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A74463F7E65A8EDD`
> Repository: project-sekai-ctf/sekaictf-2026
> Original path: reverse/nevm/solution/pipeline/recover_metaalu_semantics.py
> Source: https://github.com/project-sekai-ctf/sekaictf-2026/blob/e35651f972e1c4f355c18427b3063a9ac98fb2cd/reverse/nevm/solution/pipeline/recover_metaalu_semantics.py
> License: GPL
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** Sekaictf 2026
**Difficulty:** 

## Description

Recover per-instance MetaALU semantics from lifted optimized LLVM IR.

Inputs are the PC-aware trace, dispatch map, and optimized IR emitted by
trace_llvm_lift.py.  The output manifest has two layers:

* selectors: one deduplicated entry per (handler_pc, key_ref) selector/body.
* instances: every MetaALU trace instance pointing at its selector entry, with
  complete placeholder operands recovered from instruction fields and SETARG /
  wide-scratch samples.

Souper is optional.  When unavailable, the LLVM opt output plus the keyable
primitive vocabulary drive classification, and the optimized LLVM body is
preserved for composite/superop handlers.

## Concept

Recover per-instance MetaALU semantics from lifted optimized LLVM IR.

Inputs are the PC-aware trace, dispatch map, and optimized IR emitted by
trace_llvm_lift.py.  The output manifest has two layers:

* selectors: one deduplicated entry per (handler_pc, key_ref) selector/body.
* instances: every MetaALU trace instance pointing at its selector entry, with
  complete placeholder operands recovered from instruction fields and SETARG /
  wide-scratch samples.

Souper is optional.  When unavailable, the LLVM opt output plus the keyable
primitive vocabulary drive classification, and the optimized LLVM body is
preserved for composite/superop handlers.

## Objective

Use the documented recover metaalu semantics script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- recover metaalu semantics
- reverse_engineering
- Python

## Tools

python

## Phases

### analysis: Review the documented script

Recover per-instance MetaALU semantics from lifted optimized LLVM IR.

Inputs are the PC-aware trace, dispatch map, and optimized IR emitted by
trace_llvm_lift.py.  The output manifest has two layers:

* selectors: one deduplicated entry per (handler_pc, key_ref) selector/body.
* instances: every MetaALU trace instance pointing at its selector entry, with
  complete placeholder operands recovered from instruction fields and SETARG /
  wide-scratch samples.

Souper is optional.  When unavailable, the LLVM opt output plus the keyable
primitive vocabulary drive classification, and the optimized LLVM body is
preserved for composite/superop handlers.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: recover metaalu semantics

Run the documented recover metaalu semantics script with challenge-specific values.

```python
#!/usr/bin/env python3
"""Recover per-instance MetaALU semantics from lifted optimized LLVM IR.

Inputs are the PC-aware trace, dispatch map, and optimized IR emitted by
trace_llvm_lift.py.  The output manifest has two layers:

* selectors: one deduplicated entry per (handler_pc, key_ref) selector/body.
* instances: every MetaALU trace instance pointing at its selector entry, with
  complete placeholder operands recovered from instruction fields and SETARG /
  wide-scratch samples.

Souper is optional.  When unavailable, the LLVM opt output plus the keyable
primitive vocabulary drive classification, and the optimized LLVM body is
preserved for composite/superop handlers.
"""
from __future__ import annotations

import dataclasses
import re
from collections import Counter
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple

MOD = 1 \d+)_id_(?P\d+)_key_(?P\d+)$")
IR_METADATA_RE = re.compile(
    r";\s*seq=(?P\d+)\s+dispatch_id=(?P\d+)\s+handler_pc=(?P0x[0-9a-fA-F]+)\s+key_ref=(?P\d+)"
)

def parse_handler_function_name(name: str) -> Optional[Dict[str, int]]:
    """Return the live trace identity encoded in trace_llvm_lift function names."""
    m = HANDLER_FUNCTION_RE.match(name)
    if m is None:
        return None
    return {key: int(value, 10) for key, value in m.groupdict().items()}

def parse_ir_metadata_comment(body: str) -> Optional[Dict[str, int]]:
    """Recover selector metadata from raw lifted IR comments when present."""
    m = IR_METADATA_RE.search(body)
    if m is None:
        return None
    return {
        "seq": int(m.group("seq"), 10),
        "dispatch_id": int(m.group("dispatch_id"), 10),
        "handler_pc": int(m.group("handler_pc"), 16),
        "key_ref": int(m.group("key_ref"), 10),
    }

def _field(obj: Any, name: str) -> Any:
    if isinstance(obj, dict):
        return obj.get(name)
    return getattr(obj, name)

def _int_field(obj: Any, name: str) -> Optional[int]:
    value = _field(obj, name)
    if value is None:
        return None
    if isinstance(value, int):
        return value
    return int(str(value), 0)

@dataclasses.dataclass(frozen=True)
class Expr:
    op: str
    args: Tuple[Any, ...] = ()

    def used_args(self) -> set[str]:
        if self.op == "var":
            return {self.args[0]}
        out: set[str] = set()
        for arg in self.args:
            if isinstance(arg, Expr):
                out |= arg.used_args()
        return out

    def to_sexpr(self) -> str:
        if self.op == "var":
            return f"%{self.args[0]}"
        if self.op == "const":
            return f"<REDACTED_FLAG>"
        inner = " ".join(a.to_sexpr() if isinstance(a, Expr) else str(a) for a in self.args)
        return f"({self.op} {inner})"

def C(v: int) -> Expr:
    return Expr("const", (v & MASK,))

def V(name: str) -> Expr:
    return Expr("var", (name,))

def simplify(expr: Expr) -> Expr:
    op = expr.op
    args = tuple(simplify(a) if isinstance(a, Expr) else a for a in expr.args)
    if op in {"var", "const"}:
        return expr
    if op in {"add", "sub", "mul", "and", "or", "xor", "shl", "lshr", "ashr"}:
        a, b = args  # type: ignore[misc]
        if isinstance(a, Expr) and isinstance(b, Expr) and a.op == "const" and b.op == "const":
            av, bv = a.args[0], b.args[0]
            if op == "add":
                return C(av + bv)
            if op == "sub":
                return C(av - bv)
            if op == "mul":
                return C(av * bv)
            if op == "and":
                return C(av & bv)
            if op == "or":
                return C(av | bv)
            if op == "xor":
                return C(av ^ bv)
            if op == "shl":
                return C((av > bv) if bv = 256:
                    return C(MASK if (av >> 255) else 0)
                signed = av - MOD if (av >> 255) else av
                return C(signed >> bv)
        zero, one, all_ones = C(0), C(1), C(MASK)
        if op == "add":
            if a == zero:
                return b  # type: ignore[return-value]
            if b == zero:
                return a  # type: ignore[return-value]
        if op == "sub" and b == zero:
            return a  # type: ignore[return-value]
        if op == "mul":
            if a == zero or b == zero:
                return zero
            if a == one:
                return b  # type: ignore[return-value]
            if b == one:
                return a  # type: ignore[return-value]
        if op == "and":
            if a == zero or b == zero:
                return zero
            if a == all_ones:
                return b  # type: ignore[return-value]
            if b == all_ones:
                return a  # type: ignore[return-value]
            if a == b:
                return a  # type: ignore[return-value]
        if op == "or":
            if a == zero:
                return b  # type: ignore[return-value]
            if b == zero:
                return a  # type: ignore[return-value]
            if a == b:
                return a  # type: ignore[return-value]
        if op == "xor":
            if a == zero:
                return b  # type: ignore[return-value]
            if b == zero:
                return a  # type: ignore[return-value]
            if a == b:
                return zero
        if op in {"shl", "lshr", "ashr"} and b == zero:
            return a  # type: ignore[return-value]
    if op == "icmp":
        pred, a, b = args
        if isinstance(a, Expr) and isinstance(b, Expr) and a.op == "const" and b.op == "const":
            av, bv = a.args[0], b.args[0]
            if pred == "eq":
                return Expr("bool", (av == bv,))
            if pred == "ult":
                return Expr("bool", (av  bv,))
            if pred == "ne":
                return Expr("bool", (av != bv,))
    if op in {"bool_xor", "bool_and", "bool_or"}:
        a, b = args
        if isinstance(a, Expr) and isinstance(b, Expr) and a.op == "bool" and b.op == "bool":
            av, bv = bool(a.args[0]), bool(b.args[0])
            if op == "bool_xor":
                return Expr("bool", (av ^ bv,))
            if op == "bool_and":
                return Expr("bool", (av and bv,))
            return Expr("bool", (av or bv,))
        if op == "bool_xor" and isinstance(b, Expr) and b.op == "bool" and b.args[0] is True:
            return Expr("not_bool", (a,))
    if op == "bool_select":
        cond, a, b = args
        if isinstance(cond, Expr) and cond.op == "bool":
            return a if cond.args[0] else b  # type: ignore[return-value]
    if op == "zext":
        (a,) = args
        if isinstance(a, Expr) and a.op == "bool":
            return C(1 if a.args[0] else 0)
    if op == "sext":
        (a,) = args
        if isinstance(a, Expr) and a.op == "bool":
            return C(MASK if a.args[0] else 0)
    if op == "select":
        cond, a, b = args
        if isinstance(cond, Expr) and cond.op == "bool":
            return a if cond.args[0] else b  # type: ignore[return-value]
        if a == b:
            return a  # type: ignore[return-value]
    return Expr(op, args)

class LLVMFunctionParser:
    def __init__(self, body: str):
        self.body = body
        self.values: Dict[str, Expr] = {}
        self.ret: Optional[Expr] = None
        self.op_counts: Counter[str] = Counter()

    @staticmethod
    def _split_args(s: str) -> List[str]:
        out: List[str] = []
        cur: List[str] = []
        depth = 0
        for ch in s:
            if ch == "," and depth == 0:
                out.append("".join(cur).strip())
                cur = []
                continue
            cur.append(ch)
            if ch == "(":
                depth += 1
            elif ch == ")":
                depth -= 1
        if cur:
            out.append("".join(cur).strip())
        return out

    def val(self, tok: str) -> Expr:
        tok = tok.strip()
        if tok.startswith("i256 "):
            tok = tok[5:].strip()
        if tok.startswith("%"):
            return self.values.get(tok, V(tok[1:]))
        return C(int(tok) & MASK)

    def bool_val(self, tok: str) -> Expr:
        tok = tok.strip()
        if tok.startswith("i1 "):
            tok = tok[3:].strip()
        if tok.startswith("%"):
            return self.values[tok]
        if tok in {"true", "1"}:
            return Expr("bool", (True,))
        if tok in {"false", "0"}:
            return Expr("bool", (False,))
        raise ValueError(f"unsupported bool token {tok!r}")

    def parse(self) -> Tuple[Expr, Counter[str]]:
        for raw in self.body.splitlines():
            line = raw.strip()
            if not line or line.startswith(";"):
                continue
            if line.startswith("ret i256 "):
                self.ret = self.val(line[len("ret i256 "):])
                break
            if not line.startswith("%") or " = " not in line:
                continue
            lhs, rhs = line.split(" = ", 1)
            expr = self.parse_rhs(rhs)
            self.values[lhs] = simplify(expr)
        if self.ret is None:
            raise ValueError("function has no ret i256")
        return simplify(self.ret), self.op_counts

    def parse_rhs(self, rhs: str) -> Expr:
        # LLVM >=18 decorates ops with semantics-irrelevant flags; drop them.
        rhs = re.sub(r"\b(?:nuw|nsw|nneg|exact|disjoint|samesign)\b ", "", rhs)
        if m := re.match(r"icmp (\w+) i256 (.*), (.*)$", rhs):
            pred, a, b = m.groups()
            self.op_counts[f"<REDACTED_FLAG>"] += 1
            return Expr("icmp", (pred, self.val(a), self.val(b)))
        if m := re.match(r"zext i1 (.*) to i256$", rhs):
            self.op_counts["zext"] += 1
            return Expr("zext", (self.bool_val(m.group(1)),))
        if m := re.match(r"sext i1 (.*) to i256$", rhs):
            self.op_counts["sext"] += 1
            return Expr("sext", (self.bool_val(m.group(1)),))
        if m := re.match(r"select i1 (.*), i1 (.*), i1 (.*)$", rhs):
            cond, a, b = m.groups()
            self.op_counts["bool_select"] += 1
            return Expr("bool_select", (self.bool_val(cond), self.bool_val(a), self.bool_val(b)))
        if m := re.match(r"select i1 (.*), i256 (.*), i256 (.*)$", rhs):
            cond, a, b = m.groups()
            self.op_counts["select"] += 1
            return Expr("select", (self.bool_val(cond), self.val(a), self.val(b)))
        if m := re.match(r"call i256 @([^\(]+)\((.*)\)$", rhs):
            name, args = m.groups()
            vals = tuple(self.val(arg.replace("i256 ", "", 1)) for arg in self._split_args(args))
            self.op_counts[f"<REDACTED_FLAG>"] += 1
            return Expr(f"<REDACTED_FLAG>", vals)
        if m := re.match(r"(\w+) i1 (.*), (.*)$", rhs):
            op, a, b = m.groups()
            if op not in {"xor", "and", "or"}:
                raise ValueError(f"unsupported i1 op {rhs}")
            bool_op = {"xor": "bool_xor", "and": "bool_and", "or": "bool_or"}[op]
            self.op_counts[bool_op] += 1
            return Expr(bool_op, (self.bool_val(a), self.bool_val(b)))
        if m := re.match(r"(\w+)(?: nuw| nsw| exact)* i256 (.*), (.*)$", rhs):
            op, a, b = m.groups()
            self.op_counts[op] += 1
            return Expr(op, (self.val(a), self.val(b)))
        raise ValueError(f"unsupported LLVM RHS: {rhs}")

def parse_optimized_ir(path: Path) -> Dict[str, dict]:
    text = path.read_text()
    out: Dict[str, dict] = {}
    pattern = re.compile(r"define i256 @([^\(]+)\([^\)]*\)[^{]*\{\nentry:\n(.*?)\n\}", re.S)
    for m in pattern.finditer(text):
        name, body = m.group(1), m.group(2)
        expr, op_counts = LLVMFunctionParser(body).parse()
        lines = [line for line in body.splitlines() if line.strip() and not line.strip().startswith(";")]
        name_metadata = parse_handler_function_name(name)
        comment_metadata = parse_ir_metadata_comment(body)
        out[name] = {
            "function": name,
            "body": body,
            "expr": expr,
            "used_args": sorted(expr.used_args() & set(ARG_NAMES), key=ARG_NAMES.index),
            "op_counts": dict(op_counts),
            "line_count": len(lines),
            "name_metadata": name_metadata,
            "comment_metadata": comment_metadata,
        }
    return out

def eval_expr(expr: Expr, env: Dict[str, int]) -> Any:
    op = expr.op
    if op == "const":
        return expr.args[0] & MASK
    if op == "var":
        return env[expr.args[0]] & MASK
    if op == "bool":
        return bool(expr.args[0])
    if op == "not_bool":
        return not eval_expr(expr.args[0], env)
    if op in {"bool_xor", "bool_and", "bool_or"}:
        a, b = bool(eval_expr(expr.args[0], env)), bool(eval_expr(expr.args[1], env))
        if op == "bool_xor":
            return a ^ b
        if op == "bool_and":
            return a and b
        return a or b
    if op == "bool_select":
        return eval_expr(expr.args[1], env) if eval_expr(expr.args[0], env) else eval_expr(expr.args[2], env)
    if op in {"add", "sub", "mul", "and", "or", "xor", "shl", "lshr", "ashr"}:
        a, b = (eval_expr(expr.args[0], env), eval_expr(expr.args[1], env))
        if op == "add":
            return (a + b) & MASK
        if op == "sub":
            return (a - b) & MASK
        if op == "mul":
            return (a * b) & MASK
        if op == "and":
            return a & b
        if op == "or":
            return a | b
        if op == "xor":
            return a ^ b
        if op == "shl":
            return ((a > b) if b = 256:
                return MASK if (a >> 255) else 0
            signed = a - MOD if (a >> 255) else a
            return (signed >> b) & MASK
    if op == "icmp":
        pred = expr.args[0]
        a, b = eval_expr(expr.args[1], env), eval_expr(expr.args[2], env)
        if pred == "eq":
            return a == b
        if pred == "ult":
            return a  b
        if pred == "ne":
            return a != b
        raise ValueError(f"unsupported icmp {pred}")
    if op == "zext":
        return 1 if eval_expr(expr.args[0], env) else 0
    if op == "sext":
        return MASK if eval_expr(expr.args[0], env) else 0
    if op == "select":
        return eval_expr(expr.args[1], env) if eval_expr(expr.args[0], env) else eval_expr(expr.args[2], env)
    if op == "call_evm_byte":
        idx, word = eval_expr(expr.args[0], env), eval_expr(expr.args[1], env)
        return ((word >> (8 * (31 - idx))) & 0xFF) if idx  Optional[str]:
    if v is None:
        return None
    return f"<REDACTED_FLAG>"

def snapshot_operands(tl: Any, snap: Any, used_args: Iterable[str]) -> Dict[str, dict]:
    base = tl.value_scratch_base(snap)
    out: Dict[str, dict] = {}
    for i, name in enumerate(LEAF_NAMES):
        if name not in used_args:
            continue
        if i  str:
    return f"handler_seq_{_int_field(result, 'seq')}_id_{_int_field(result, 'dispatch_id')}_key_{_int_field(result, 'key_ref')}"

def summary_results_by_function(summary: Dict[str, Any]) -> Dict[str, dict]:
    """Index trace_llvm_lift summary rows by the stable function name."""
    out: Dict[str, dict] = {}
    for result in summary.get("results", []):
        function = result.get("function") if isinstance(result, dict) else None
        if function is None:
            function = function_name_for(result)
        normalized = dict(result)
        normalized["function"] = function
        normalized["seq"] = _int_field(result, "seq")
        normalized["dispatch_id"] = _int_field(result, "dispatch_id")
        normalized["handler_pc"] = _int_field(result, "handler_pc")
        normalized["key_ref"] = _int_field(result, "key_ref")
        normalized["k"] = _field(result, "k")
        out[function] = normalized
    return out

def map_ir_functions_to_summary(summary: Dict[str, Any], ir_functions: Dict[str, dict]) -> Tuple[Dict[str, dict], List[dict]]:
    """Join parsed optimized IR functions to live selectors through summary rows.

    Optimized LLVM IR keeps the `handler_seq__id__key_` symbol
    name but not source comments, so handler_pc is fail-closed unless a matching
    trace_llvm_lift summary row (or raw unoptimized comment metadata) supplies it.
    """
    by_function = summary_results_by_function(summary)
    mapped: Dict[str, dict] = {}
    unresolved: List[dict] = []
    for name, ir in sorted(ir_functions.items()):
        result = by_function.get(name)
        if result is not None:
            metadata = {
                "function": name,
                "seq": result["seq"],
                "dispatch_id": result["dispatch_id"],
                "handler_pc": result["handler_pc"],
                "key_ref": result["key_ref"],
                "k": result.get("k"),
                "source": "summary",
            }
        elif ir.get("comment_metadata") is not None:
            metadata = dict(ir["comment_metadata"])
            metadata.update({"function": name, "k": None, "source": "unoptimized_ir_comment"})
        else:
            unresolved.append(
                {
                    "function": name,
                    "name_metadata": ir.get("name_metadata") or parse_handler_function_name(name),
                    "reason": "missing summary row with handler_pc for optimized IR function",
                }
            )
            continue
        if metadata["handler_pc"] is None or metadata["key_ref"] is None:
            unresolved.append(
                {
                    "function": name,
                    "name_metadata": ir.get("name_metadata") or parse_handler_function_name(name),
                    "reason": "summary row did not provide handler_pc/key_ref",
                }
            )
            continue
        mapped[name] = {"metadata": metadata, "ir": ir, "selector_key": (metadata["handler_pc"], metadata["key_ref"])}
    return mapped, unresolved
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `project-sekai-ctf/sekaictf-2026`
- Path: `reverse/nevm/solution/pipeline/recover_metaalu_semantics.py`
- Commit: `e35651f972e1c4f355c18427b3063a9ac98fb2cd`
- URL: https://github.com/project-sekai-ctf/sekaictf-2026/blob/e35651f972e1c4f355c18427b3063a9ac98fb2cd/reverse/nevm/solution/pipeline/recover_metaalu_semantics.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
