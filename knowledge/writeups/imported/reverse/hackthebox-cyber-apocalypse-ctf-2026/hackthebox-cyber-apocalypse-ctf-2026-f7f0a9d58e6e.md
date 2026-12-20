# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-16B70C3CDB8B1882`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: rev/Ringtrue/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/rev/Ringtrue/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** 

## Description

Ringtrue 21st June 2026 Prepared By: Kailash S Challenge Author(s): Kailash S Difficulty: Very Easy

## Concept

We are given a single binary, ringtrue, extracted from the release archive. Let's identify it: We can observe that the binary is not stripped, so its function and data symbols are intact, which will let us read the check and its data directly. Running the binary plays a firmware boot sequence before presenting a console: The boot log is effectively a roadmap, because it names the model and the flag scheme: Looking at these lines, we can observe three things: 1. The authentication check is an 8-8-8-8 MLP (a neural network) with int8 weights and a leaky activation. 2. The weights use symmetric int8 quantization with zero-point 0. 3. The flag ("vault-seal") is an XOR stream keyed by the input (

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Static analysis of an unstripped Linux ELF (a disassembler such as Ghidra, and reading the symbol table).
- Recognising quantized neural-network inference: dense layers, int8 weights, integer accumulators, and an activation.
- Linear algebra: solving a square linear system exactly.

## Tools

python, objdump, file, ghidra

## Phases

### analysis: Initial analysis

We are given a single binary, ringtrue, extracted from the release archive. Let's identify it: We can observe that the binary is not stripped, so its function and data symbols are intact, which will let us read the check and its data directly. Running the binary plays a firmware boot sequence before presenting a console: The boot log is effectively a roadmap, because it names the model and the flag scheme: Looking at these lines, we can observe three things: 1. The authentication check is an 8-8

```bash
file ringtrue
ringtrue: ELF 64-bit LSB pie executable, x86-64, dynamically linked, not stripped
```

**Expected:** [ 0.061200] npu: resonance_core.tflm - MLP 8-8-8-8, int8, leaky ... ok
[ 0.072990] npu: weights symmetric int8 (zp=0), per-tensor scale
[ 0.077553] crypto: vault-seal = xor-stream, key = attunement-derived

### analysis: Static analysis

Because the binary is not stripped, the symbols expose the network directly. The check reduces to a stack of dense (matrix) layers with an activation between them: In other words, the relic accepts an input X if and only if: This is genuine integer neural-network inference: three dense layers, int8 weights accumulated into int64, with a nonlinear activation between them. The named globals provide everything needed: L0_W, L1_W, L2_W (int8 8x8 matrices), L0_B, L1_B, L2_B (int32 bias vectors), and

```c
int64_t leaky(int64_t x) { return x >= 0 ? x : 2 * x; }

void dense(const int8_t W[8][8], const int32_t B[8],
           const int64_t in[8], int64_t out[8]) {
    for (int i = 0; i < 8; i++) {
        int64_t acc = B[i];
        for (int j = 0; j < 8; j++)
            acc += (int64_t)W[i][j] * in[j];   // int8 weight * activation
        out[i] = acc;
    }
}

int nn_forward(const int32_t X[8], int64_t out[8]) {
    int64_t a[8], h[8], in[8];
    for (int i = 0; i < 8; i++) in[i] = X[i];
    dense(L0_W, L0_B, in, a); for (i) h[i] = leaky(a[i]);
    dense(L1_W, L1_B, h,  a); for (i) h[i] = leaky(a[i]);
    dense(L2_W, L2_B, h,  out);
    return out == ECHO_S;   // accept iff the output equals the target
}
```

### analysis: Static analysis (command 2)

Because the binary is not stripped, the symbols expose the network directly. The check reduces to a stack of dense (matrix) layers with an activation between them: In other words, the relic accepts an input X if and only if: This is genuine integer neural-network inference: three dense layers, int8 weights accumulated into int64, with a nonlinear activation between them. The named globals provide everything needed: L0_W, L1_W, L2_W (int8 8x8 matrices), L0_B, L1_B, L2_B (int32 bias vectors), and

Documented artifact:
a0 = L0_W . X  + L0_B ;  h0 = leaky(a0)
a1 = L1_W . h0 + L1_B ;  h1 = leaky(a1)
out = L2_W . h1 + L2_B ;  out == ECHO_S

### analysis: Static analysis (command 3)

