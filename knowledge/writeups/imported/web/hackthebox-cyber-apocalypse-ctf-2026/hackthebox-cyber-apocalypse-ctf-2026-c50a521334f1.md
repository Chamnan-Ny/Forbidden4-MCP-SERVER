# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-834FCC71D46309EE`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: quantum/The Forged Signet/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/quantum/The%20Forged%20Signet/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** 

## Description

The Forged Signet 20th June 2026 Prepared By: KailashS Challenge Author(s): KailashS Difficulty: Easy

## Concept

The promise f(x) = f(x XOR s) means f is two-to-one: inputs pair up, and every pair differs by the same hidden s. That is Simon's problem, and Simon's algorithm recovers s in about n runs. Here is what one Hadamard run actually does. The circuit first puts the input into a full superposition, applies the secret checker f, then measures and throws away f's output. Because f pairs x with x XOR s, throwing the output away leaves the input in an equal mix of just two strings: some random x0 and x0 XOR s. Then our layer L = H is applied and the input is measured. Running H across a two-string mix like this makes the two pieces interfere, and the interference is picky about which results survive:

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic quantum computing: what a qubit is, what a measurement does, and what the Hadamard gate does.
- Linear algebra over GF(2): solving a system of equations and reading off the answer.
- Reading a web app's traffic (browser dev tools) and scripting HTTP requests against a JSON API.

## Tools

curl, python, strings

## Phases

### analysis: Reading the oracle datasheet

The dock at the bottom has an Oracle button. It shows the same data in a panel. We can read the raw version ourselves: There is even a raw API console in the dock that just prints the endpoints and ready-made curl commands, so the site basically documents itself. Three things in this reply matter: n = 64. The secret and the register are both 64 bits. promise: f(x) = f(x XOR s). Two different inputs give the same output whenever they differ by s. This is the exact setup of Simon's problem. circui

```bash
curl -s http://:/api/oracle
```

**Expected:** shows the same data in a panel.

### analysis: Reading the oracle datasheet (command 2)

The dock at the bottom has an Oracle button. It shows the same data in a panel. We can read the raw version ourselves: There is even a raw API console in the dock that just prints the endpoints and ready-made curl commands, so the site basically documents itself. Three things in this reply matter: n = 64. The secret and the register are both 64 bits. promise: f(x) = f(x XOR s). Two different inputs give the same output whenever they differ by s. This is the exact setup of Simon's problem. circui

Documented artifact:
{
  "serial": "658dbc803a61f706",
  "n": 64,
  "promise": "the verifier f obeys  f(x) = f(x XOR s)  for a secret non-zero First Mark s of n bits",
  "circuit": "each run: H^n . U_f . measure&discard(output) . L . measure(input) ; you choose the single-qubit layer L",
  "endpoints": {
    "/api/run": "POST {layer, shots} -> measured input bitstrings (layer is a gate name applied to every qubit, e.g. 'H' or 'I', or a list of n gate names)",
    "/api/forge": "POST {s} -> submit the n-bit First Mark to forge the seal"
  }
}

**Expected:** shows the same data in a panel.

### analysis: The run and forge endpoints

The Resonance panel is the front end for /api/run. It lets us pick the layer L from the allowed gates (I X Y Z H S SDG) and a number of shots, then shows the measured bitstrings. Try the "do nothing" layer first, so we know what junk looks like. Send layer I: With the identity layer we just read a random string, and the strings have nothing to do with each other. There is no structure to work with here. Now send the layer Simon's algorithm wants, H: These look just as random, but they are not. E

```bash
curl -s -XPOST http://:/api/run \
  -d '{"layer":"I","shots":4}' -H 'content-type: application/json'
```

**Expected:** {"forged": false}

### analysis: The run and forge endpoints (command 2)

The Resonance panel is the front end for /api/run. It lets us pick the layer L from the allowed gates (I X Y Z H S SDG) and a number of shots, then shows the measured bitstrings. Try the "do nothing" layer first, so we know what junk looks like. Send layer I: With the identity layer we just read a random string, and the strings have nothing to do with each other. There is no structure to work with here. Now send the layer Simon's algorithm wants, H: These look just as random, but they are not. E

Documented artifact:
{
  "layer": "I",
  "shots": 4,
  "samples": [
    "1011000000010001000100101000010111001011011001001000100011111101",
    "0000110001111100110101011101111001110010010100001010100111101111",
    "0011010101100111110010001011011100010011111100010000000000001110",
    "0100011110100110000100011100110011001100110000010011011000101010"
  ]
}

**Expected:** {"forged": false}

### analysis: The run and forge endpoints (command 3)

The Resonance panel is the front end for /api/run. It lets us pick the layer L from the allowed gates (I X Y Z H S SDG) and a number of shots, then shows the measured bitstrings. Try the "do nothing" layer first, so we know what junk looks like. Send layer I: With the identity layer we just read a random string, and the strings have nothing to do with each other. There is no structure to work with here. Now send the layer Simon's algorithm wants, H: These look just as random, but they are not. E

```bash
curl -s -XPOST http://:/api/run \
  -d '{"layer":"H","shots":4}' -H 'content-type: application/json'
```

**Expected:** {"forged": false}

### analysis: Finding the vulnerability

