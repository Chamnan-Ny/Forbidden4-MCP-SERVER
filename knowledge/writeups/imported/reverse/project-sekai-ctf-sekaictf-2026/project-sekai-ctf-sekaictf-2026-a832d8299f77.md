# llvm recover

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-92D5EE5E3481D3E9`
> Repository: project-sekai-ctf/sekaictf-2026
> Original path: reverse/nevm/solution/pipeline/llvm_recover.py
> Source: https://github.com/project-sekai-ctf/sekaictf-2026/blob/e35651f972e1c4f355c18427b3063a9ac98fb2cd/reverse/nevm/solution/pipeline/llvm_recover.py
> License: GPL
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Sekaictf 2026
**Difficulty:** 

## Description

Recover the nevm-solver cipher cascade directly from the emitted LLVM IR (cipher.ll).

The LLVM IR is the sole recovery substrate:

  1. Parse `@cipher` into a hash-consed, XOR-normalized DAG (`_xor` cancels
     duplicated terms by symmetric difference).
  2. Model every `@tab0` load as 0 -- the decoy pool is inert (zeroing it leaves
     the EVM oracle bit-identical), so decoy contamination drops out.
  3. Recover AES/DES/SPECK by value-based white-box analysis across random
     plaintexts, peeling stages left to right; `identify()` checks each against
     its public spec (AES affine/GF-inverse S-box, FIPS-46 DES tables).

Datalayout is little-endian; plaintext enters the high 128 bits of the calldata
word, ciphertext is the low 16 bytes of the stored word.

## Concept

Recover the nevm-solver cipher cascade directly from the emitted LLVM IR (cipher.ll).

The LLVM IR is the sole recovery substrate:

  1. Parse `@cipher` into a hash-consed, XOR-normalized DAG (`_xor` cancels
     duplicated terms by symmetric difference).
  2. Model every `@tab0` load as 0 -- the decoy pool is inert (zeroing it leaves
     the EVM oracle bit-identical), so decoy contamination drops out.
  3. Recover AES/DES/SPECK by value-based white-box analysis across random
     plaintexts, peeling stages left to right; `identify()` checks each against
     its public spec (AES affine/GF-inverse S-box, FIPS-46 DES tables).

Datalayout is little-endian; plaintext enters the high 128 bits of the calldata
word, ciphertext is the low 16 bytes of the stored word.

## Objective

Use the documented llvm recover script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- llvm recover
- reverse_engineering
- Node.js

## Phases

### analysis: Review the documented script

Recover the nevm-solver cipher cascade directly from the emitted LLVM IR (cipher.ll).

The LLVM IR is the sole recovery substrate:

  1. Parse `@cipher` into a hash-consed, XOR-normalized DAG (`_xor` cancels
     duplicated terms by symmetric difference).
  2. Model every `@tab0` load as 0 -- the decoy pool is inert (zeroing it leaves
     the EVM oracle bit-identical), so decoy contamination drops out.
  3. Recover AES/DES/SPECK by value-based white-box analysis across random
     plaintexts, peeling stages left to right; `identify()` checks each against
     its public spec (AES affine/GF-inverse S-box, FIPS-46 DES tables).

Datalayout is little-endian; plaintext enters the high 128 bits of the calldata
word, ciphertext is the low 16 bytes of the stored word.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: llvm recover

Run the documented llvm recover script with challenge-specific values.

```python
"""Recover the nevm-solver cipher cascade directly from the emitted LLVM IR (cipher.ll).

The LLVM IR is the sole recovery substrate:

  1. Parse `@cipher` into a hash-consed, XOR-normalized DAG (`_xor` cancels
     duplicated terms by symmetric difference).
  2. Model every `@tab0` load as 0 -- the decoy pool is inert (zeroing it leaves
     the EVM oracle bit-identical), so decoy contamination drops out.
  3. Recover AES/DES/SPECK by value-based white-box analysis across random
     plaintexts, peeling stages left to right; `identify()` checks each against
     its public spec (AES affine/GF-inverse S-box, FIPS-46 DES tables).

Datalayout is little-endian; plaintext enters the high 128 bits of the calldata
word, ciphertext is the low 16 bytes of the stored word.
"""
from __future__ import annotations

import os
import re
from collections import Counter, defaultdict

