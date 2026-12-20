# Inside

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7DAA7E474CE472EB`
> Repository: hax1ng/r3ctf-2026-writeups
> Original path: crypto/inside.md
> Source: https://github.com/hax1ng/r3ctf-2026-writeups/blob/9fba9f3c4edbdf007c3b05ae0144795728fbf69e/crypto/inside.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `elliptic_curve`
**Platform:** Unknown
**Difficulty:** 

## Description

The server wants us to prove knowledge of an RLWE secret without actually giving us the secret. The proof system lets us freely choose the statements being proved — so we craft them so every statement is the group identity, making a zero-witness trivial proof valid. One statement stubbornly stays nonzero due to public data, so we cancel it with the free commitment slot and then run an honest proof for the one sub-statement we do have a witness for.

## Concept

This is a classic Fiat-Shamir soundness failure caused by allowing the prover to influence the statement. The key insight: In a Sigma protocol, if the statement Y is the group identity O (the "zero" of elliptic curve arithmetic), then the verification equation becomes: So you just need φ(z) == R for any z. The trivially satisfying choice: pick z = [0, 0, ..., 0] (all zeros). Then φ(z) = [O, O, ..., O]. Set R = [O, O, ..., O]. Now φ(z) = R trivially, and it verifies with no witness at all. So the plan is: get Y0, Y1, Y2 all equal to the all-O vector. Then all three sub-proofs are trivial zero-witness forgeries. Making Y1 all-O: Looking at encode(), Y1 entries are just aux[1][i][j]. Set aux[1]

## Objective

Reproduce the documented solution for Inside and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Initial Recon
- Initial Recon (command 2)
- Initial Recon (command 3)
- The Vulnerability / Trick

## Tools

python, sage

## Phases

### recon: Initial Recon

The challenge title and flavor text immediately suggest looking for a soundness gap in the zero-knowledge proof system. Soundness is the property that says "you can't convince an honest verifier of a false statement" — in other words, you can't fake a proof without the actual witness. Let's understand the moving parts first. RLWE in one sentence: RLWE (Ring Learning With Errors) is a hard lattice problem. You pick secret s and tiny error e in a polynomial ring, compute b = a·s + e (mod x^n+1, mo

Documented artifact:
φ(z) == R + c·Y

**Expected:** revealing it.

### recon: Initial Recon (command 2)

The challenge title and flavor text immediately suggest looking for a soundness gap in the zero-knowledge proof system. Soundness is the property that says "you can't convince an honest verifier of a false statement" — in other words, you can't fake a proof without the actual witness. Let's understand the moving parts first. RLWE in one sentence: RLWE (Ring Learning With Errors) is a hard lattice problem. You pick secret s and tiny error e in a polynomial ring, compute b = a·s + e (mod x^n+1, mo

```python
def verify(self, crs, aux, proof):
    try:
        sts = self.encode(aux, crs)
        assert len(sts) == len(proof)
        return all(
            MaurerProof(st=st).verify(proof)
            for st, proof in zip(sts, proof)
        )
    except:
        return False
```

**Expected:** revealing it.

### recon: Initial Recon (command 3)

The challenge title and flavor text immediately suggest looking for a soundness gap in the zero-knowledge proof system. Soundness is the property that says "you can't convince an honest verifier of a false statement" — in other words, you can't fake a proof without the actual witness. Let's understand the moving parts first. RLWE in one sentence: RLWE (Ring Learning With Errors) is a hard lattice problem. You pick secret s and tiny error e in a polynomial ring, compute b = a·s + e (mod x^n+1, mo

```python
def verify(self, proof):
    phi, Y = self.st
    R, z = proof
    c = self.oracle(str(R).encode() + str(Y).encode() + str(phi).encode())
    return all(Zi == Ri + c*Yi for Zi, Ri, Yi in zip(phi(z), R, Y))
