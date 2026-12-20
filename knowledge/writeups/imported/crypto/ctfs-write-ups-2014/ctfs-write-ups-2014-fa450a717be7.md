# Plaid CTF 2014: graphs

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4A16987FEDFE15C7`
> Repository: ctfs/write-ups-2014
> Original path: plaid-ctf-2014/graphs/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/plaid-ctf-2014/graphs/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Plaid CTF 2014
**Difficulty:** 

## Description

So, first of all, what are our files? Ciphertext - encoded array of 1024 big numbers. Plaintext - the sum of 64 numbers from the cleartext. Public key - encoded graph (list of lists). Private key - indexes of numbers in the cleartext, which generate a cleartext. A genkey.py script that performs the encryption. So we have the public key with 1024 vertices, but we need only 64 of them. Let’s take a closer look at how the key generation works: So len(tocover) = 1024 - 64 = 960. Let’s take 2 random vertices, 1 from the private key, 1 from the tocover set, and we ‘connect’ them. We can then compute lengths of private keys vertices (count of connected element) = 960 / 64 = 15 (will be same for all

## Concept

So, first of all, what are our files? Ciphertext - encoded array of 1024 big numbers. Plaintext - the sum of 64 numbers from the cleartext. Public key - encoded graph (list of lists). Private key - indexes of numbers in the cleartext, which generate a cleartext. A genkey.py script that performs the encryption. So we have the public key with 1024 vertices, but we need only 64 of them. Let’s take a closer look at how the key generation works: So len(tocover) = 1024 - 64 = 960. Let’s take 2 random vertices, 1 from the private key, 1 from the tocover set, and we ‘connect’ them. We can then compute lengths of private keys vertices (count of connected element) = 960 / 64 = 15 (will be same for all

## Objective

Reproduce the documented solution for Plaid CTF 2014: graphs and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Phases

### analysis: Write-up

So, first of all, what are our files? Ciphertext - encoded array of 1024 big numbers. Plaintext - the sum of 64 numbers from the cleartext. Public key - encoded graph (list of lists). Private key - indexes of numbers in the cleartext, which generate a cleartext. A genkey.py script that performs the encryption. So we have the public key with 1024 vertices, but we need only 64 of them. Let’s take a closer look at how the key generation works: So len(tocover) = 1024 - 64 = 960. Let’s take 2 random

```py
vertices = range(self.keylen)
privkey = random.sample(vertices,self.keylen>>4)
#privkey = random 64 vertices

tocover = set(vertices).difference(set(privkey))
#tocover = all others vertices

G = [0]*self.keylen
for v in vertices:
  G[v] = []
#just graph init

#!!! the most important part !!!
while len(tocover) > 0:
  src = random.choice(privkey)
  dst = random.choice(list(tocover))
  G[src].append(dst)
  G[dst].append(src)
  tocover = tocover.difference(set([dst]))
```

**Expected:** The flag is: 3veryb0dy_poops~

### analysis: Write-up (command 2)

So, first of all, what are our files? Ciphertext - encoded array of 1024 big numbers. Plaintext - the sum of 64 numbers from the cleartext. Public key - encoded graph (list of lists). Private key - indexes of numbers in the cleartext, which generate a cleartext. A genkey.py script that performs the encryption. So we have the public key with 1024 vertices, but we need only 64 of them. Let’s take a closer look at how the key generation works: So len(tocover) = 1024 - 64 = 960. Let’s take 2 random

```py
others = list(set(vertices).difference(set(privkey)))
for o in others:
  for n in others:
    if random.getrandbits(5) == 0:
      if o not in G[n]:
        G[n].append(o)
        G[o].append(n)
```

**Expected:** The flag is: 3veryb0dy_poops~

### analysis: Write-up (command 3)

So, first of all, what are our files? Ciphertext - encoded array of 1024 big numbers. Plaintext - the sum of 64 numbers from the cleartext. Public key - encoded graph (list of lists). Private key - indexes of numbers in the cleartext, which generate a cleartext. A genkey.py script that performs the encryption. So we have the public key with 1024 vertices, but we need only 64 of them. Let’s take a closer look at how the key generation works: So len(tocover) = 1024 - 64 = 960. Let’s take 2 random

```py
privkey = []
for index, el in enumerate(self.pubkey):
  if len(el) <= 30:
    privkey.append(index)
self.privkey = privkey
```

**Expected:** The flag is: 3veryb0dy_poops~

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `plaid-ctf-2014/graphs/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/plaid-ctf-2014/graphs/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