Because the binary is not stripped, the symbols expose the network directly. The check reduces to a stack of dense (matrix) layers with an activation between them: In other words, the relic accepts an input X if and only if: This is genuine integer neural-network inference: three dense layers, int8 weights accumulated into int64, with a nonlinear activation between them. The named globals provide everything needed: L0_W, L1_W, L2_W (int8 8x8 matrices), L0_B, L1_B, L2_B (int32 bias vectors), and

```c
uint8_t key[8], ks[32];
for (i = 0; i < 8; i++) key[i] = X[i] & 0xFF;   // the eight samples, low byte of each
sha256(key || counter, ks);                     // keystream = SHA-256 of the samples
for (i = 0; i < VOW_LEN; i++) out[i] = VOW_CIPHER[i] ^ ks[i];
```

### exploitation: Exploitation

Two helpers are needed. lin_solve solves a layer exactly over the rationals (the intermediate values are integers, so an exact solver avoids floating-point error), and leaky_inv undoes the activation: With the matrices, biases, and target read from the ELF symbols (L0_W, L1_W, L2_W, L0_B, L1_B, L2_B, ECHO_S), the inversion walks the forward pass backwards: This recovers X = [83, 97, 108, 116, 67, 114, 119, 110], which is ASCII SaltCrwn, the lost First Mark. The one point to be careful about is o

```python
from fractions import Fraction

def lin_solve(W, y):
    # exact solve of W . v = y ; v is integer
    n = len(W)
    a = [[Fraction(W[i][j]) for j in range(n)] + [Fraction(y[i])] for i in range(n)]
    for c in range(n):
        p = next(r for r in range(c, n) if a[r][c] != 0)
        a[c], a[p] = a[p], a[c]
        a[c] = [v / a[c][c] for v in a[c]]
        for r in range(n):
            if r != c and a[r][c]:
                a[r] = [a[r][k] - a[r][c] * a[c][k] for k in range(n + 1)]
    return [int(a[i][n]) for i in range(n)]

def leaky_inv(h):
    return [v if v >= 0 else v // 2 for v in h]    # negative outputs are even, so v//2 is exact
```

**Expected:** output must be undone before the previous layer is solved, and the negative branch must divide by 2.

### exploitation: Exploitation (command 2)

Two helpers are needed. lin_solve solves a layer exactly over the rationals (the intermediate values are integers, so an exact solver avoids floating-point error), and leaky_inv undoes the activation: With the matrices, biases, and target read from the ELF symbols (L0_W, L1_W, L2_W, L0_B, L1_B, L2_B, ECHO_S), the inversion walks the forward pass backwards: This recovers X = [83, 97, 108, 116, 67, 114, 119, 110], which is ASCII SaltCrwn, the lost First Mark. The one point to be careful about is o

```python
h1 = lin_solve(L2_W, [ECHO_S[i] - L2_B[i] for i in range(8)])   # out -> h1
a1 = leaky_inv(h1)                                              # h1  -> a1
h0 = lin_solve(L1_W, [a1[i] - L1_B[i] for i in range(8)])       # a1  -> h0
a0 = leaky_inv(h0)                                              # h0  -> a0
X  = lin_solve(L0_W, [a0[i] - L0_B[i] for i in range(8)])       # a0  -> X
```

**Expected:** output must be undone before the previous layer is solved, and the negative branch must divide by 2.

### flag_recovery: Getting the flag

With X recovered, we submit the eight samples to the binary, which authenticates and then decrypts and prints the sealed vow: The full solver reads the int8/int32/int64 arrays straight from the ELF symbol table, inverts the three layers with exact rational arithmetic, and runs the binary:

```python
import subprocess, re

def pwn(binpath, X):
    line = " ".join(str(x) for x in X) + "\n"
    out = subprocess.run([binpath], input=line, capture_output=True, text=True).stdout
    out = re.sub(r"\x1b\[[0-9;]*m", "", out)          # strip ANSI colour codes
    m = re.search(r"HTB\{[^}]*\}", out)
    print("flag:", m.group(0) if m else "(not found)")
```

### flag_recovery: Getting the flag (command 2)

With X recovered, we submit the eight samples to the binary, which authenticates and then decrypts and prints the sealed vow: The full solver reads the int8/int32/int64 arrays straight from the ELF symbol table, inverts the three layers with exact rational arithmetic, and runs the binary:

```bash
python3 htb/solver.py
[*] recovered 3-layer int8 MLP from ELF symbols
[+] First Mark samples : [83, 97, 108, 116, 67, 114, 119, 110]
[+] as ASCII           : SaltCrwn
[+] FLAG: <REDACTED_FLAG>
```

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `rev/Ringtrue/README.md`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/rev/Ringtrue/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