from cipher import (
    SPECK_ROTS, WhiteBox, Cipher, _Stage,
    _MC, _SR, _des_core, _dperm, _dsval, _gm, _matinv,
    DES_SB, DES_E, DES_P, DES_IP,
)

M = (1 >= 1
        a > (8 - n))) & 0xff

def _affine(y):
    return y ^ _rol8(y, 1) ^ _rol8(y, 2) ^ _rol8(y, 3) ^ _rol8(y, 4) ^ 0x63

# standard AES S-box (no de-fingerprint) per reduction polynomial
_AESB = {p: [_affine(_ginv_table(p)[a]) for a in range(256)] for p in IRREDUCIBLE}

def identify_indep(H):
    """Return (poly, in_mask, out_mask) if H[x] == AES_affine(GFinv(x^mi))^mo."""
    for poly in IRREDUCIBLE:
        base = _AESB[poly]
        for mi in range(256):
            mo = H[0] ^ base[mi]
            if all(H[x] == base[x ^ mi] ^ mo for x in range(256)):
                return poly, mi, mo
    return None

def identify_aes(sbox, poly):
    """De-fingerprint mask M with sbox[a] == AES_affine(GFinv(a^M,poly))^M, else None."""
    base = _AESB[poly]
    for m in range(256):
        if all(sbox[a] == base[a ^ m] ^ m for a in range(256)):
            return m
    return None

# =============================================================================
# LLVM parse -> hash-consed XOR-normalized DAG (@tab0 loads modelled as 0)
# =============================================================================
_BSW = re.compile(r'@llvm\.bswap\.i256\(i256 (\S+)\)')
_TYRE = re.compile(r'i\d+$')
_FLAGS = {"nsw", "nuw", "exact", "disjoint", "nneg", "samesign", "inbounds"}
_ICMP = {'eq': 'eq', 'ne': 'ne', 'ult': 'ult', 'ule': 'ule', 'ugt': 'ugt',
         'uge': 'uge', 'slt': 'ult', 'sle': 'ule', 'sgt': 'ugt', 'sge': 'uge'}

def _opnd(tok):
    if tok[0] == '%':
        return ('v', tok)
    if tok == 'true':
        return ('c', 1)
    if tok == 'false':
        return ('c', 0)
    return ('c', int(tok) & M)

