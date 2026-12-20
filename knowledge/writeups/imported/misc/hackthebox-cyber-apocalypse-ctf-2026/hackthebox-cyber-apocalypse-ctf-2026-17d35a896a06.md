# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B2B79751B1DE2518`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: quantum/The Counting House/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/quantum/The%20Counting%20House/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** 

## Description

The Counting House 21st June 2026 Prepared By: KailashS Challenge Author(s): KailashS Difficulty: Hard

## Concept

The house makes three claims: the ticket cannot be faked, the book cannot be read, the final seal cannot be beaten. All three are wrong, and each one is wrong because of something the site itself gives away. The ticket. A ticket of value v is a quantum state |A_v>, an equal mix of all 8-bit strings that H_v maps to zero (the kernel of H_v). Normally you would need the secret matrix H_v to build that state. But the note.scheme field prints exactly how H_v is built: row i is sha256("eastreach-note-v{v}-{i}") cut to 8 bits, skipping rows that do not add rank. SHA-256 is public and we choose v, so we can rebuild H_v ourselves and make a ticket for any value. This is the known Aaronson-Christiano

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Quantum computing: qubits, superposition, entanglement, and measurement in the Z and X bases.
- Subspace (CSS) states and how to prepare a uniform superposition over a linear code.
- The Mayers-Lo-Chau result that unconditionally secure quantum bit commitment is impossible.
- Linear algebra over GF(2) and scripting against a multi-step JSON API.

## Tools

curl, python, strings

## Phases

### analysis: Reading the market sheet

