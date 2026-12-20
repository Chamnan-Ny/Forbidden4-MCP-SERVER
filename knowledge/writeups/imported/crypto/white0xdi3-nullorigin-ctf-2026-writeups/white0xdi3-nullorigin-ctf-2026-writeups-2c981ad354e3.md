# solve

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BEDBEDCD39EF8443`
> Repository: White0xdi3/NullOrigin-CTF-2026-Writeups
> Original path: crypto/10-carillon/solve/solve.py
> Source: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/crypto/10-carillon/solve/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

10-carillon -- solve.

Nothing in the shipped artifacts names a binary quadratic form, a class group,
or an infrastructure. Everything below is read off the two ledgers and the
daemon.

  1. Parse the container. Records are three signed integers plus three 64-bit
     fields. b^2-4ac is CONSTANT across each file -- the triples are forms.
     Its SIGN differs between the two files, and that is the whole stage.
  2. The three trailing fields are uniform until the daemon's bytecode is
     reversed: they are one 192-bit fixed-point accumulator XOR-folded with a
     keystream the machine derives from the record's own coefficients.
  3. ledger-R (D > 0): the accumulator is additive under composition, so
     seq(seal)/seq(genesis) = n. It is written with 56 significant bits, so
     that pins n only to a window of ~2^45.
  4. ledger-I (D < 0): a finite abelian group. quadclassunit gives h a

## Concept

10-carillon -- solve.

Nothing in the shipped artifacts names a binary quadratic form, a class group,
or an infrastructure. Everything below is read off the two ledgers and the
daemon.

  1. Parse the container. Records are three signed integers plus three 64-bit
     fields. b^2-4ac is CONSTANT across each file -- the triples are forms.
     Its SIGN differs between the two files, and that is the whole stage.
  2. The three trailing fields are uniform until the daemon's bytecode is
     reversed: they are one 192-bit fixed-point accumulator XOR-folded with a
     keystream the machine derives from the record's own coefficients.
  3. ledger-R (D > 0): the accumulator is additive under composition, so
     seq(seal)/seq(genesis) = n. It is written with 56 significant bits, so
     that pins n only to a window of ~2^45.
  4. ledger-I (D < 0): a finite abelian group. quadclassunit gives h a

## Objective

Use the documented solve script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solve
- crypto
- Python

## Tools

python, file, pycryptodome, numpy

## Phases

### analysis: Review the documented script

10-carillon -- solve.

Nothing in the shipped artifacts names a binary quadratic form, a class group,
or an infrastructure. Everything below is read off the two ledgers and the
daemon.

  1. Parse the container. Records are three signed integers plus three 64-bit
     fields. b^2-4ac is CONSTANT across each file -- the triples are forms.
     Its SIGN differs between the two files, and that is the whole stage.
  2. The three trailing fields are uniform until the daemon's bytecode is
     reversed: they are one 192-bit fixed-point accumulator XOR-folded with a
     keystream the machine derives from the record's own coefficients.
  3. ledger-R (D > 0): the accumulator is additive under composition, so
     seq(seal)/seq(genesis) = n. It is written with 56 significant bits, so
     that pins n only to a window of ~2^45.
  4. ledger-I (D < 0): a finite abelian group. quadclassunit gives h a

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solve

Run the documented solve script with challenge-specific values.

```python
#!/usr/bin/env python3
"""10-carillon -- solve.

Nothing in the shipped artifacts names a binary quadratic form, a class group,
or an infrastructure. Everything below is read off the two ledgers and the
daemon.

  1. Parse the container. Records are three signed integers plus three 64-bit
     fields. b^2-4ac is CONSTANT across each file -- the triples are forms.
     Its SIGN differs between the two files, and that is the whole stage.
  2. The three trailing fields are uniform until the daemon's bytecode is
     reversed: they are one 192-bit fixed-point accumulator XOR-folded with a
     keystream the machine derives from the record's own coefficients.
  3. ledger-R (D > 0): the accumulator is additive under composition, so
     seq(seal)/seq(genesis) = n. It is written with 56 significant bits, so
     that pins n only to a window of ~2^45.
  4. ledger-I (D  np.ndarray:
    h = np.full(words.shape[0], 0x9E3779B97F4A7C15, dtype=np.uint64)
    m1 = np.uint64(0xFF51AFD7ED558CCD); m2 = np.uint64(0xC4CEB9FE1A85EC53)
    s33 = np.uint64(33); s29 = np.uint64(29); s32 = np.uint64(32)
    for k in range(words.shape[1]):
        h = (h ^ words[:, k]) * m1
        h ^= h >> s33
    out = np.empty((words.shape[0], 3), dtype=np.uint64)
    for j in (1, 2, 3):
        x = h ^ np.uint64(j)
        x ^= x >> s33
        x = x * m1
        x ^= x >> s29
        x = x * m2
        x ^= x >> s32
        out[:, j - 1] = x
    return out

class Ledger:
    def __init__(self, path: pathlib.Path):
        self.path = path
        with path.open("rb") as fh:
            hdr = fh.read(32)
        assert hdr[:4] == b"LDGR", f"{path.name}: not a ledger"
        self.cw = hdr[5]
        self.rec = struct.unpack(" int:
        r = bytes(self.mm[i])
        nw = (3 * self.cw) // 8
        w = np.frombuffer(r[:8 * nw], dtype=" int:
        a, b, c = self.coeffs(i)
        return b * b - 4 * a * c

def main() -> int:
    dist = pathlib.Path(sys.argv[1] if len(sys.argv) > 1
                        else pathlib.Path(__file__).resolve().parent.parent / "dist")
    t0 = time.time()
    pari = cypari2.Pari(); pari.allocatemem(1  0: {D_R > 0} ({D_R.bit_length()} bits)")
    assert D_I  additive")
    assert abs(s2 / sg_R - 2)  1 else 'enough'}")
    assert window >= 2 ** 40

    # chain I's accumulator: the same field, and it says nothing
    sg_I, seal_I_seq = LI.seq(0), LI.seq(LI.count - 1)
    print(f"[05] chain I alone: seq(seal)/seq(genesis) = {seal_I_seq/sg_I:.3f} "
          f"-- the accumulator wrapped; no magnitude here")

    # ---- 3. chain I: the class group ---------------------------------------
    t = time.time()
    cu = pari.quadclassunit(D_I)
    h_I = int(cu[0]); struc = [int(x) for x in cu[1]]
    print(f"[06] quadclassunit(D_I): h = {h_I}, structure {struc} "
          f"({time.time()-t:.2f}s)")

    g = pari.Qfb(*LI.coeffs(0))
    tgt = pari.Qfb(*LI.coeffs(LI.count - 1))
    ident = pari.qfbpow(g, 0)
    M = struc[0]
    fac = pari.factor(M)
    pe = [(int(p), int(e)) for p, e in zip(fac[0], fac[1])]
    # order of the genesis form
    o = M
    for p, e in pe:
        for _ in range(e):
            if pari.qfbpow(g, o // p) == ident:
                o //= p
            else:
                break
    print(f"[07] ord(genesis) = {o} (2^{o.bit_length()-1}+)")

    def bsgs(base, target, order):
        m = int(order ** 0.5) + 1
        tab = {}
        cur = pari.qfbpow(base, 0)
        for j in range(m):
            tab.setdefault(str(cur), j)
            cur = pari.qfbcomp(cur, base)
        factor = pari.qfbpow(base, -m)
        y = target
        for i in range(m + 1):
            j = tab.get(str(y))
            if j is not None:
                return (i * m + j) % order
            y = pari.qfbcomp(y, factor)
        raise RuntimeError("no discrete log")

    t = time.time()
    res, mods = [], []
    for p, e in pe:
        q = p ** e
        if o % q:
            continue
        gq = pari.qfbpow(g, o // q)
        tq = pari.qfbpow(tgt, o // q)
        x = bsgs(gq, tq, q)
        res.append(x); mods.append(q)
    # CRT
    r, m = 0, 1
    for x, q in zip(res, mods):
        while r % q != x:
            r += m
        m *= q
    print(f"[08] Pohlig-Hellman: n = {r} mod {m} ({time.time()-t:.2f}s)")
    assert m == o

    # ---- 4. glue ------------------------------------------------------------
    first = lo + ((r - lo) % m)
    cands = list(range(first, hi + 1, m))
    print(f"[09] candidates satisfying both chains: {len(cands)}")
    assert len(cands) == 1, cands
    n = cands[0]
    print(f"[10] n = {n} ({n.bit_length()} bits)")

    # ---- 5. the key ---------------------------------------------------------
    gen_I = LI.coeffs(0)
    secret = <REDACTED_SECRET>, "big") + h_I.to_bytes(8, "big")
              + b"".join(int(v).to_bytes(16, "big", signed=True) for v in gen_I)
              + int(D_R).to_bytes(36, "big"))
    box = (dist / "carillon.sealed").read_bytes()
    assert box[:8] == b"nOrgBOX1"
    c = AES.new(hashlib.sha256(secret).digest(), AES.MODE_GCM, nonce=box[8:20])
    c.update(SLUG.encode())
    data = json.loads(c.decrypt_and_verify(box[20:-16], box[-16:]))
    share = n.to_bytes(13, "big") + b"".join(
        int(v).to_bytes(16, "big", signed=True) for v in LI.coeffs(LI.count - 1))
    print(f"[11] share bytes for the meta = {share.hex()}")
    print(f"[12] total {time.time()-t0:.1f}s")
    print(data["flag"])
    assert data["flag"].startswith("Null0rigin{") and data["flag"].endswith("}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `White0xdi3/NullOrigin-CTF-2026-Writeups`
- Path: `crypto/10-carillon/solve/solve.py`
- Commit: `fe40f7056c249e9f04e57e76e84496a463c49796`
- URL: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/crypto/10-carillon/solve/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