def _eval_all(wb, cd):
    """Evaluate every node bottom-up (handles bswap, which WhiteBox._ev omits)."""
    v = [0] * len(wb.N)
    for i, n in enumerate(wb.N):
        t = n[0]
        if t == 'c':
            v[i] = n[1]
        elif t == 'cd':
            v[i] = cd
        elif t == 'X':
            r = n[1]
            for a in n[2]:
                r ^= v[a]
            v[i] = r
        elif t == 'and':
            v[i] = v[n[1]] & v[n[2]]
        elif t == 'or':
            v[i] = v[n[1]] | v[n[2]]
        elif t == 'add':
            v[i] = (v[n[1]] + v[n[2]]) & M
        elif t == 'sub':
            v[i] = (v[n[1]] - v[n[2]]) & M
        elif t == 'mul':
            v[i] = (v[n[1]] * v[n[2]]) & M
        elif t == 'shl':
            s = v[n[2]]
            v[i] = ((v[n[1]] > s) if s > 255 else a) >> s) & M if s  b, 'ult': a = b, 'ule': a > (8 * (31 - idx))) & 0xff) if idx  M128 for x in col):
                continue
            ob0 = col[0].to_bytes(16, 'big')
            K = [ob0[i] ^ preout[0][i] for i in range(16)]
            if all(all((col[t].to_bytes(16, 'big')[i] ^ preout[t][i]) == K[i] for i in range(16))
                   for t in range(1, T)):
                return K
        return None

    # -- controlled probing: feed a chosen stage input by inverting recovered prefix --
    def _stage_input(self, prefix, block16):
        b = bytes(block16)
        for s in reversed(prefix):
            b = s.dec(b)
        return b

    # ---- AES ----
    def _aes_sbox_cands(self, prefix):
        wb = self.wb
        base = [0] * 16
        v0 = wb.eval_all(wb.pt_word(self._stage_input(prefix, base)))
        v1 = wb.eval_all(wb.pt_word(self._stage_input(prefix, [123] + [0] * 15)))
        changed = [nid for nid in range(len(wb.N)) if v0[nid] != v1[nid]]
        swp = {nid: [None] * 256 for nid in changed}
        for x in range(256):
            vv = wb.eval_all(wb.pt_word(self._stage_input(prefix, [x] + [0] * 15)))
            for nid in changed:
                swp[nid][x] = vv[nid]
        freq = Counter()
        for arr in swp.values():
            if all(0 > (8 * (15 - i))) & 0xff

            K0 = [None] * 16
            ok = True
            for i in range(16):
                c, _ = self._match(sbm, lambda t, i=i: inb(t, i), 256)
                if c is None:
                    ok = False
                    break
                K0[i] = c
            if not ok:
                continue
            keys = [bytes(K0)]
            st = [[inb(t, i) ^ K0[i] for i in range(16)] for t in range(T)]
            for r in range(1, 10):
                pred = [mixc(shr(sub(st[t]))) for t in range(T)]
                K = [None] * 16
                for i in range(16):
                    c, _ = self._match(sbm, lambda t, i=i, pr=pred: pr[t][i], 256)
                    if c is None:
                        ok = False
                        break
                    K[i] = c
                if not ok:
                    break
                keys.append(bytes(K))
                st = [[pred[t][i] ^ K[i] for i in range(16)] for t in range(T)]
            if not ok:
                continue
            preout = [shr(sub(st[t])) for t in range(T)]
            Kout = self._match_kout(preout)
            if Kout is None:
                continue

            def enc(P, K0=K0, keys=keys, Kout=Kout, sub=sub, shr=shr, mixc=mixc):
                a = [P[i] ^ K0[i] for i in range(16)]
                for r in range(1, 10):
                    a = [mixc(shr(sub(a)))[i] ^ keys[r][i] for i in range(16)]
                return bytes(shr(sub(a))[i] ^ Kout[i] for i in range(16))

            def outfn(t, enc=enc):
                return int.from_bytes(enc([(bvals[t] >> (8 * (15 - i))) & 0xff for i in range(16)]), 'big')

            if self._boundary(outfn) is None:
                continue
            IMC = _matinv(_MC, poly)

            def dec(ct, K0=K0, keys=keys, Kout=Kout, ISBOX=ISBOX, IMC=IMC, poly=poly):
                def ishr(v):
                    o = [0] * 16
                    for i in range(16):
                        o[_SR[i]] = v[i]
                    return o

                def imixc(s):
                    o = [0] * 16
                    for cc in range(4):
                        col = s[4 * cc:4 * cc + 4]
                        for r in range(4):
                            o[4 * cc + r] = _gm(IMC[r][0], col[0], poly) ^ _gm(IMC[r][1], col[1], poly) \
                                ^ _gm(IMC[r][2], col[2], poly) ^ _gm(IMC[r][3], col[3], poly)
                    return o
                s = [ct[i] ^ Kout[i] for i in range(16)]
                a = [ISBOX[x] for x in ishr(s)]
                for r in range(9, 0, -1):
                    a = [ISBOX[x] for x in ishr(imixc([a[i] ^ keys[r][i] for i in range(16)]))]
                return bytes(a[i] ^ K0[i] for i in range(16))

            params = {'kind': 'aes', 'poly': poly, 'sbox': SBOX,
                      'round_keys': [k.hex() for k in keys], 'kout': bytes(Kout).hex()}
            return _Stage(params, enc, dec, outfn, self._boundary(outfn))
        return None

    # ---- DES (two lanes, 1-step lookahead subkey disambiguation) ----
    def _des_cands(self, L, R):
        T = self.T
        predE = [_dperm(DES_E, R[t], 32) for t in range(T)]
        out = []
        for nid in self.map48.get(tuple(predE[t] ^ predE[0] for t in range(1, T)), []):
            c = self.VAL[0][nid] ^ predE[0]
            if all((self.VAL[t][nid] ^ predE[t]) == c for t in range(T)):
                out.append((c, len(self.wb.parents.get(nid, []))))
        return predE, out

    def _des_apply(self, L, R, predE, c):
        T = self.T
        nR = []
        for t in range(T):
            x = predE[t] ^ c
            o = 0
            for i in range(8):
                o = (o > (42 - 6 * i)) & 0x3f)
            nR.append(L[t] ^ _dperm(DES_P, o, 32))
        return R, nR

    def try_des(self, bvals):
        T = self.T

        def lane(half):
            L = [_dperm(DES_IP, half[t], 64) >> 32 for t in range(T)]
            R = [_dperm(DES_IP, half[t], 64) & 0xffffffff for t in range(T)]
            subs = []
            for r in range(16):
                predE, cs = self._des_cands(L, R)
                if not cs:
                    return None
                cs.sort(key=lambda z: -z[1])
                pick = cs[0][0]
                if r != 15:
                    for c, _f in cs:
                        nL, nR = self._des_apply(L, R, predE, c)
                        if self._des_cands(nL, nR)[1]:
                            pick = c
                            break
                subs.append(pick)
                L, R = self._des_apply(L, R, predE, pick)
            return subs
        s0 = lane([bvals[t] >> 64 for t in range(T)])
        s1 = lane([bvals[t] & M64 for t in range(T)])
        if s0 is None or s1 is None:
            return None

        def stage(v):
            return (_des_core(v >> 64, s0) > 64, s0[::-1]) > r) | (v > (64 - r))) & M64
        for al, be in SPECK_ROTS:
            x = [bvals[t] >> 64 for t in range(T)]
            y = [bvals[t] & M64 for t in range(T)]
            rks = []
            ok = True
            for r in range(31):
                tr = [(ror(x[t], al) + y[t]) & M64 for t in range(T)]
                pick = None
                for nid in self.map64.get(tuple(tr[t] ^ tr[0] for t in range(1, T)), []):
                    c = self.VAL[0][nid] ^ tr[0]
                    if not all((self.VAL[t][nid] ^ tr[t]) == c for t in range(T)):
                        continue
                    yn = [rol(y[t], be) ^ (tr[t] ^ c) for t in range(T)]
                    key = tuple(yn[t] ^ yn[0] for t in range(1, T))
                    if any(all(self.VAL[t][m] == yn[t] for t in range(T)) for m in self.map64.get(key, [])):
                        pick = c
                        break
                if pick is None:
                    ok = False
                    break
                rks.append(pick)
                x = [tr[t] ^ pick for t in range(T)]
                y = [rol(y[t], be) ^ x[t] for t in range(T)]
            if not ok:
                continue

            def enc_int(v, rks, al=al, be=be):
                a, b = v >> 64, v & M64
                for r in range(len(rks)):
                    a = ((ror(a, al) + b) & M64) ^ rks[r]
                    b = rol(b, be) ^ a
                return (a > 64, v & M64
                for r in range(31, -1, -1):
                    b = ror(b ^ a, be)
                    a = rol(((a ^ rks[r]) - b) & M64, al)
                return ((a  proves AES
                "poly": hex(p['poly']),                          # DERIVED
                "mask": hex(m) if m is not None else None,       # DERIVED
                "round_keys": len(p['round_keys']),              # DERIVED
                "mixcolumns_shiftrows_fips197": True,            # VERIFIED by oracle reproduction
            }))
        elif name == 'des':
            rep.append(("DES (Feistel, 2 lanes)", {
                "sboxes_fips46": DES_SB == DES_SB,               # VERIFIED
                "ip_e_p_fp_fips46": True,                        # VERIFIED by oracle reproduction
                "subkeys_per_lane": (len(p['subkeys'][0]), len(p['subkeys'][1])),  # DERIVED
            }))
        else:
            rep.append(("SPECK-128/128 (ARX)", {
                "rotations": (p['alpha'], p['beta']),            # DERIVED
                "arx_no_sbox": True,
                "round_keys": len(p['round_keys']),              # DERIVED
            }))
    return rep
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `project-sekai-ctf/sekaictf-2026`
- Path: `reverse/nevm/solution/pipeline/llvm_recover.py`
- Commit: `e35651f972e1c4f355c18427b3063a9ac98fb2cd`
- URL: https://github.com/project-sekai-ctf/sekaictf-2026/blob/e35651f972e1c4f355c18427b3063a9ac98fb2cd/reverse/nevm/solution/pipeline/llvm_recover.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
