# solve

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-01CA454B9D6CA602`
> Repository: UofTCTF/uoftctf-2026-chals-public
> Original path: uoft-lfsr-labyrinth/solve/solve.py
> Source: https://github.com/UofTCTF/uoftctf-2026-chals-public/blob/8519e2bb29b3e49b0e48a2078728f9fc6e6cb0ac/uoft-lfsr-labyrinth/solve/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Uoftctf 2026 Chals Public
**Difficulty:** 

## Description

solver.

It does four steps:
1) Read public data (taps, keystream, filter ANF).
2) Build one small annihilator polynomial for z=0 and z=1 (degree <= 3).
3) Encode the LFSR + annihilator equations to CNF and solve with SAT.
4) Derive the key from the recovered 48-bit state and decrypt.

## Concept

solver.

It does four steps:
1) Read public data (taps, keystream, filter ANF).
2) Build one small annihilator polynomial for z=0 and z=1 (degree <= 3).
3) Encode the LFSR + annihilator equations to CNF and solve with SAT.
4) Derive the key from the recovered 48-bit state and decrypt.

## Objective

Use the documented solve script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solve
- miscellaneous

## Tools

pycryptodome

## Phases

### analysis: Review the documented script

solver.

It does four steps:
1) Read public data (taps, keystream, filter ANF).
2) Build one small annihilator polynomial for z=0 and z=1 (degree <= 3).
3) Encode the LFSR + annihilator equations to CNF and solve with SAT.
4) Derive the key from the recovered 48-bit state and decrypt.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solve

Run the documented solve script with challenge-specific values.

```python
"""
solver.

It does four steps:
1) Read public data (taps, keystream, filter ANF).
2) Build one small annihilator polynomial for z=0 and z=1 (degree > i) & 1 for i in range(7)]
        f_tt.append(eval_anf(bits, filter_terms))

    # Build rows (bitmasks of monomials that evaluate to 1) where f == target_side.
    rows = []
    for mask, val in enumerate(f_tt):
        if val != target_side:
            continue
        bits = [(mask >> i) & 1 for i in range(7)]
        row = 0
        for j, mon in enumerate(mons):
            v = 1
            for i in mon:
                v &= bits[i]
                if not v:
                    break
            if v:
                row |= 1 > c) & 1), None)
            if pr is None:
                continue
            rows[r], rows[pr] = rows[pr], rows[r]
            pivot_row = rows[r]
            pivots[c] = pivot_row
            for i in range(len(rows)):
                if i != r and ((rows[i] >> c) & 1):
                    rows[i] ^= pivot_row
            r += 1
            if r == len(rows):
                break

        pivot_cols = set(pivots.keys())
        free_cols = [c for c in range(ncols) if c not in pivot_cols]
        pivot_items = sorted(pivots.items(), reverse=True)

        basis = []
        for fcol in free_cols:
            vec = 1 > i) & 1]
    return poly

def solve_instance(data):
    L = data["L"]
    fb = data["feedback_taps"]
    ftaps = data["filter_taps"]
    terms = [tuple(t) for t in data["filter_terms"]]
    ks = data["keystream"]

    # Single annihilator per side (degree <=3).
    ann_f = build_annihilator(terms, target_side=1)
    ann_f1 = build_annihilator(terms, target_side=0)

    pool = IDPool(start_from=L + 1)
    cnf = CNF()

    # b[t]: state[0]=b[t], state[1]=b[t-1], ...
    tmin, tmax = - (L - 1), len(ks)
    b = {t: pool.id() for t in range(tmin, tmax + 1)}

    def and2(a, bvar):
        # o = a AND bvar
        o = pool.id()
        cnf.extend([[-a, -bvar, o], [a, -o], [bvar, -o]])
        return o

    def xor2(a, bvar):
        # o = a XOR bvar
        o = pool.id()
        cnf.extend([[-a, -bvar, -o], [-a, bvar, o], [a, -bvar, o], [a, bvar, -o]])
        return o

    def xor_chain(vs):
        if len(vs) == 1:
            return vs[0]
        cur = vs[0]
        for v in vs[1:]:
            cur = xor2(cur, v)
        return cur

    # LFSR recurrence: b[t+1] = xor(feedback taps)
    for t in range(0, len(ks)):
        taps = [b[t - off] for off in fb]
        eq = xor_chain([b[t + 1]] + taps)
        cnf.append([-eq])  # XOR(...) == 0

    # Annihilator equations per timestep (pick annihilator based on keystream bit)
    for t, z in enumerate(ks):
        taps = [b[t - off] for off in ftaps]
        poly = ann_f if z == 1 else ann_f1
        rhs = 0
        mon_vars = []
        for mon in poly:
            if len(mon) == 0:
                rhs ^= 1
            elif len(mon) == 1:
                mon_vars.append(taps[mon[0]])
            else:
                cur = taps[mon[0]]
                for idx in mon[1:]:
                    cur = and2(cur, taps[idx])
                mon_vars.append(cur)
        eq = xor_chain(mon_vars)
        cnf.append([eq] if rhs else [-eq])

    # Direct keystream checks to prune spurious solutions.
    check_count = min(40, len(ks))
    for t in range(check_count):
        taps = [b[t - off] for off in ftaps]
        rhs = 0
        mon_vars = []
        for mon in terms:
            if len(mon) == 0:
                rhs ^= 1
            elif len(mon) == 1:
                mon_vars.append(taps[mon[0]])
            else:
                cur = taps[mon[0]]
                for idx in mon[1:]:
                    cur = and2(cur, taps[idx])
                mon_vars.append(cur)
        zvar = xor_chain(mon_vars)
        want = ks[t] ^ rhs
        cnf.append([zvar] if want else [-zvar])

    solver = Glucose4(bootstrap_with=cnf.clauses)
    assert solver.solve()
    model = set(solver.get_model())

    def val(var):
        return 1 if var in model else 0

    state_bits = [val(b[-i]) for i in range(0, L)]
    return state_bits

def main():
    data = json.load(open("challenge.json"))
    state_bits = solve_instance(data)
    pt = crypto.decrypt(bytes.fromhex(data["nonce"]), bytes.fromhex(data["ct"]), state_bits)
    print(pt.decode())

if __name__ == "__main__":
    main()
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `UofTCTF/uoftctf-2026-chals-public`
- Path: `uoft-lfsr-labyrinth/solve/solve.py`
- Commit: `8519e2bb29b3e49b0e48a2078728f9fc6e6cb0ac`
- URL: https://github.com/UofTCTF/uoftctf-2026-chals-public/blob/8519e2bb29b3e49b0e48a2078728f9fc6e6cb0ac/uoft-lfsr-labyrinth/solve/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
