# solve

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1C1E341C49BFD658`
> Repository: White0xdi3/NullOrigin-CTF-2026-Writeups
> Original path: crypto/12-lastpage/solve/solve.py
> Source: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/crypto/12-lastpage/solve/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

12-lastpage -- solve.

The jar's security note is true and irrelevant.  Recovering the rank
decomposition of a 3-tensor is NP-hard in the worst case; this instance is not
a worst case.  With R = n and A, B, C invertible the decomposition is unique by
Kruskal (2n + 2 <= 3n) and computable in polynomial time by Jennrich's
simultaneous diagonalisation:

    M(w) = sum_k w_k T[:,:,k] = A diag(C^T w) B^T
    M(w1) M(w2)^-1            = A diag(d1/d2) A^-1

so the columns of A are the eigenvectors of a pencil.  Over F_p the pencil's
characteristic polynomial splits completely -- probability ~1/n! for a random
matrix, which is the only structural tell left once the unfolding is full rank.

Run:  python3 solve/solve.py [dist_dir]

## Concept

12-lastpage -- solve.

The jar's security note is true and irrelevant.  Recovering the rank
decomposition of a 3-tensor is NP-hard in the worst case; this instance is not
a worst case.  With R = n and A, B, C invertible the decomposition is unique by
Kruskal (2n + 2 <= 3n) and computable in polynomial time by Jennrich's
simultaneous diagonalisation:

    M(w) = sum_k w_k T[:,:,k] = A diag(C^T w) B^T
    M(w1) M(w2)^-1            = A diag(d1/d2) A^-1

so the columns of A are the eigenvectors of a pencil.  Over F_p the pencil's
characteristic polynomial splits completely -- probability ~1/n! for a random
matrix, which is the only structural tell left once the unfolding is full rank.

Run:  python3 solve/solve.py [dist_dir]

## Objective

Use the documented solve script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solve
- crypto
- Python

## Tools

python, pycryptodome, numpy

## Phases

### analysis: Review the documented script

12-lastpage -- solve.

The jar's security note is true and irrelevant.  Recovering the rank
decomposition of a 3-tensor is NP-hard in the worst case; this instance is not
a worst case.  With R = n and A, B, C invertible the decomposition is unique by
Kruskal (2n + 2 <= 3n) and computable in polynomial time by Jennrich's
simultaneous diagonalisation:

    M(w) = sum_k w_k T[:,:,k] = A diag(C^T w) B^T
    M(w1) M(w2)^-1            = A diag(d1/d2) A^-1

so the columns of A are the eigenvectors of a pencil.  Over F_p the pencil's
characteristic polynomial splits completely -- probability ~1/n! for a random
matrix, which is the only structural tell left once the unfolding is full rank.

Run:  python3 solve/solve.py [dist_dir]

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solve

Run the documented solve script with challenge-specific values.

```python
#!/usr/bin/env python3
"""12-lastpage -- solve.

The jar's security note is true and irrelevant.  Recovering the rank
decomposition of a 3-tensor is NP-hard in the worst case; this instance is not
a worst case.  With R = n and A, B, C invertible the decomposition is unique by
Kruskal (2n + 2  int:
    dist = pathlib.Path(sys.argv[1] if len(sys.argv) > 1
                        else pathlib.Path(__file__).resolve().parent.parent / "dist")
    t_all = time.time()
    p, n, T = load_tensor(dist / "records.bin")
    pari = cypari2.Pari()
    pari.allocatemem(1  A ({time.time()-t:.1f}s)")

    t = time.time()
    Ainv = inverse(A, p)
    S0 = mm(Ainv, T[:, :, 0], p)                 # row r = C[0,r] * b_r
    B = np.empty((n, n), dtype=np.int64)
    piv = np.empty(n, dtype=np.int64)
    for r in range(n):
        row = S0[r]
        j = int(np.nonzero(row)[0][0])
        piv[r] = j
        B[:, r] = row * inv_elem(row[j], p) % p
    C = np.empty((n, n), dtype=np.int64)
    for k in range(n):
        Sk = mm(Ainv, T[:, :, k], p)
        C[k, :] = [int(Sk[r, piv[r]]) for r in range(n)]
    print(f"[06] B and C by two linear solves ({time.time()-t:.1f}s)")

    for k in (0, 1, n // 2, n - 1):
        assert np.array_equal(mm((A * C[k, :]) % p, B.T, p), T[:, :, k]), "reconstruction failed"
    print("[07] reconstruction verified on 4 slices")

    # ---- canonical order fixed by the jar resource ------------------------
    A, B, C = A % p, B % p, C % p
    for r in range(n):
        i = int(np.nonzero(A[:, r])[0][0]); a0 = int(A[i, r])
        A[:, r] = A[:, r] * inv_elem(a0, p) % p
        C[:, r] = C[:, r] * a0 % p
        j = int(np.nonzero(B[:, r])[0][0]); b0 = int(B[j, r])
        B[:, r] = B[:, r] * inv_elem(b0, p) % p
        C[:, r] = C[:, r] * b0 % p
    order = sorted(range(n), key=lambda r: (A[:, r].tobytes(), B[:, r].tobytes(),
                                            C[:, r].tobytes()))
    A, B, C = A[:, order], B[:, order], C[:, order]
    blob = b"".join(m[:, r].astype("<u4").tobytes()
                    for m in (A, B, C) for r in range(n))
    secret = <REDACTED_SECRET>
    print(f"[08] canonical factor digest = {secret.hex()}")

    box = (dist / "lastpage.sealed").read_bytes()
    assert box[:8] == b"nOrgBOX1"
    c = AES.new(hashlib.sha256(secret).digest(), AES.MODE_GCM, nonce=box[8:20])
    c.update(SLUG.encode())
    data = json.loads(c.decrypt_and_verify(box[20:-16], box[-16:]))
    print(f"[09] total {time.time()-t_all:.1f}s")
    print(data["flag"])
    assert data["flag"].startswith("Null0rigin{") and data["flag"].endswith("}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `White0xdi3/NullOrigin-CTF-2026-Writeups`
- Path: `crypto/12-lastpage/solve/solve.py`
- Commit: `fe40f7056c249e9f04e57e76e84496a463c49796`
- URL: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/crypto/12-lastpage/solve/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