The promise f(x) = f(x XOR s) means f is two-to-one: inputs pair up, and every pair differs by the same hidden s. That is Simon's problem, and Simon's algorithm recovers s in about n runs. Here is what one Hadamard run actually does. The circuit first puts the input into a full superposition, applies the secret checker f, then measures and throws away f's output. Because f pairs x with x XOR s, throwing the output away leaves the input in an equal mix of just two strings: some random x0 and x0 X

Documented artifact:
P(y) = 0                if  y . s = 1     (these cancel out)
P(y) = 2^-(n-1)         if  y . s = 0     (these are all equally likely)

**Expected:** output.

### exploitation: Recovering the First Mark

The plan is short: 1. Ask /api/run for a batch of samples with layer = "H". 2. Drop any all-zero samples (they only say 0 = 0, which tells us nothing) and remove duplicates. 3. Keep pulling batches until we have a bit more than n distinct samples, which is plenty to get 63 independent equations. 4. Treat the samples as rows of a matrix over GF(2) and find the one nonzero vector that is perpendicular to all of them. That is s. Step 4 is Gaussian elimination over GF(2). Each sample is a row, and w

```python
def nullspace(rows, n):
    rows = [r for r in rows if r]              # drop all-zero rows; they carry no equation
    piv = {}
    for r in rows:
        for c in sorted(piv, reverse=True):    # reduce this row against the pivots we have
            if (r >> c) & 1:
                r ^= piv[c]
        if not r:
            continue
        c = (r & -r).bit_length() - 1
        for k in list(piv):
            if (piv[k] >> c) & 1:
                piv[k] ^= r
        piv[c] = r
    free = [c for c in range(n) if c not in piv]   # the one bit no equation pins down
    if not free:
        return None
    s = 1 << free[0]                           # set that free bit, then back-substitute the rest
    for c, r in piv.items():
        if bin((r ^ (1 << c)) & s).count("1") & 1:
            s |= 1 << c
    return s
```

**Fallback:** If one fails, we did not have enough independent rows yet, so pull another batch.

### exploitation: Recovering the First Mark (command 2)

The plan is short: 1. Ask /api/run for a batch of samples with layer = "H". 2. Drop any all-zero samples (they only say 0 = 0, which tells us nothing) and remove duplicates. 3. Keep pulling batches until we have a bit more than n distinct samples, which is plenty to get 63 independent equations. 4. Treat the samples as rows of a matrix over GF(2) and find the one nonzero vector that is perpendicular to all of them. That is s. Step 4 is Gaussian elimination over GF(2). Each sample is a row, and w

```python
def collect_samples(s, url, n):
    rows, seen = [], set()
    while len(rows) < n + 16:                  # a few more than n, to be sure of n-1 independent rows
        for bits in s.post(f"{url}/api/run", json={"layer": "H", "shots": 128}).json()["samples"]:
            y = int(bits, 2)
            if y and y not in seen:            # skip all-zero and repeated samples
                seen.add(y)
                rows.append(y)
    return rows
```

**Fallback:** If one fails, we did not have enough independent rows yet, so pull another batch.

### flag_recovery: Getting the flag

Write s as a 64-bit string and send it: Put together, the attack is: 1. Read n from /api/oracle. 2. Collect Hadamard samples with collect_samples. 3. Solve for s with nullspace, then forge it. That is the whole body of pwn, which just calls the two functions above: A run: One batch of 128 Hadamard samples is enough to pin down all 64 bits, the solve is instant, and the forge call returns the flag.

Documented artifact:
POST /api/forge {"s": ""}   ->  {"forged": true, "flag": "<REDACTED_FLAG>"}

**Expected:** returns the flag.

### flag_recovery: Getting the flag (command 2)

Write s as a 64-bit string and send it: Put together, the attack is: 1. Read n from /api/oracle. 2. Collect Hadamard samples with collect_samples. 3. Solve for s with nullspace, then forge it. That is the whole body of pwn, which just calls the two functions above: A run: One batch of 128 Hadamard samples is enough to pin down all 64 bits, the solve is instant, and the forge call returns the flag.

```python
def pwn(host, port):
    url = f"http://{host}:{port}"
    s = requests.Session()
    n = s.get(f"{url}/api/oracle").json()["n"]         # register size, 64
    rows = collect_samples(s, url, n)                  # Hadamard samples, each with y.s = 0
    mark = format(nullspace(rows, n), f"0{n}b")        # the one nonzero vector they all agree on
    r = s.post(f"{url}/api/forge", json={"s": mark}).json()
    print(r.get("flag") or f"forge failed: {r}")
```

**Expected:** returns the flag.

### flag_recovery: Getting the flag (command 3)

Write s as a 64-bit string and send it: Put together, the attack is: 1. Read n from /api/oracle. 2. Collect Hadamard samples with collect_samples. 3. Solve for s with nullspace, then forge it. That is the whole body of pwn, which just calls the two functions above: A run: One batch of 128 Hadamard samples is enough to pin down all 64 bits, the solve is instant, and the forge call returns the flag.

Documented artifact:
n = 64
samples: 128
first mark: 0001001001100100000101010000100110001111001111000111101111001011
<REDACTED_FLAG>

**Expected:** returns the flag.

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `quantum/The Forged Signet/README.md`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/quantum/The%20Forged%20Signet/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
