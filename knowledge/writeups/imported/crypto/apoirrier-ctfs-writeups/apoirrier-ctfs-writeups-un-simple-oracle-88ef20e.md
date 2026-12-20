# Un Simple Oracle

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-01180EF017E0780D`
> Repository: apoirrier/CTFs-writeups
> Original path: 404CTF2022/Crypto/SimpleOracle.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/404CTF2022/Crypto/SimpleOracle.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 404 CTF 2022
**Difficulty:** 

## Description

Quand on se connecte, on obtient le message suivant: Voici le message secret que je dois garder. Vous pouvez le voir, de toute façon vous ne pourrez rien en faire! [Un entier représentant le chiffré] J'en profite également pour noter quelques informations ici: N = [la valeur de N] e = 65537 Ceci étant dit, passons à ce que vous vouliez me dire! On peut ensuite entrer un entier et on obtient sa décryption. Si on entre le chiffré donné, l'oracle refuse de décrypter.

## Concept

Reproduce the documented solution for Un Simple Oracle and recover the flag.

## Objective

Reproduce the documented solution for Un Simple Oracle and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- Solution

## Tools

netcat, python, pwntools, pycryptodome

## Phases

### exploitation: Solution

Nous avons affaire à un chiffrement RSA, ainsi si d est la clé privée, ce qui est calculé par l'oracle est c^d [N] où c est le chiffré que l'on fournit. On n'a pas le droit de donner le chiffré du flag c*. En revanche, on peut fournir c = - c* de telle sorte qu'on obtienne m = (-c*)^d = -(c*^d) = -m* puisque d est impair. On peut donc exécuter le script suivant pour avoir le flag: Flag:

```python
from pwn import *
from Crypto.Util.number import long_to_bytes

sh = remote("challenge.404ctf.fr", 32128)
sh.recvuntil(b"faire!\n")
ctxt = int(sh.recvline().decode())
sh.recvuntil(b"N = ")
N = int(sh.recvline().decode())
e = 65537

sh.recvuntil(b"> ")
sh.sendline(str(-ctxt).encode())
sh.recvuntil(b"ponse:\n")
ptxt = int(sh.recvline().decode())

print(long_to_bytes((-ptxt) % N))
```

### exploitation: Solution

Entrer -1 permet de trouver N-1 puisque (-1)^d = -1 = N-1. On peut ensuite effectuer le même exploit. Flag:

```python
from pwn import *
from Crypto.Util.number import long_to_bytes

sh = remote("challenge.404ctf.fr", 30594)
sh.recvuntil(b"craintes:\n")
ctxt = int(sh.recvline().decode())
e = 65537

# Trouver N
sh.recvuntil(b"> ")
sh.sendline(str(-1).encode())
sh.recvuntil(b"ponse:\n")
N = int(sh.recvline().decode()) + 1

sh.recvuntil(b"> ")
sh.sendline(str(-ctxt).encode())
sh.recvuntil(b"ponse:\n")
ptxt = int(sh.recvline().decode())

print(long_to_bytes((-ptxt) % N))
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `404CTF2022/Crypto/SimpleOracle.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/404CTF2022/Crypto/SimpleOracle.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