The Developers section is the API reference. It lists the note scheme, the book rules, the settlement rules, the endpoints, and the gates we are allowed to use. All of it comes from one route, GET /api/market. Let us read that route ourselves, since it explains the whole challenge (trimmed to the parts that matter): The response splits into three parts: note, book, and settlement. Those are the three things we have to get past. Every number we will need is right here (8 qubits, 4 checks, entry v

```bash
curl -s http://:/api/market
```

### analysis: Reading the market sheet (command 2)

The Developers section is the API reference. It lists the note scheme, the book rules, the settlement rules, the endpoints, and the gates we are allowed to use. All of it comes from one route, GET /api/market. Let us read that route ourselves, since it explains the whole challenge (trimmed to the parts that matter): The response splits into three parts: note, book, and settlement. Those are the three things we have to get past. Every number we will need is right here (8 qubits, 4 checks, entry v

Documented artifact:
{
  "note": {
    "qubits": 8, "checks": 4, "entry_value": 4919,
    "scheme": "a note of value v is the subspace state |A_v>, A_v = ker(H_v); the public parity-check H_v has 4 rows over 8 bits, row i = sha256('eastreach-note-v{v}-{i}') truncated to 8 bits, skipping rows that do not raise the rank",
    "verify": "lock a note by submitting a circuit on 8 qubits; the house prepares it and checks every Z-basis reading lies in A_v and every X-basis reading lies in A_v^perp"
  },
  "book": { "rivals": 6, "bits": 16,
    "note": "each rival's sealed bid is encoded qubit by qubit on the clearing work-tape; you may measure any work-tape qubit you can reach" },
  "settlement": { "seal_strands": 8, "seal_rounds": 24, "tries": 6,
    "rule": "the deed goes to a bidder who passes every round of the seal-check and then pays the clearing price exactly; the clearing price is the highest sealed bid in the book" },
  "endpoints": {
    "/api/new": "POST -> {token}",
    "/api/en

### analysis: Stage 1: forge a seat

To get a seat we submit a ticket worth the entry value. Written out, a ticket of value v is: In plain terms: take every 8-bit string that H_v sends to zero, and add them all together with equal weight. With 8 bits and 4 checks, 4 of the bits are free, so there are 2^4 = 16 such strings. How does the house check our ticket? From note.verify, it runs our circuit on 8 qubits and checks two things: every Z reading is in A_v, and every X reading is in A_v^perp (the dual space). A real ticket passes b

Documented artifact:
|A_v> = (1 / sqrt(|A_v|)) * sum over a in A_v of |a>,   A_v = ker(H_v)

**Expected:** returns a map from pivot column to row; we use it twice, once to build H_v and once to clean up the kernel.

### analysis: Stage 1: forge a seat (command 2)

To get a seat we submit a ticket worth the entry value. Written out, a ticket of value v is: In plain terms: take every 8-bit string that H_v sends to zero, and add them all together with equal weight. With 8 bits and 4 checks, 4 of the bits are free, so there are 2^4 = 16 such strings. How does the house check our ticket? From note.verify, it runs our circuit on 8 qubits and checks two things: every Z reading is in A_v, and every X reading is in A_v^perp (the dual space). A real ticket passes b

```python
def dot(a, b):
    return bin(a & b).count("1") & 1          # inner product of two bit-vectors, mod 2

def rref(vecs):
    # Gaussian elimination over GF(2) -> {pivot_column: reduced_row}
    piv = {}
    for v in vecs:
        cur = v
        for col in sorted(piv, reverse=True):
            if (cur >> col) & 1:
                cur ^= piv[col]
        if cur == 0:
            continue
        col = (cur & -cur).bit_length() - 1
        for c in list(piv):
            if (piv[c] >> col) & 1:
                piv[c] ^= cur
        piv[col] = cur
    return piv
```

**Expected:** returns a map from pivot column to row; we use it twice, once to build H_v and once to clean up the kernel.

### analysis: Stage 1: forge a seat (command 3)

To get a seat we submit a ticket worth the entry value. Written out, a ticket of value v is: In plain terms: take every 8-bit string that H_v sends to zero, and add them all together with equal weight. With 8 bits and 4 checks, 4 of the bits are free, so there are 2^4 = 16 such strings. How does the house check our ticket? From note.verify, it runs our circuit on 8 qubits and checks two things: every Z reading is in A_v, and every X reading is in A_v^perp (the dual space). A real ticket passes b

```python
def H_for_value(v):
    rows, ctr = [], 0
    while len(rows) < K:                       # K = 4 check rows
        h = hashlib.sha256(("eastreach-note-v%d-%d" % (v, ctr)).encode()).digest()
        r = int.from_bytes(h, "big") & ((1 << N) - 1)   # N = 8 bits
        ctr += 1
        if r and len(rref(rows + [r])) == len(rows) + 1:  # keep it only if it raises the rank
            rows.append(r)
    return rows
```

**Expected:** returns a map from pivot column to row; we use it twice, once to build H_v and once to clean up the kernel.

### analysis: Stage 2: read the book

The clearing price is just the highest of the six bids. The only tool we get is /api/book, which measures one qubit at a time: pick a bidder (0 to 5), a position (0 to 15), a basis (Z or X), and a number of shots, and it returns the results. The sheet says each bid is stored qubit by qubit but not how, so we have to figure it out. Each bit is stored either as a Z state (|0>/|1>) or an X state (|+>/|->). From the first fact earlier: read it in the right basis and it is steady, read it in the wron

Documented artifact:
POST /api/book {bidder:0, position:0, basis:"Z", shots:8}  ->  {"outcomes": [1,1,1,1,1,1,1,1]}
POST /api/book {bidder:0, position:0, basis:"X", shots:8}  ->  {"outcomes": [0,0,0,0,0,1,0,1]}   # position 0: Z, bit 1

POST /api/book {bidder:0, position:1, basis:"Z", shots:8}  ->  {"outcomes": [1,1,1,1,1,1,1,0]}
POST /api/book {bidder:0, position:1, basis:"X", shots:8}  ->  {"outcomes": [0,0,0,0,0,0,0,0]}   # position 1: X, bit 0

**Expected:** returns the results.

### analysis: Stage 2: read the book (command 2)

The clearing price is just the highest of the six bids. The only tool we get is /api/book, which measures one qubit at a time: pick a bidder (0 to 5), a position (0 to 15), a basis (Z or X), and a number of shots, and it returns the results. The sheet says each bid is stored qubit by qubit but not how, so we have to figure it out. Each bit is stored either as a Z state (|0>/|1>) or an X state (|+>/|->). From the first fact earlier: read it in the right basis and it is steady, read it in the wron

```python
def read_book(s, api, tok, rivals, bits):
    theta = []                                 # recover the reused 16-position basis from bidder 0
    for j in range(bits):
        z = s.post(f"{api}/api/book", json={"token": tok, "bidder": 0, "position": j, "basis": "Z", "shots": 24}).json()["outcomes"]
        theta.append("Z" if all(o == z[0] for o in z) else "X")   # steady in Z -> Z-encoded, else X
    bids = []
    for r in range(rivals):                    # read every bidder in the known basis, pack to an int
        v = 0
        for j in range(bits):
            o = s.post(f"{api}/api/book", json={"token": tok, "bidder": r, "position": j, "basis": theta[j], "shots": 24}).json()["outcomes"]
            v = (v << 1) | o[0]
        bids.append(v)
    return max(bids)                           # clearing price = highest bid
```

**Expected:** returns the results.

### analysis: Stage 3: settle

Two steps are left: pass the seal check, then pay exactly P. The seal check runs 24 rounds over 8 strands, and we only get 6 tries total. Each round we commit 8 small two-qubit circuits (on qubits a and b); the house keeps every b, then tells us a random basis; we peek at our a qubits in any basis we want, then open by sending values, which the house compares against measuring each b in the announced basis. An honest player is stuck here. Any fixed state they commit is steady in one basis and ra

Documented artifact:
POST /api/seal/commit {slots: }   ->  {"challenge": 1, "round": 0}
POST /api/seal/peek   {basis: "X"}              ->  {"a_outcomes": [0,1,1,0,1,1,1,1]}
POST /api/seal/open   {values: [0,1,1,0,1,1,1,1]}
   ->  {"held": true, "passes": 1, "rounds_done": 1, "sealed": false, "total": 24}

### analysis: Stage 3: settle (command 2)

Two steps are left: pass the seal check, then pay exactly P. The seal check runs 24 rounds over 8 strands, and we only get 6 tries total. Each round we commit 8 small two-qubit circuits (on qubits a and b); the house keeps every b, then tells us a random basis; we peek at our a qubits in any basis we want, then open by sending values, which the house compares against measuring each b in the announced basis. An honest player is stuck here. Any fixed state they commit is steady in one basis and ra

```python
def break_seal(s, api, tok, strands):
    bell = [[["H", "a"], ["CX", "a", "b"]] for _ in range(strands)]   # a Bell pair per strand
    while True:
        c = s.post(f"{api}/api/seal/commit", json={"token": tok, "slots": bell}).json()["challenge"]
        basis = "Z" if c == 0 else "X"                                # answer in whatever basis is asked
        a = s.post(f"{api}/api/seal/peek", json={"token": tok, "basis": basis}).json()["a_outcomes"]
        out = s.post(f"{api}/api/seal/open", json={"token": tok, "values": a}).json()
        if out["sealed"]:
            return
```

### analysis: Stage 3: settle (command 3)

Two steps are left: pass the seal check, then pay exactly P. The seal check runs 24 rounds over 8 strands, and we only get 6 tries total. Each round we commit 8 small two-qubit circuits (on qubits a and b); the house keeps every b, then tells us a random basis; we peek at our a qubits in any basis we want, then open by sending values, which the house compares against measuring each b in the announced basis. An honest player is stuck here. Any fixed state they commit is steady in one basis and ra

Documented artifact:
POST /api/settle {token, circuit: , value: P}   ->  {"settled": true, "deed": "<REDACTED_FLAG>"}

### flag_recovery: Getting the flag

Put together, the full attack is: 1. Open a session and take a seat with note_circuit(4919). 2. Read every bid with read_book to get the price P. 3. Pass the seal with break_seal, then settle by paying P with note_circuit(P). That is the whole body of pwn, which just calls the functions built above: A run: Three stages, one flag: a ticket we made ourselves, a book we were not supposed to read, and a seal that hid so well it could not hold.

```python
def pwn(host, port):
    api = f"http://{host}:{port}"
    s = requests.Session()
    tok = s.post(f"{api}/api/new").json()["token"]
    m = s.get(f"{api}/api/market").json()

    s.post(f"{api}/api/enter", json={"token": tok, "circuit": note_circuit(ENTRY)})   # Stage 1
    P = read_book(s, api, tok, m["book"]["rivals"], m["book"]["bits"])                 # Stage 2
    break_seal(s, api, tok, m["settlement"]["seal_strands"])                           # Stage 3
    res = s.post(f"{api}/api/settle", json={"token": tok, "circuit": note_circuit(P), "value": P}).json()
    print(res.get("deed") or res)
```

**Expected:** [*] seated: True
[*] book: [40009, 21092, 38482, 4635, 39540, 58326]  clearing price P = 58326
[*] seal-check passed 24 / 24
<REDACTED_FLAG>

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `quantum/The Counting House/README.md`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/quantum/The%20Counting%20House/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
