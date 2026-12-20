# Pragyan CTF 2015: Weak RSA

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4B6C71303DC31345`
> Repository: ctfs/write-ups-2015
> Original path: pragyan-ctf-2015/crypto/weak_rsa/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/pragyan-ctf-2015/crypto/weak_rsa/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Pragyan CTF 2015
**Difficulty:** 

## Description

by juanjohn Download the file and inspect it. Inspecting foo2 reveals its a tar file. The public key can be obtained using openssl. The title of the problem suggests the rsa is breakable. The modulus is a 1024 bit number and clearly does not factorise easily implying both the primes are large. The public key exponent is also large. Another possibility is fermat's factorisation. Fermat's factorisation using fermats_factorize.py immediately spits out the two primes. The private key is found using rsatool.py We can now decrypt the base64 encoded cipher to read the message : "Congrats! The flag is too_close_primes"

## Concept

by juanjohn Download the file and inspect it. Inspecting foo2 reveals its a tar file. The public key can be obtained using openssl. The title of the problem suggests the rsa is breakable. The modulus is a 1024 bit number and clearly does not factorise easily implying both the primes are large. The public key exponent is also large. Another possibility is fermat's factorisation. Fermat's factorisation using fermats_factorize.py immediately spits out the two primes. The private key is found using rsatool.py We can now decrypt the base64 encoded cipher to read the message : "Congrats! The flag is too_close_primes"

## Objective

Reproduce the documented solution for Pragyan CTF 2015: Weak RSA and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

python, file, openssl

## Phases

### analysis: Write-up

by juanjohn Download the file and inspect it. Inspecting foo2 reveals its a tar file. The public key can be obtained using openssl. The title of the problem suggests the rsa is breakable. The modulus is a 1024 bit number and clearly does not factorise easily implying both the primes are large. The public key exponent is also large. Another possibility is fermat's factorisation. Fermat's factorisation using fermats_factorize.py immediately spits out the two primes. The private key is found using

```bash
file foo
foo: xz compressed data
```

**Expected:** $python rsatool.py -p 12779877140635552275193974526927174906313992988726945426212616053383820179306398832891367199026816638983953765799977121840616466620283861630627224899027521 -q 12779877140635552275193974526927174906313992988726945426212616053383820179306398832891367199026816638983953765799977121840616466620283861630627224899026453 
Using (p, q) to initialise RSA instance

n =
e8953849f11e932e9127af35e1000000000000000000000000000000000000000000000000000000
000000000000000000000000000000000000000000000051f8eb7d0556e09fffffffffffffffffff
ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff
fffffffffffbad55

e = 65537 (0x10001)

d =
dbbb7e7e7d0a81cad0e0492c01f25a0da5f25a0da5f25a0da5f25a0da5f25a0da5f25a0da5f25a0d
a5f25a0da5f25a0da5f25a0da5f25a0da5f25a0da5f25a594a5dc42a5d15c1d73e28c1d73e28c1d7
3e28c1d73e28c1d73e28c1d73e28c1d73e28c1d73e28c1d73e28c1d73e28c1d73e28c1d73e28c1d7
3e28c1d73e24ac01

p =
f402bcfd15d8f00000000000000000000000000000000000000000000000000000

### analysis: Write-up (command 2)

by juanjohn Download the file and inspect it. Inspecting foo2 reveals its a tar file. The public key can be obtained using openssl. The title of the problem suggests the rsa is breakable. The modulus is a 1024 bit number and clearly does not factorise easily implying both the primes are large. The public key exponent is also large. Another possibility is fermat's factorisation. Fermat's factorisation using fermats_factorize.py immediately spits out the two primes. The private key is found using

```bash
unxz  foo2
```

**Expected:** $python rsatool.py -p 12779877140635552275193974526927174906313992988726945426212616053383820179306398832891367199026816638983953765799977121840616466620283861630627224899027521 -q 12779877140635552275193974526927174906313992988726945426212616053383820179306398832891367199026816638983953765799977121840616466620283861630627224899026453 
Using (p, q) to initialise RSA instance

n =
e8953849f11e932e9127af35e1000000000000000000000000000000000000000000000000000000
000000000000000000000000000000000000000000000051f8eb7d0556e09fffffffffffffffffff
ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff
fffffffffffbad55

e = 65537 (0x10001)

d =
dbbb7e7e7d0a81cad0e0492c01f25a0da5f25a0da5f25a0da5f25a0da5f25a0da5f25a0da5f25a0d
a5f25a0da5f25a0da5f25a0da5f25a0da5f25a0da5f25a594a5dc42a5d15c1d73e28c1d73e28c1d7
3e28c1d73e28c1d73e28c1d73e28c1d73e28c1d73e28c1d73e28c1d73e28c1d73e28c1d73e28c1d7
3e28c1d73e24ac01

p =
f402bcfd15d8f00000000000000000000000000000000000000000000000000000

### analysis: Write-up (command 3)

by juanjohn Download the file and inspect it. Inspecting foo2 reveals its a tar file. The public key can be obtained using openssl. The title of the problem suggests the rsa is breakable. The modulus is a 1024 bit number and clearly does not factorise easily implying both the primes are large. The public key exponent is also large. Another possibility is fermat's factorisation. Fermat's factorisation using fermats_factorize.py immediately spits out the two primes. The private key is found using

```bash
file foo2
rsa-unzipped: POSIX tar archive

tar vxf foo2
./rsa/
./rsa/cipher.enc
./rsa/domain.csr
```

**Expected:** $python rsatool.py -p 12779877140635552275193974526927174906313992988726945426212616053383820179306398832891367199026816638983953765799977121840616466620283861630627224899027521 -q 12779877140635552275193974526927174906313992988726945426212616053383820179306398832891367199026816638983953765799977121840616466620283861630627224899026453 
Using (p, q) to initialise RSA instance

n =
e8953849f11e932e9127af35e1000000000000000000000000000000000000000000000000000000
000000000000000000000000000000000000000000000051f8eb7d0556e09fffffffffffffffffff
ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff
fffffffffffbad55

e = 65537 (0x10001)

d =
dbbb7e7e7d0a81cad0e0492c01f25a0da5f25a0da5f25a0da5f25a0da5f25a0da5f25a0da5f25a0d
a5f25a0da5f25a0da5f25a0da5f25a0da5f25a0da5f25a594a5dc42a5d15c1d73e28c1d73e28c1d7
3e28c1d73e28c1d73e28c1d73e28c1d73e28c1d73e28c1d73e28c1d73e28c1d73e28c1d73e28c1d7
3e28c1d73e24ac01

p =
f402bcfd15d8f00000000000000000000000000000000000000000000000000000

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `pragyan-ctf-2015/crypto/weak_rsa/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/pragyan-ctf-2015/crypto/weak_rsa/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
