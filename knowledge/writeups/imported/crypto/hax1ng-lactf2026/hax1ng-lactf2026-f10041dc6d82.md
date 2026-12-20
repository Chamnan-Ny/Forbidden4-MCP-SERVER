# Misdirection - LA CTF 2025 Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-48E119086C4F113C`
> Repository: hax1ng/LACTF2026
> Original path: crypto/misdirection/README.md
> Source: https://github.com/hax1ng/LACTF2026/blob/53a87adf323c6e03326965f13b4286ea2867df82/crypto/misdirection/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `lattice`
**Platform:** LACTF 2026
**Difficulty:** 

## Description

To win the game, answer the riddle: what's inconveniently long and full of misdirection? We're given a web application where you play a snake game. The snake needs to "grow" to length 14 to get the flag. Sounds simple, right? Well, there's a catch - you can only grow the snake 4 times through normal means. Classic crypto CTF trolling.

## Concept

The NTRUSign implementation has a sneaky bug in how it imports signatures: The polynomial size N is determined by how many coefficients WE provide in our signature. The server expects 251 coefficients, but what if we only send ONE? Here's where it gets spicy. The signature verification does: If we set s = [0] (a polynomial with just one zero coefficient): s.star_multiply(pub) = all zeros (multiplying by zero = zero, duh) The norm calculation simplifies to just checking if the hash output has low variance Turns out, the hash ALWAYS produces values around 400, well under the 545 threshold TL;DR: We can forge a valid signature for ANY message by just sending s = [0] and any random r value. The

## Objective

Reproduce the documented solution for Misdirection - LA CTF 2025 Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Initial Recon
- Vulnerability 1: Signature Forgery
- Vulnerability 1: Signature Forgery (command 2)
- Vulnerability 1: Signature Forgery (command 3)

## Tools

python

## Phases

### recon: Initial Recon

Looking at the source code, we have a Flask web app using something called NTRUSign - a digital signature scheme based on lattice cryptography. Here's the important bits: So we need 14, but we're capped at 4. Math isn't mathing here.

```python
# To get the flag, snake must be length 14
if current_count >= 14:
    return jsonify({"msg": f"Flag: {flag}", "count": current_count})

# But we can only grow when count < 4
if current_count < 4 and client_count == current_count:
    # verify signature...
    if verif:
        current_count += 1
```

### analysis: Vulnerability 1: Signature Forgery

The NTRUSign implementation has a sneaky bug in how it imports signatures: The polynomial size N is determined by how many coefficients WE provide in our signature. The server expects 251 coefficients, but what if we only send ONE? Here's where it gets spicy. The signature verification does: If we set s = [0] (a polynomial with just one zero coefficient): s.star_multiply(pub) = all zeros (multiplying by zero = zero, duh) The norm calculation simplifies to just checking if the hash output has low

```python
def import_signature(sig: str):
    # ... parse coefficients ...
    s = Polynomial(N=len(coeff))  # <-- N is set by US, not the server!
    s.coeff = np.array(coeff)
    return r, s
```

**Expected:** output has low variance Turns out, the hash ALWAYS produces values around 400, well under the 545 threshold TL;DR: We can forge a valid signature for ANY message by just sending s = [0] and any random r value.

### analysis: Vulnerability 1: Signature Forgery (command 2)

The NTRUSign implementation has a sneaky bug in how it imports signatures: The polynomial size N is determined by how many coefficients WE provide in our signature. The server expects 251 coefficients, but what if we only send ONE? Here's where it gets spicy. The signature verification does: If we set s = [0] (a polynomial with just one zero coefficient): s.star_multiply(pub) = all zeros (multiplying by zero = zero, duh) The norm calculation simplifies to just checking if the hash output has low

```python
def Verifying(D, r, s, N_bound, k):
    m = H(D + r.to_bytes(10, 'big'), k.N)  # Hash the message
    b = NTRUNorm(s, s.star_multiply(k.pub) - m, (0, k.q))
    return b < N_bound  # Must be less than 545
```

**Expected:** output has low variance Turns out, the hash ALWAYS produces values around 400, well under the 545 threshold TL;DR: We can forge a valid signature for ANY message by just sending s = [0] and any random r value.

### analysis: Vulnerability 1: Signature Forgery (command 3)

The NTRUSign implementation has a sneaky bug in how it imports signatures: The polynomial size N is determined by how many coefficients WE provide in our signature. The server expects 251 coefficients, but what if we only send ONE? Here's where it gets spicy. The signature verification does: If we set s = [0] (a polynomial with just one zero coefficient): s.star_multiply(pub) = all zeros (multiplying by zero = zero, duh) The norm calculation simplifies to just checking if the hash output has low

Documented artifact:
-----BEGIN NTRU SIGNATURE BLOCK-----
0
==12345
-----END NTRU SIGNATURE BLOCK-----

**Expected:** output has low variance Turns out, the hash ALWAYS produces values around 400, well under the 545 threshold TL;DR: We can forge a valid signature for ANY message by just sending s = [0] and any random r value.

### analysis: Vulnerability 2: Race Condition

But wait, we still can't grow past 4 even with forged signatures! The check current_count < 4 blocks us. Enter: race conditions. The Flask app runs with threaded=True but has NO LOCKING on the current_count variable: If we spam hundreds of requests simultaneously while current_count = 3: 1. Thread A checks: is 3 < 4? Yes! Continue... 2. Thread B checks: is 3 < 4? Yes! Continue... 3. Thread C checks: is 3 < 4? Yes! Continue... 4. (many more threads pass the check) 5. Thread A increments: count =

```python
if current_count < 4 and client_count == current_count:
    # ... verify signature ...
    if verif:
        current_count += 1  # No lock! Race condition!
```

### exploitation: The Exploit

Here's the attack plan: 1. Grow the snake from 0 to 3 using legitimate signatures 2. Generate hundreds of forged signatures for count=3 3. Fire them ALL at once using multiprocessing 4. Hope enough requests win the race to push count past 14 5. Grab the flag The key part of the exploit:

```python
def forge_signature(r):
    return f"-----BEGIN NTRU SIGNATURE BLOCK-----\n0\n=={r}\n-----END NTRU SIGNATURE BLOCK-----\n"

# Race 500 requests at once
with Pool(processes=100) as pool:
    results = pool.map(send_request, [(url, 3, i) for i in range(500)])
```

### analysis: Running It

8 threads won the race, pushing the count from 3 to 11+, then we grabbed the flag!

**Expected:** === Attempt 5 ===
[*] Current count: 0
[*] Growing to 3...
  Grew to 1
  Grew to 2
  Grew to 3
[*] Racing 500 requests using multiprocessing...
[*] 8 successes, highest count: 29
[*] Flag attempt: {'count': 15, 'msg': 'Flag: <REDACTED_FLAG>'}

[+] SUCCESS!

## Lessons Learned

- Don't trust user input for array/polynomial sizes - The signature importer should have validated that the polynomial has exactly N=251 coefficients.
- Use locks for shared state in threaded apps - A simple threading.Lock() around current_count would have prevented the race.
- Sometimes the fancy crypto isn't the vulnerability - I spent way too long trying to break NTRUSign mathematically before realizing the bugs were way simpler.

## Source

- Repository: `hax1ng/LACTF2026`
- Path: `crypto/misdirection/README.md`
- Commit: `53a87adf323c6e03326965f13b4286ea2867df82`
- URL: https://github.com/hax1ng/LACTF2026/blob/53a87adf323c6e03326965f13b4286ea2867df82/crypto/misdirection/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
