# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C27921B30CECFF8A`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: coding/Vow Engine/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/coding/Vow%20Engine/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** 

## Description

Vow Engine ​ 9th July 2026 ​ Prepared By: 131LL ​ Challenge Author(s): 131LL ​ Difficulty: Insane

## Concept

Vow Engine ​ 9th July 2026 ​ Prepared By: 131LL ​ Challenge Author(s): 131LL ​ Difficulty: Insane

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Union-Find / DSU with path compression
- XOR and linear algebra over GF(2) (linear basis / Gaussian elimination)
- Combining a "potential" value carried through a DSU with a per-component basis merge

## Tools

python

## Phases

### analysis: Step 2: Track each witness's XOR-distance with a weighted DSU

Alongside the usual parent array, keep a dist[x] value equal to the XOR of seal-mark weights from x up to its component's root. find updates this distance as it compresses paths, the same way a standard weighted union-find tracks a numeric offset instead of just a parent pointer:

```python
def find(self, x):
    if self.parent[x] == x:
        return x, 0
    root, _ = self.find(self.parent[x])
    self.dist[x] ^= self.dist[self.parent[x]]
    self.parent[x] = root
    return root, self.dist[x]
```

### analysis: Step 3: Recognise a redundant loop during union

When processing a seal-mark (u, v, w), first find both endpoints' roots. If they're already the same root, this seal-mark doesn't connect anything new — it closes a redundant loop, whose cadence value is dist[u] ^ dist[v] ^ w. That value gets folded into the component's basis instead of performing a merge:

```python
ru, du = self.find(u); rv, dv = self.find(v)
if ru == rv:
    cyc = du ^ dv ^ w
    if cyc:
        self._insert(ru, cyc)
    return
```

### analysis: Step 4: Maintain a linear basis over GF(2)

A "basis" here is a small list of cadence values with the property that no value in the list can be produced by XOR-ing together any of the others — the standard linear-basis / Gaussian-elimination trick adapted to bitwise XOR. Inserting a new value repeatedly XORs it against existing basis entries to try to reduce it; if anything survives, it's a genuinely new independent value and gets appended:

```python
def _insert(self, root, x):
    for b in self.basis[root]:
        x = min(x, x ^ b)
    if x:
        self.basis[root].append(x)
```

### analysis: Step 6: Answer a live challenge by reducing the target against the basis

For a challenge (u, v, T), find both roots. Different roots mean no oath-path exists at all. Otherwise, the value that needs to be checked is T ^ dist[u] ^ dist[v] — "does adjusting the target by the fixed tree-path cadence land exactly on something the component's loops can produce, or its absence (zero)?" That's answered by reducing the adjusted target against the basis, the same reduction used during insertion: If it reduces all the way to zero, T is achievable; otherwise it isn't — and a thr

```python
target = T ^ du ^ dv
for b in self.basis[ru]:
    target = min(target, target ^ b)
answer_yes = (target == 0)
```

**Fallback:** If it reduces all the way to zero, T is achievable; otherwise it isn't — and a threaded mouth answering that challenge fails in front of the whole city.

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `coding/Vow Engine/README.md`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/coding/Vow%20Engine/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
