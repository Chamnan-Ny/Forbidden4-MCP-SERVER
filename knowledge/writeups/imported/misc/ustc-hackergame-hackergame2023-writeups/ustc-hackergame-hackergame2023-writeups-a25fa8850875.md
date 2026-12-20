# q23 O1用户登录系统

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EDB8BA0C5B8E9470`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/GalaxySnail/src/q23_O1用户登录系统/solve.py
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/GalaxySnail/src/q23_O1用户登录系统/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

------------------- | root (hash_a_b) | ------------------- | ------------------------------------ |     hash_a     |      hash_b     | ------------------------------------ user_a       /                     \         user_b ----------------------            ------------------------------ |  hash_1  |  hash_2 |            |  hash_admin  |   hash_3    | ----------------------            ------------------------------ /           \                      /                \ -----------  -----------        ---------------     -------------- |  1:??   |  |  2:??   |        |  admin:??   |     |    3:??    | -----------  -----------        ---------------     --------------

## Concept

------------------- | root (hash_a_b) | ------------------- | ------------------------------------ |     hash_a     |      hash_b     | ------------------------------------ user_a       /                     \         user_b ----------------------            ------------------------------ |  hash_1  |  hash_2 |            |  hash_admin  |   hash_3    | ----------------------            ------------------------------ /           \                      /                \ -----------  -----------        ---------------     -------------- |  1:??   |  |  2:??   |        |  admin:??   |     |    3:??    | -----------  -----------        ---------------     --------------

## Objective

Use the documented q23 O1用户登录系统 script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- q23 O1用户登录系统
- miscellaneous

## Tools

pwntools

## Phases

### analysis: Review the documented script

------------------- | root (hash_a_b) | ------------------- | ------------------------------------ |     hash_a     |      hash_b     | ------------------------------------ user_a       /                     \         user_b ----------------------            ------------------------------ |  hash_1  |  hash_2 |            |  hash_admin  |   hash_3    | ----------------------            ------------------------------ /           \                      /                \ -----------  -----------        ---------------     -------------- |  1:??   |  |  2:??   |        |  admin:??   |     |    3:??    | -----------  -----------        ---------------     --------------

**Expected:** The script's inputs and assumptions match the target.

### exploitation: q23 O1用户登录系统

Run the documented q23 O1用户登录系统 script with challenge-specific values.

```python
import sys
from hashlib import sha1
from pwn import *

#                     -------------------
#                     | root (hash_a_b) |
#                     -------------------
#                              |
#             ------------------------------------
#             |     hash_a     |      hash_b     |
#             ------------------------------------
#      user_a       /                     \         user_b
# ----------------------            ------------------------------
# |  hash_1  |  hash_2 |            |  hash_admin  |   hash_3    |
# ----------------------            ------------------------------
#     /           \                      /                \
# -----------  -----------        ---------------     --------------
# |  1:??   |  |  2:??   |        |  admin:??   |     |    3:??    |
# -----------  -----------        ---------------     --------------

def assert_eq(a, b):
    if a != b:
        print(f"assert left : {a!r}")
        print(f"assert right: {b!r}")
        raise AssertionError

def validate_hash(digest, part="left"):
    assert digest.isascii()
    if part == "left":
        assert b":" in digest
        assert digest[0] = 64
        assert digest.rstrip() == digest
    else:
        assert False

def main():
    # prepare hash
    user_1 = b"1:43024421"
    hash_1 = sha1(user_1).digest()
    validate_hash(hash_1)

    user_2 = b"2:7795620"
    hash_2 = sha1(user_2).digest()
    validate_hash(hash_2, "right")

    admin = b"admin:1690553"
    hash_admin = sha1(admin).digest()
    validate_hash(hash_admin)

    user_3 = b"3:3543994"
    hash_3 = sha1(user_3).digest()
    validate_hash(hash_3, "right")

    user_a = hash_1 + hash_2
    hash_a = sha1(user_a).digest()
    user_b = hash_admin + hash_3
    hash_b = sha1(user_b).digest()

    # start
    conn = remote("{target_ip}", 10094)
    conn.interactive()

    conn.send(b"1\n")
    conn.recvuntil(b"> ")
    conn.send(user_a + b"\n")
    conn.recvuntil(b"> ")
    conn.send(user_b + b"\n")
    conn.recvuntil(b"> ")
    conn.send(b"EOF\n")

    conn.recvuntil(b"Login credentials:\n")
    cred_a = conn.recvline().rstrip()
    cred_b = conn.recvline().rstrip()

    print(f"{hash_a.hex() = }")
    print(f"{hash_b.hex() = }")
    print(f"{cred_a = }")
    print(f"{cred_b = }")

    assert_eq(cred_a.rsplit(b":")[-1].decode(), hash_b.hex())
    assert_eq(cred_b.rsplit(b":")[-1].decode(), hash_a.hex())

    conn.interactive()
    conn.send(b"2\n")
    conn.recvuntil(b"Login credential: ")
    admin_cred = admin + b":" + hash_3.hex().encode() + hash_a.hex().encode()
    print(admin_cred)
    conn.send(admin_cred + b"\n")

    conn.interactive()

main()
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/GalaxySnail/src/q23_O1用户登录系统/solve.py`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/GalaxySnail/src/q23_O1用户登录系统/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
