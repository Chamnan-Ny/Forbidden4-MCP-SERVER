# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CB2B8471E95B9B0A`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: crypto/Ancient Artifacts/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/crypto/Ancient%20Artifacts/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** 

## Description

Ancient Artifacts ​ 24th July 2026 ​ Prepared By: w3th4nds ​ Challenge Author(s): Babafaba ​ Difficulty: Hard ​ Classification: Official

## Concept

Ancient Artifacts ​ 24th July 2026 ​ Prepared By: w3th4nds ​ Challenge Author(s): Babafaba ​ Difficulty: Hard ​ Classification: Official

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The internal structure of Adler-32 and CRC-32, not just that they exist.
- Lattice basis reduction (LLL) and how to model an unknown-digit problem as a short-vector search.
- Linear algebra over GF(2).
- Comfort reading and adapting someone else's SageMath exploit script.

## Tools

netcat, socat, python, strings, file, sage

## Phases

### analysis: Step 1: Read the protocol

apply_rune(rune, *nums) just concatenates the decimal string representation of each argument and feeds the bytes to whichever checksum function is passed in. The server rolls a secret 128-bit num, computes h = adler32(str(num)), but never prints h. All the player gets is my_salt (the server's own random salt) and salted, the Adler-32 checksum of str(my_salt) + str(num) + str(your_salt), where your_salt is whatever the player sent first (required to be at least 128 bits).

```python
signal.alarm(30)
num = secrets.randbits(128)
h = apply_rune(zlib.adler32, num)              # never printed!

my_salt = secrets.randbits(128)
your_salt = int(input("your salt: "))
assert your_salt.bit_length() >= 128
salted = apply_rune(zlib.adler32, my_salt, num, your_salt)
print(f"{my_salt = }")
print(f"{salted = }")
```

### analysis: Step 2: Read the menu

Every number submitted through option 1 must individually satisfy adler32(str(n)) == h, and any failure kills the connection outright (a bare except: exit("bye") wraps the whole loop). Once the player stops, the server checks two more things over the full list of submitted numbers: the CRC-32 of their concatenation must equal h, and the XOR of their individual CRC-32s must also equal h. Only then does it print the flag. Nothing about h is ever handed over directly, and no submission is allowed t

```python
MENU = '''Options:
1. Give number
2. Stop
3. Exit
'''
nums = []
while True:
    option = int(input(MENU))
    if option == 2: break
    elif option == 1:
        your_num = int(input("n: "))
        assert your_num not in nums
        assert apply_rune(zlib.adler32, your_num) == h
        nums.append(your_num)
    else: exit("bye")

assert apply_rune(zlib.crc32, *nums) == h
assert functools.reduce(lambda a, b: a ^ b, [apply_rune(zlib.crc32, num) for num in nums]) == h
print(open("flag.txt").read())
```

### analysis: Adler-32 is affine, not random

Adler-32 packs two running sums into one 32-bit value: for message bytes b_1..b_n, Both A and B are affine functions of the byte values, weighted by position for B. Since the message here is always three concatenated decimal strings, and two of them (my_salt, your_salt) are fully known, salted's A and B components reduce to two linear equations in the digits of num alone, each digit contributing a known ASCII weight at a known position.

Documented artifact:
A = 1 + sum(b_i)                 mod 65521
B = sum_i (n - i + 1) * b_i + n  mod 65521
adler32 = (B << 16) | A

### exploitation: Recovering the hidden checksum with a lattice

A 128-bit number has 38-40 decimal digits, 39 on average. Treating each unknown digit as a bounded variable in [0, 9] and the two Adler-32 congruences as linear constraints turns this into a small-value linear recovery problem: exactly the shape LLL is good at. htb/solver.py's find_h builds a lattice with one row per candidate digit position, plus rows encoding the A and B congruences scaled up by 10^100 so any nonzero residual dominates the vector norm and gets reduced away, and a marker column

```python
dim = len(salts) + avg_len + 2
M = matrix(ZZ, dim - 1, dim)
for i in range(avg_len):
    M[i, i] = 1
    M[i, avg_len] = 1
    ...
B = M.LLL()
```

### analysis: Turning one preimage into arbitrarily many

random_mutation takes the recovered preimage's digit list and repeatedly increments one random digit while decrementing another: This preserves the digit sum exactly, which means Adler-32's A component (a function only of the digit sum) never changes under this mutation. All that's left to match is the 16-bit B component, checked via >> 16, so a plain random walk finds a fresh valid collision in a search space of only 216, cheap enough to repeat well over a hundred times per connection.

```python
def random_mutation(digits_list):
    while True:
        i, j = random.randint(...), random.randint(...)
        if digits_list[i] == 9: continue
        if digits_list[j] == 0: continue
        digits_list[i] += 1
        digits_list[j] -= 1
        return digits_list
```

### exploitation: Stage 1 — Recovering `h`

Every retry means the server rolled a fresh num with a different digit count than 39. In practice this took a couple dozen reconnects in one live run before landing on a 39-digit num:

```python
num, h = find_h([(server_salt, my_salt)], [salted])
while num is False:
    # digit-length assumption didn't hold for this num; reconnect and retry
    conn = get_conn()
    ...
    num, h = find_h([(server_salt, my_salt)], [salted])
```

**Expected:** [+] server_salt=284482151024949751032134917930126089822
[+] salted hash =2625970054
[-] lattice attack failed this round (digit-length assumption off), retrying with fresh connection
...
[+] server_salt=1314337240323854837780720402518361833
[+] salted hash =1544298274
[+] recovered preimage num = 565445444444444443444443444443444434443
[+] true adler32(num) = h = 2669348845

### analysis: Stage 2 — Building 128 collisions

Each call independently random-walks from the recovered preimage until it lands on a new 39-digit number with the same Adler-32 checksum h. All 128 results are genuine adler32(str(n)) == h collisions, satisfying the per-submission check the server enforces on every single one.

```python
colliding_zeros = [find_collision(num, h) for _ in range(64)]
colliding_ones  = [find_collision(num, h) for _ in range(64)]
```

### analysis: Stage 3 — Solving the GF(2) system

sol is a 64-bit vector, one bit per slot, telling the solver which of the two prepared variants to actually submit. By construction, the resulting 64 numbers satisfy every constraint at once: each is individually a valid Adler-32-h collision, their concatenation's CRC-32 equals h, and the XOR of their individual CRC-32s also equals h.

```python
mat = []
for i, o in enumerate(colliding_ones):
    inp = zero_block*i + xor(o, colliding_zeros[i]) + zero_block*(63 - i)
    out = zlib.crc32(inp) ^ z
    mat.append(bits(out) + bits(zlib.crc32(o) ^ zero_crcs[i]))

sol = mat.solve_right(vec)   # vec encodes both target checksums at once
payload = [ones[i] if sol[i] else zeros[i] for i in range(64)]
```

### flag_recovery: Stage 4 — Submitting and reading the flag

Run against a local instance end to end:

```python
for c in collisions:
    conn.sendline(b"1")
    conn.sendline(str(c).encode())
conn.sendline(b"2")
flag = conn.recvall().decode().strip().split()[-1]
```

**Expected:** [+] searching for 128 adler32(h)-colliding numbers (random digit-swap walk)...
[+] built 64 numbers satisfying both the concat-CRC32 and XOR-CRC32 constraints
[+] flag = <REDACTED_FLAG>

### flag_recovery: Stage 4 — Submitting and reading the flag (command 2)

Run against a local instance end to end:

```bash
<REDACTED_FLAG>
```

**Expected:** [+] searching for 128 adler32(h)-colliding numbers (random digit-swap walk)...
[+] built 64 numbers satisfying both the concat-CRC32 and XOR-CRC32 constraints
[+] flag = <REDACTED_FLAG>

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `crypto/Ancient Artifacts/README.md`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/crypto/Ancient%20Artifacts/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