```

**Expected:** revealing it.

### analysis: The Vulnerability / Trick

This is a classic Fiat-Shamir soundness failure caused by allowing the prover to influence the statement. The key insight: In a Sigma protocol, if the statement Y is the group identity O (the "zero" of elliptic curve arithmetic), then the verification equation becomes: So you just need φ(z) == R for any z. The trivially satisfying choice: pick z = [0, 0, ..., 0] (all zeros). Then φ(z) = [O, O, ..., O]. Set R = [O, O, ..., O]. Now φ(z) = R trivially, and it verifies with no witness at all. So the

Documented artifact:
φ(z) == R + c·O == R + O == R

### analysis: The Vulnerability / Trick (command 2)

This is a classic Fiat-Shamir soundness failure caused by allowing the prover to influence the statement. The key insight: In a Sigma protocol, if the statement Y is the group identity O (the "zero" of elliptic curve arithmetic), then the verification equation becomes: So you just need φ(z) == R for any z. The trivially satisfying choice: pick z = [0, 0, ..., 0] (all zeros). Then φ(z) = [O, O, ..., O]. Set R = [O, O, ..., O]. Now φ(z) = R trivially, and it verifies with no witness at all. So the

Documented artifact:
Y0[0] = T = qq·Kx + Bx - Ex + sum(Ax)

### analysis: The Vulnerability / Trick (command 3)

This is a classic Fiat-Shamir soundness failure caused by allowing the prover to influence the statement. The key insight: In a Sigma protocol, if the statement Y is the group identity O (the "zero" of elliptic curve arithmetic), then the verification equation becomes: So you just need φ(z) == R for any z. The trivially satisfying choice: pick z = [0, 0, ..., 0] (all zeros). Then φ(z) = [O, O, ..., O]. Set R = [O, O, ..., O]. Now φ(z) = R trivially, and it verifies with no witness at all. So the

Documented artifact:
T = qq·Kx + Bx + (1 + A_sum)·S

### exploitation: Building the Exploit

The full exploit runs on kracken (our GPU compute node) because it needs SageMath for the elliptic curve arithmetic. Here's the key logic, step by step. Step 1: Solve the PoW The server requires a 4-char brute-force: find prefix over [a-zA-Z0-9] such that sha256(prefix + suffix) == target. The search space is about 62^4 ≈ 14.7 million. We parallelize across the 16 cores using multiprocessing with the fork start method (Python 3.14 defaults to forkserver which breaks under sage-run — that cost us

```python
_CTX = mp.get_context('fork')

def solve_pow(suffix, target):
    with _CTX.Pool(16, initializer=_init, initargs=(suffix, target)) as p:
        for res in p.imap_unordered(_worker, list(CHARSET)):
            if res:
                p.terminate()
                return res
