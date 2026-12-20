# BiggerIsBetter

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1453BC1864E9EED8`
> Repository: silly-lily/CTF-Writeups
> Original path: 2024_PatriotCTF/crypto/BiggerIsBetter/README.md
> Source: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2024_PatriotCTF/crypto/BiggerIsBetter/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** ually will. Note that since each $d_i < d_{i+1}$, computationally we need a relatively small $d$ for this attack to work.
**Difficulty:** 

## Description

I heard choosing a small value for e when creating an RSA key pair is a bad idea. So I switched it up! Challenge Files: dist.txt

## Concept

Reproduce the documented solution for BiggerIsBetter and recover the flag.

## Objective

Reproduce the documented solution for BiggerIsBetter and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- Solving with oWiener
- Solving with oWiener (command 2)

## Tools

python

## Phases

### analysis: Solving with oWiener

We can use the Python oWiener package to carry out Wiener's Attack: Once we find decryption key $d$, we decrypt the ciphertext $pt = ct^d \pmod{n}$:

```python
# soln.py
N = 0xa0d9f425fe1246c25b8c3708b9f6d7747dd5b5e7f79719831c5cbe19fb7bab66ed62719b3fc6090120d2cfe1410583190cd650c32a4151550732b0fc97130e5f02aa26cb829600b6ab452b5b11373ec69d4eaae6c392d92da8bcbea85344af9d4699e36fdca075d33f58049fd0a9f6919f3003512a261a00985dc3d9843a822974df30b81732a91ce706c44bde5ff48491a45a5fa8d5d73bba5022af803ab7bd85250e71fc0254fcf078d21eaa5d38724014a85f679e8a7a1aad6ed22602465f90e6dd8ef95df287628832850af7e3628ad09ff90a6dbdf7a0e6d74f508d2a6235d4eae5a828ac95558bbdf72f39af5641dfe3edb0cdaab362805d926106e2af
e = 0x5af5dbe4af4005564908a094e0eabb0a921b7482483a753e2a4d560700cb2b2dc9399b608334e05140f54d90fcbef70cec097e3f75395d0c4799d9ec3e670aca41da0892a7b3d038acb7a518be1ced8d5224354ce39e465450c12be653639a8215afb1ba70b1f8f71fc1a0549853998e2337604fca7edac67dd1e7ddeb897308ebf26ade781710e6a2fe4c533a584566ea42068d0452c1b1ecef00a781b6d31fbab893de0c9e46fce69c71cefad3119e8ceebdab25726a96aaf02a7c4a6a38d2f75f413f89064fef14fbd5762599ca8eb3737122374c5e34a7422ea1b3d7c43a110d3209e1c5e23e4eece9e964da2c447c9e5e1c8a6038dc52d699f9324fd6b9
ct = 0x731ceb0ac8f10c8ff82450b61b414c4f7265ccf9f73b8e238cc7265f83c635575a9381aa625044bde7b34ad7cce901fe7512c934b7f6729584d2a77c47e8422c8c0fe2d3dd12aceda8ef904ad5896b971f8b79048e3e2f99f600bf6bac6cad32f922899c00fdc2d21fcf3d0093216bfc5829f02c08ba5e534379cc9118c347763567251c0fe57c92efe0a96c8595bac2c759837211aac914ea3b62aae096ebb8cb384c481b086e660f0c6249c9574289fe91b683609154c066de7a94eafa749c9e92d83a9d473cc88accd9d4c5754ccdbc5aa77ba9a790bc512404a81fc566df42b652a55b9b8ffb189f734d1c007b6cbdb67e14399182016843e27e6d4e5fca

d = owiener.attack(e, N)
```

### analysis: Solving with oWiener (command 2)

We can use the Python oWiener package to carry out Wiener's Attack: Once we find decryption key $d$, we decrypt the ciphertext $pt = ct^d \pmod{n}$:

```python
# soln.py
pt = pow(ct,d,N)
pt = long_to_bytes(pt)
pt = pt.decode()
print(pt)
```

## Source

- Repository: `silly-lily/CTF-Writeups`
- Path: `2024_PatriotCTF/crypto/BiggerIsBetter/README.md`
- Commit: `052e8f003ca8db06134b81e7b776fc086280b930`
- URL: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2024_PatriotCTF/crypto/BiggerIsBetter/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
