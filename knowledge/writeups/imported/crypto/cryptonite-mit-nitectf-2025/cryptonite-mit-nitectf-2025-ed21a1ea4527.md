# Hash Vegas

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2938D633CCD9F65E`
> Repository: Cryptonite-MIT/niteCTF-2025
> Original path: crypto/hash_vegas/solution/README.md
> Source: https://github.com/Cryptonite-MIT/niteCTF-2025/blob/4843a9002bdabb7897a5a3d6ec8e225999dabf55/crypto/hash_vegas/solution/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** NiteCTF 2025
**Difficulty:** 

## Description

Public nitectf 2025 write-up for Hash Vegas.

## Concept

Public nitectf 2025 write-up for Hash Vegas.

## Objective

Reproduce the documented solution for Hash Vegas and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
self.hash_funcs = [hashlib.sha256]*1024+[hashlib.sha3_224]*1023+[hashlib.sha1]
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
if ticket_id > 5:
    amount = random.randint(1, 10)
    print(f"Ticket #{ticket_id}: You won! ${amount}")

    hash_func = self.hash_funcs[hash_idx]
    ticket_data = f"{username}|{amount}"
    ticket_hash = hash_func((self.secret + ticket_data).encode()).digest()[:20]
    ticket_voucher = ticket_hash.hex()

    print('Voucher data: ',ticket_data.encode().hex())
    print('Voucher code: ',ticket_voucher,'\n')
    return True
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
def _randbelow_with_getrandbits(self, n):
    "Return a random int in the range [0,n).  Defined for n > 0."

    getrandbits = self.getrandbits
    k = n.bit_length()
    r = getrandbits(k)  # 0 = n:
        r = getrandbits(k)
    return r
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
def emoji2val(e):
    val = ''
    for i in e:
        val = bin(emojis.index(i))[2:].zfill(4) + val
    return int(val,2)

def get_slotval(no=False):
    r.recvuntil(b'Enter your choice: ')
    r.sendline(b'1')
    data = r.recvuntil(b'Updated balance: $').decode('utf-8')
    wheel = ''
    for c in data:
        if c in emojis:
            wheel+=c
    if not no:
        rc.submit(emoji2val(wheel[:8]))
        rc.submit(emoji2val(wheel[8:]))
    print(emoji2val(wheel[8:]))
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```python
def submit_256(val):
    for i in range(8):
        shift = i * 32
        part = (val >> shift) & 0xFFFFFFFF
        rc.submit(part)

def get_rouletteval():
    r.recvuntil(b'Enter your choice: ')
    r.sendline(b'2')
    r.sendline(b'1')
    r.sendline(b'R')
    r.recvuntil(b'the number is ')
    num = int(r.recvline().strip().decode())
    r.recvuntil(b'Updated balance: $')
    submit_256(num)
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```python
def forge_lottery(username,amount,vcode):
    original_data = (username+'|'+str(amount)).encode()
    append_data = b"|1000000000"
    magic = HashTools.new("sha1")
    new_data, new_code = magic.extension(
        secret_length=32,
        original_data=original_data,
        append_data=append_data,
        signature=vcode
    )
    return new_data,new_code

def get_lottery():
    shuffle(hash_funcs)
    sha1_idx = hash_funcs.index(hashlib.sha1)
    print(sha1_idx)
    found = False
    while not found:
        ticket_id = random.randint(1, 11)
        hash_idx = random.randint(0, len(hash_funcs) - 1)
        if ticket_id > 5 and hash_idx == sha1_idx:
            found = True
            print('found it')
            break
        r.recvuntil(b'Enter your choice: ')
        r.sendline(b'3')
        r.sendline(b'0')
    r.sendline(b'3')
    r.sendline(b'1')

    r.recvuntil(b'won! $')
    amount = int(r.recvline().strip().decode())
    r.recvuntil(b'data: ')
    vdata = r.recvline().strip().decode()
    r.recvuntil(b'code: ')
    vcode = r.recvline().strip().decode()
    return amount,vdata,vcode
```

## Source

- Repository: `Cryptonite-MIT/niteCTF-2025`
- Path: `crypto/hash_vegas/solution/README.md`
- Commit: `4843a9002bdabb7897a5a3d6ec8e225999dabf55`
- URL: https://github.com/Cryptonite-MIT/niteCTF-2025/blob/4843a9002bdabb7897a5a3d6ec8e225999dabf55/crypto/hash_vegas/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
