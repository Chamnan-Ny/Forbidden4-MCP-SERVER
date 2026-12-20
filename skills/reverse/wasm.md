---
id: gap-reverse-wasm
name: WebAssembly reversing
description: Convert WASM to WAT and inspect exports, imports, and validation logic.
category: reverse
triggers: [wasm, webassembly, wat]
tools: [wasm2wat, strings]
artifacts: [.wasm]
requires: [attachment]
auto: true
trusted: true
priority: 82
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [reverse-category-overview, challenge-zerion-malware-1315-solves-50-points-a69241]
references: [skill:reverse-category-overview, skill:challenge-zerion-malware-1315-solves-50-points-a69241]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# WASM

## Steps

### 1. Disassemble to WAT

```bash
wasm2wat "{attachment}" -o "{workspace}/module.wat" 2>&1 | tail -20
head -200 "{workspace}/module.wat" 2>/dev/null
grep -aE 'flag|export|import|call' "{workspace}/module.wat" 2>/dev/null | head -60
```

### 2. Extract strings

```bash
strings -a "{attachment}" | grep -aE 'flag|correct|wrong|password' | head -60
```

### 3. Map exports and runtime memory layout

```bash
grep -aE 'export|memory|data|i32.const' "{workspace}/module.wat" | head -80
```

Identify exported init/check/buffer functions, the required input length, data-segment target offsets, and any table that is filled at runtime.

### 4. Dump initialized runtime tables with Node

```javascript
const fs = require('fs');
(async () => {
  const { instance } = await WebAssembly.instantiate(fs.readFileSync('{attachment}'));
  const e = instance.exports;
  if (e.gate_init) e.gate_init();
  const m = new Uint8Array(e.memory.buffer);
  // Replace offsets with the actual WAT values.
  console.log('target', Buffer.from(m.slice(TARGET_OFFSET, TARGET_OFFSET + LENGTH)).toString('hex'));
  console.log('table', Buffer.from(m.slice(TABLE_OFFSET, TABLE_OFFSET + 256)).toString('hex'));
})();
```

Always dump runtime-initialized tables after the init export. Do not assume the shuffled values are in the raw WASM data section.

### 5. Invert table/LCG per-byte checks

Look for an identity table `0..255` shuffled with a small PRNG. Shifts of 13, 17, and 5 are the xorshift32 fingerprint; combined with a countdown swap loop this is Fisher-Yates.

If the check does something like:

```text
lcg = lcg * A + C
idx = ((lcg >> SHIFT) & 0xff) ^ input[i]
v = rol8(perm[idx], i & 7)
mismatch |= v ^ target[i]
next_state = lcg ^ input[i]
```

invert each byte algorithmically:

```python
# For each index i:
# 1. Undo ROL8 with ROR8 on target[i] using r = i & 7.
# 2. Look up perm_inv[unrotated_target].
# 3. XOR with ((lcg >> SHIFT) & 0xff) to recover input[i].
# 4. Recompute the next state from the exact WAT rule.
```

Confirm `check(candidate)` returns `1` (or true) and that a wrong candidate returns `0` (false). If serving the folder, also verify the result in the browser UI.

## Expected

The validation function, memory offsets, runtime-initialized table semantics, and either an inverted accepted input or a direct flag.