```

**Expected:** def t2t(P):
    t = point2tuple(P)
    if t == 0: return 0
    return (int(t[0]), int(t[1]))

aux_send = [
    [[0, 0] for _ in range(n)],      # aux[0]: O encoded as (0,0)
    [[0, 0] for _ in range(n)],      # aux[1]: O encoded as (0,0)
    [t2t(P) for P in aux2_pts],       # aux[2]: actual points
]
proof_send = [(list(map(t2t, R)), [int(z) for z in Z]) for (R, Z) in proofs]

### exploitation: Building the Exploit (command 2)

The full exploit runs on kracken (our GPU compute node) because it needs SageMath for the elliptic curve arithmetic. Here's the key logic, step by step. Step 1: Solve the PoW The server requires a 4-char brute-force: find prefix over [a-zA-Z0-9] such that sha256(prefix + suffix) == target. The search space is about 62^4 ≈ 14.7 million. We parallelize across the 16 cores using multiprocessing with the fork start method (Python 3.14 defaults to forkserver which breaks under sage-run — that cost us

```python
crs_raw = ast.literal_eval(line.split('crs = ',1)[1].strip())
crs = [O if t == 0 else E(t) for t in crs_raw]
a, b = list(st_raw[0]), list(st_raw[1])
```

**Expected:** def t2t(P):
    t = point2tuple(P)
    if t == 0: return 0
    return (int(t[0]), int(t[1]))

aux_send = [
    [[0, 0] for _ in range(n)],      # aux[0]: O encoded as (0,0)
    [[0, 0] for _ in range(n)],      # aux[1]: O encoded as (0,0)
    [t2t(P) for P in aux2_pts],       # aux[2]: actual points
]
proof_send = [(list(map(t2t, R)), [int(z) for z in Z]) for (R, Z) in proofs]

### exploitation: Building the Exploit (command 3)

The full exploit runs on kracken (our GPU compute node) because it needs SageMath for the elliptic curve arithmetic. Here's the key logic, step by step. Step 1: Solve the PoW The server requires a 4-char brute-force: find prefix over [a-zA-Z0-9] such that sha256(prefix + suffix) == target. The search space is about 62^4 ≈ 14.7 million. We parallelize across the 16 cores using multiprocessing with the fork start method (Python 3.14 defaults to forkserver which breaks under sage-run — that cost us

```python
A_sum = sum(int(x) for x in a)
inv_qq = int(inverse_mod(qq, q))       # qq^{-1} mod q, computed once
m = [(-(int(b[i]) + 1 + A_sum) * inv_qq) % q for i in range(n)]
aux2_pts = [Integer(m[i]) * crs[i] for i in range(n)]
```

**Expected:** def t2t(P):
    t = point2tuple(P)
    if t == 0: return 0
    return (int(t[0]), int(t[1]))

aux_send = [
    [[0, 0] for _ in range(n)],      # aux[0]: O encoded as (0,0)
    [[0, 0] for _ in range(n)],      # aux[1]: O encoded as (0,0)
    [t2t(P) for P in aux2_pts],       # aux[2]: actual points
]
proof_send = [(list(map(t2t, R)), [int(z) for z in Z]) for (R, Z) in proofs]

### analysis: Running It

PoW: 0.8 seconds. Server verify: roughly 1-2 minutes of waiting. Flag: priceless. The server's "Hope you enjoy!" message after the flag feels like the challenge author knew exactly how painful the soundness analysis would be and is being warmly sarcastic about it.

**Expected:** [*] PoW suffix=b2YVSbFmZXfdGYGf target=aead770a2439b33b...
[+] PoW prefix=Qnyj in 0.8s
[+] got crs, len=256
[+] got st, len(a)=256 len(b)=256
[+] Y0, Y1 confirmed all O
[+] LOCAL verify() == True
==== SERVER RESPONSE ====
Congratulations!
<REDACTED_FLAG>
Hope you enjoy!

[FLAG] <REDACTED_FLAG>

## Lessons Learned

- sage-run under SSH doesn't execute under if name == 'main': guards — call your main() at the top level.
- Python 3.14+ defaults to forkserver multiprocessing, which breaks under sage-run. Use mp.get_context('fork') explicitly.
- Server-side verification of large homomorphisms can be very slow even for trivial inputs (all-zero z still triggers full matrix evaluation). Budget socket timeouts accordingly — 60 seconds was not enough; 900 seconds was.
- Maurer's unified framework for Sigma protocols — the theoretical foundation for what sigma.py implements.
- The Fiat-Shamir heuristic — how interactive Sigma proofs become non-interactive using a hash oracle.
- RLWE and its use in lattice-based cryptography (CRYSTALS-Kyber/CRYSTALS-Dilithium are real-world examples of this general structure).

## Source

- Repository: `hax1ng/r3ctf-2026-writeups`
- Path: `crypto/inside.md`
- Commit: `9fba9f3c4edbdf007c3b05ae0144795728fbf69e`
- URL: https://github.com/hax1ng/r3ctf-2026-writeups/blob/9fba9f3c4edbdf007c3b05ae0144795728fbf69e/crypto/inside.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
