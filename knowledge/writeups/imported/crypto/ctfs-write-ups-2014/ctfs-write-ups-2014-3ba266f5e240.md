# ASIS Cyber Security Contest Quals 2014: Archaic

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D44089547636D1AD`
> Repository: ctfs/write-ups-2014
> Original path: asis-ctf-quals-2014/archaic/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-quals-2014/archaic/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `lattice`
**Platform:** Asis CTF Quals 2014
**Difficulty:** 

## Description

I started to 'crack' this challenge long after the CTF but luckily for us this challenge is completely offline. You get everything you need from the given source file. When you open the source file (and after you unpack it) you'll see that you're given 3 files (I've also included these in the write-up): A python script A public key An encrypted message So let's start by studying the python code. The most important thing here is not the encryption method but rather the method of how the encryption keys are made. If you analyze this you might notice this is a Merkle-Hellman cryptosystem, this is also easy to find by googling a snippet of the code. The Merkle-Hellman cryptosystem is a very old

## Concept

I started to 'crack' this challenge long after the CTF but luckily for us this challenge is completely offline. You get everything you need from the given source file. When you open the source file (and after you unpack it) you'll see that you're given 3 files (I've also included these in the write-up): A python script A public key An encrypted message So let's start by studying the python code. The most important thing here is not the encryption method but rather the method of how the encryption keys are made. If you analyze this you might notice this is a Merkle-Hellman cryptosystem, this is also easy to find by googling a snippet of the code. The Merkle-Hellman cryptosystem is a very old

## Objective

Reproduce the documented solution for ASIS Cyber Security Contest Quals 2014: Archaic and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

python, file, gmpy2, sage

## Phases

### analysis: Write-up

I started to 'crack' this challenge long after the CTF but luckily for us this challenge is completely offline. You get everything you need from the given source file. When you open the source file (and after you unpack it) you'll see that you're given 3 files (I've also included these in the write-up): A python script A public key An encrypted message So let's start by studying the python code. The most important thing here is not the encryption method but rather the method of how the encryptio

```python
def makeKey(n):
	privKey = [random.randint(1, 4**n)]
	s = privKey[0]
	for i in range(1, n):
		privKey.append(random.randint(s + 1, 4**(n + i)))
		s += privKey[i]
	q = random.randint(privKey[n-1] + 1, 2*privKey[n-1])
	r = random.randint(1, q)
	while gmpy2.gcd(r, q) != 1:
		r = random.randint(1, q)
	pubKey = [ r*w % q for w in privKey ]
	return privKey, q, r, pubKey
```

**Expected:** | I(nxn)  O(nx1) |
| P(1xn) -C(1x1) |

### analysis: Write-up (command 2)

I started to 'crack' this challenge long after the CTF but luckily for us this challenge is completely offline. You get everything you need from the given source file. When you open the source file (and after you unpack it) you'll see that you're given 3 files (I've also included these in the write-up): A python script A public key An encrypted message So let's start by studying the python code. The most important thing here is not the encryption method but rather the method of how the encryptio

```python
# open the public key and strip the spaces so we have a decent array
fileKey = open("pubKey.txt", 'rb')
pubKey = fileKey.read().replace(' ', '').replace('L','').split(',')
nbit = len(pubKey)
# open the encoded message
fileEnc = open("enc.txt", 'rb')
encoded = fileEnc.read().replace('L','')
print "start"
# create a large matrix of 0's (dimensions are public key length +1)
A = Matrix(ZZ,nbit+1,nbit+1)
# fill in the identity matrix
for i in xrange(nbit):
    A[i,i] = 1
# replace the bottom row with your public key
for i in xrange(nbit):
    A[i,nbit] = pubKey[i]
# last element is the encoded message
A[nbit,nbit] = -int(encoded)

res = A.LLL()
resfil = open("res.txt", 'wb')
resfil.write(res.str())

# print solution
M = res.row(295).list()
print M
```

**Expected:** | I(nxn)  O(nx1) |
| P(1xn) -C(1x1) |

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `asis-ctf-quals-2014/archaic/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-quals-2014/archaic/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
