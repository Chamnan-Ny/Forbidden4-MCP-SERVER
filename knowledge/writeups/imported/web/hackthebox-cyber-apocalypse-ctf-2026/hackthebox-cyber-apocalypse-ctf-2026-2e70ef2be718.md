# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F46E51B53E3B6DA5`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: quantum/The Coin That Won't Land/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/quantum/The%20Coin%20That%20Won't%20Land/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** 

## Description

The Coin That Won't Land 20th June 2026 Prepared By: KailashS Challenge Author(s): KailashS Difficulty: Medium

## Concept

This is a quantum bit commitment, and it is perfectly hiding. Whether we commit a 0-vow (Z states) or a 1-vow (X states), the single qubit the Warden holds looks exactly the same either way, so the Warden learns nothing before we open. Mayers and Lo-Chau proved that a commitment which hides this well cannot also be binding, and their proof is basically the attack itself. Instead of a fixed state, we commit a Bell pair on each strand: H on a, then CX a->b, which makes (|00> + |11>)/sqrt(2). We keep a, the Warden keeps b. The Warden's half still looks the same as before, so this passes as a normal commitment. But now, from the second fact, our a and their b match in any basis. So when the chal

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Quantum basics: qubits, entanglement, and measuring in the Z and X bases.
- The idea, from Mayers and Lo-Chau, that a perfectly hiding quantum commitment cannot be binding.
- Reading a web app's traffic and scripting a multi-step HTTP protocol.

## Tools

curl, python

## Phases

### analysis: Reading the writ

The page has a "How the Oathbinding holds you" section with five tabs. The last one, "The writ", shows the full API, pulled from GET /api/oath. Two details here decide the whole attack: Each strand is a full two-qubit circuit over qubits a and b, and we keep a. So we are allowed to link the qubit we keep to the qubit we hand over. The challenge bit c is only returned by commit, which means it arrives *after* we commit. We cannot aim our commitment at the question. But nothing stops us from aimin

```bash
curl -s http://:/api/oath
```

**Expected:** shows the full API, pulled from GET /api/oath.

### analysis: Reading the writ (command 2)

The page has a "How the Oathbinding holds you" section with five tabs. The last one, "The writ", shows the full API, pulled from GET /api/oath. Two details here decide the whole attack: Each strand is a full two-qubit circuit over qubits a and b, and we keep a. So we are allowed to link the qubit we keep to the qubit we hand over. The challenge bit c is only returned by commit, which means it arrives *after* we commit. We cannot aim our commitment at the question. But nothing stops us from aimin

Documented artifact:
{
  "ritual": "Oathbinding",
  "strands": 8,
  "rounds": 32,
  "rule": "every round must hold or the court walks; open all rounds to be believed",
  "commit": "POST /api/commit {token, slots:[ x strands]}. Each strand is a 2-qubit circuit over qubits a and b applied to |00>. You keep a. The Warden seals b. Returns the court's challenge bit c.",
  "peek": "POST /api/peek {token, basis} -> measure your kept a-qubits in basis (Z or X), returns the outcomes",
  "open": "POST /api/open {token, values:[0/1 x strands]} -> the Warden measures each b in basis c (c=0 -> Z, c=1 -> X); the oath holds only if every value matches",
  "gates": "single-qubit I X Y Z H S SDG on a or b, e.g. ['H','a']; and CX with control,target among a,b, e.g. ['CX','a','b']"
}

**Expected:** shows the full API, pulled from GET /api/oath.

### analysis: Trying the honest way

Start a hearing: Commit the obvious way. Leave b as |0>, a plain Z vow, by sending empty circuits: The challenge came back c = 1, so the Warden will measure each b in the X basis. Our b is |0>, which has no fixed X value, so whatever we say only matches by luck: The round fails. A fixed Z vow can only answer c = 0. Over 32 random challenges this honest play holds about half of them and never reaches all 32.

```bash
curl -s -XPOST http://:/api/new
# {"token": "...", "strands": 8, "rounds": 32}
```

### analysis: Trying the honest way (command 2)

Start a hearing: Commit the obvious way. Leave b as |0>, a plain Z vow, by sending empty circuits: The challenge came back c = 1, so the Warden will measure each b in the X basis. Our b is |0>, which has no fixed X value, so whatever we say only matches by luck: The round fails. A fixed Z vow can only answer c = 0. Over 32 random challenges this honest play holds about half of them and never reaches all 32.

```bash
curl -s -XPOST http://:/api/commit \
  -d '{"token":"...","slots":[[],[],[],[],[],[],[],[]]}' -H 'content-type: application/json'
# {"round": 0, "challenge": 1}
```

### analysis: Trying the honest way (command 3)

Start a hearing: Commit the obvious way. Leave b as |0>, a plain Z vow, by sending empty circuits: The challenge came back c = 1, so the Warden will measure each b in the X basis. Our b is |0>, which has no fixed X value, so whatever we say only matches by luck: The round fails. A fixed Z vow can only answer c = 0. Over 32 random challenges this honest play holds about half of them and never reaches all 32.

```bash
curl -s -XPOST http://:/api/open \
  -d '{"token":"...","values":[0,0,0,0,0,0,0,0]}' -H 'content-type: application/json'
# {"round_held": false, "rounds_done": 1, "passes": 0, "total": 32}
```

### exploitation: Exploitation

Each round is the same four steps: 1. commit a Bell pair on all 8 strands 2. read the challenge c 3. peek our a qubits in basis c (Z if c = 0, X if c = 1) 4. open with those exact values As one function, a round commits the Bell pairs, reads the challenge, peeks in the matching basis, and opens:

Documented artifact:
POST /api/commit {slots: }   ->  {"round": 0, "challenge": 1}
POST /api/peek   {basis: "X"}              ->  {"a_outcomes": [1,0,0,1,1,0,1,0]}
POST /api/open   {values: [1,0,0,1,1,0,1,0]}
   ->  {"round_held": true, "rounds_done": 1, "passes": 1, "total": 32}

### exploitation: Exploitation (command 2)

Each round is the same four steps: 1. commit a Bell pair on all 8 strands 2. read the challenge c 3. peek our a qubits in basis c (Z if c = 0, X if c = 1) 4. open with those exact values As one function, a round commits the Bell pairs, reads the challenge, peeks in the matching basis, and opens:

```python
def play_round(s, api, tok, bell):
    c = s.post(f"{api}/api/commit", json={"token": tok, "slots": bell}).json()["challenge"]
    basis = "Z" if c == 0 else "X"                                        # answer in whatever basis is asked
    mine = s.post(f"{api}/api/peek", json={"token": tok, "basis": basis}).json()["a_outcomes"]
    return s.post(f"{api}/api/open", json={"token": tok, "values": mine}).json()  # report our matching halves
```

### flag_recovery: Getting the flag

Put together, the attack is: 1. Open a session. 2. Build one Bell pair per strand. 3. Play every round with play_round; the last round carries the flag. That is the whole body of pwn: A run: Every round holds, because we answer after the coin is flipped instead of before. Thirty-two rounds later the court is out of questions, and it hands over the flag.

```python
def pwn(host, port):
    api = f"http://{host}:{port}"
    s = requests.Session()
    start = s.post(f"{api}/api/new").json()
    tok, strands, rounds = start["token"], start["strands"], start["rounds"]
    bell = [[["H", "a"], ["CX", "a", "b"]] for _ in range(strands)]   # a Bell pair per strand
    res = {}
    for _ in range(rounds):
        res = play_round(s, api, tok, bell)                          # hold this round
    print(res.get("flag") or res)
```

### flag_recovery: Getting the flag (command 2)

Put together, the attack is: 1. Open a session. 2. Build one Bell pair per strand. 3. Play every round with play_round; the last round carries the flag. That is the whole body of pwn: A run: Every round holds, because we answer after the coin is flipped instead of before. Thirty-two rounds later the court is out of questions, and it hands over the flag.

Documented artifact:
round  0  c=1  held=True  1/32
round  1  c=0  held=True  2/32
...
round 31  c=0  held=True  32/32
<REDACTED_FLAG>

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `quantum/The Coin That Won't Land/README.md`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/quantum/The%20Coin%20That%20Won't%20Land/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
