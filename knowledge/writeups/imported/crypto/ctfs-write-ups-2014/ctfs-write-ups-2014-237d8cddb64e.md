# Hack.lu CTF 2014: Wiener

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E436737D0DE9CABC`
> Repository: ctfs/write-ups-2014
> Original path: hack-lu-ctf-2014/wiener/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/hack-lu-ctf-2014/wiener/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Hack Lu CTF 2014
**Difficulty:** 

## Description

The challenge name gives a hint about Wiener, and the Python code shows that RSA is involved (see asn1_encode_priv_key). After reading the Wiener attack details, we are able to retrieve the private exponent d from the pair (e, n) if d is small enough. The challenge code (around line 220) gives us: We can extract the pair (e, n) through the p command: The format of the base64 blob is a set of (len[4], item[len]) for the identifier string, e and n: "00 00 00 07": "ssh-rsa" "00 00 01 00": public exponent "00 00 01 00": modulus We then recover d and the phi totient thanks to the Wiener attack, calculate p (or q) and reuse the asn1_encode_priv_key Python function from the original challenge to ge

## Concept

The challenge name gives a hint about Wiener, and the Python code shows that RSA is involved (see asn1_encode_priv_key). After reading the Wiener attack details, we are able to retrieve the private exponent d from the pair (e, n) if d is small enough. The challenge code (around line 220) gives us: We can extract the pair (e, n) through the p command: The format of the base64 blob is a set of (len[4], item[len]) for the identifier string, e and n: "00 00 00 07": "ssh-rsa" "00 00 01 00": public exponent "00 00 01 00": modulus We then recover d and the phi totient thanks to the Wiener attack, calculate p (or q) and reuse the asn1_encode_priv_key Python function from the original challenge to ge

## Objective

Reproduce the documented solution for Hack.lu CTF 2014: Wiener and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

netcat, python, file, git

## Phases

### analysis: Write-up

The challenge name gives a hint about Wiener, and the Python code shows that RSA is involved (see asn1_encode_priv_key). After reading the Wiener attack details, we are able to retrieve the private exponent d from the pair (e, n) if d is small enough. The challenge code (around line 220) gives us: We can extract the pair (e, n) through the p command: The format of the base64 blob is a set of (len[4], item[len]) for the identifier string, e and n: "00 00 00 07": "ssh-rsa" "00 00 01 00": public ex

```python
d = prng.getrandbits(2048 // 5)
```

**Expected:** shows that RSA is involved (see asn1_encode_priv_key).

### analysis: Write-up (command 2)

The challenge name gives a hint about Wiener, and the Python code shows that RSA is involved (see asn1_encode_priv_key). After reading the Wiener attack details, we are able to retrieve the private exponent d from the pair (e, n) if d is small enough. The challenge code (around line 220) gives us: We can extract the pair (e, n) through the p command: The format of the base64 blob is a set of (len[4], item[len]) for the identifier string, e and n: "00 00 00 07": "ssh-rsa" "00 00 01 00": public ex

```bash
nc wildwildweb.fluxfingers.net 1426
Well if it isn't another one of those shave tails again. Don't you dare think this is gonna be an easy job here, we take no coffee boilers just so ya' know. If you're sure you want to join our deputy ranks, just apply here. If you got any problems just lemme know by typing 'h'.
Command: h
These are the questions you can ask me:
h: Ask the sheriff for help. He might not react too friendly...
r: Get a lock and a locker code. This way you can also unlock the shared locker for everyone!
l: Get a list of all guys that have locks.
p: Get the lock for a particular guy. Why would you need that?
Command: p
So whose lock do you wanna see? sheriff
Here this is sheriff's lock. Why do you need it, hmm?
ssh-rsa AAAAB3NzaC1yc2EAAAEAAoX41P4pzhFgXt8iGGiTfBtwrjduNNZ/m7eMKaLXnKRqYOoCpw/bQOgFtdhUJVlosrHwQ5Y9zWFxTOT8XHDsxNdWrRaF1mHbOdFagB0cOC7ZegSPD4XZCcgRaR0//iYutwzNH6fboap5E58hwUs9/pU0BJHP86WmrpYEMpV4259bzBkuFqpi9oeoA45gwBUY+MyqC+/ladra6OSTEKejw73c9jf8guU0C+9BBbUztqUxiVZQsu+jN9lMenZEd2e1EpoEvPPNlbtg9r/RoSZYUwEkrYxv1xZSuODrSC/MR1BDtBDfxP5fvGvaCMphJEKEpKtbMRvGad8MdTUmp5waVwAAAQACrrY39hUq/U+zot0WWuydW0XnDSuC54o1P3oXUYWdGW9Wy20RcAGV8Qaac9nlcQlQuBQimrTFVJODwsh+DNl/kEdIoTAkANx2tCWR2hfauvlGqq8WQPEyevFr5FuIMGA5R6nDMJyk1syfGivP2s8oX7wvcw5RWuHZNZHM2Y9cRnTsSlhZJkcA9wCk9Nz3w8NbvFefbr+A2jPGwR9oZVCSu+Zw1SJbjlcdWW/kJttZpqBar3ezkXRIss+8s71ke0Z3KxMTP8aP+ryzdSNyuUmjcEuFlt9KRPCFOT7iv4D485NxntlKs0iFL2peDEk++jLaW/YBBjoDO+r3O6R9ggXb sheriff
```

**Expected:** shows that RSA is involved (see asn1_encode_priv_key).

### analysis: Write-up (command 3)

The challenge name gives a hint about Wiener, and the Python code shows that RSA is involved (see asn1_encode_priv_key). After reading the Wiener attack details, we are able to retrieve the private exponent d from the pair (e, n) if d is small enough. The challenge code (around line 220) gives us: We can extract the pair (e, n) through the p command: The format of the base64 blob is a set of (len[4], item[len]) for the identifier string, e and n: "00 00 00 07": "ssh-rsa" "00 00 01 00": public ex

```python
import ContinuedFractions, Arithmetic, RSAvulnerableKeyGenerator
import sys
import base64
import struct
import math
import fractions
import gmpy
import sympy

import pyasn1_modules.rfc3447
import pyasn1.codec.ber.encoder

def hack_RSA(e,n):
  '''
  Finds d knowing (e,n)
  applying the Wiener continued fraction attack
  '''
  frac = ContinuedFractions.rational_to_contfrac(e, n)
  convergents = ContinuedFractions.convergents_from_contfrac(frac)

  for (k,d) in convergents:

    #check if d is actually the key
    if k!=0 and (e*d-1)%k == 0:
      phi = (e*d+1)//k
      s = n - phi + 1
      # check if the equation x^2 - s*x + n = 0
      # has integer roots
      discr = s*s - 4*n
      if(discr>=0):
        t = Arithmetic.is_perfect_square(discr)
        if t!=-1 and (s+t)%2==0:
          print("Hacked!")
          return d,phi

def test_hack_RSA(e,n):
  print("Testing Wiener Attack")
  times = 1

  while(times>0):
    #e,n,d = RSAvulnerableKeyGenerator.generateKeys(1024)
    print("(e,n) is (", e, ", ", n, ")")

    hacked_d = hack_RSA(e, n)

    print("hacked_d = ", hacked_d)
    print("-------------------------")
    times -= 1

  return hacked_d

def asn1_encode_priv_key(N, e, d, p, q):
  key = pyasn1_modules.rfc3447.RSAPrivateKey()
  dp = d % (p - 1)
  dq = d % (q - 1)
  qInv = gmpy.invert(q, p)
  #assert (qInv * q) % p == 1
  key.setComponentByName('version', 0)
  key.setComponentByName('modulus', N)
  key.setComponentByName('publicExponent', e)
  key.setComponentByName('privateExponent', d)
  key.setComponentByName('prime1', p)
  key.setComponentByName('prime2', q)
  key.setComponentByName('exponent1', dp)
  key.setComponentByName('exponent2', dq)
  key.setComponentByName('coefficient', qInv)
  ber_key = pyasn1.codec.ber.encoder.encode(key)
  pem_key = base64.b64encode(ber_key).decode("ascii")
  out = ['<REDACTED_PRIVATE_KEY>\n')
  out = "\n".join(out)
  return out.encode("ascii")

if __name__ == "__main__":
  sys.setrecursionlimit(1500)

  keydata = base64.b64decode(sys.argv[1])

  parts = []
  while keydata:
    # read the length of the data
    dlen = struct.unpack('>I', keydata[:4])[0]

    # read in  bytes
    data, keydata = keydata[4:dlen+4], keydata[4+dlen:]

    parts.append(data)

  e_val = eval('0x' + ''.join(['%02X' % struct.unpack('B', x)[0] for x in
      parts[1]]))
  n_val = eval('0x' + ''.join(['%02X' % struct.unpack('B', x)[0] for x in
      parts[2]]))

  print hex(e_val)

  d_val, phi_val = test_hack_RSA(e_val, n_val)
  #d_val = 724746542590011388513367385228693742222740657137483753552318433232068370338961145215199994578740789016238655979015224570943L
  #phi_val = 338630205260455689413627911306068443537112802550361922213620660503310212139001530156458392949653034244789612680980241965923780722889133495349537107789761426092510299239678696031652780059016898519278860185536978111680123402473365833456785718098200501968322228116681190425490850863660038143310790555506293106612832752816526294946244330554558811312381169746599669997187914877490856336218310169927726408740994026774015446804415510971495034414170679517574320170326096806247477803294330492724911633596245761058343100118785517282649648198386928412053124797987039344718844068821755346442016872442675863694586221009879142600L

  print("n:%s\n"% n_val)
  print("e:%s\n"% e_val)
  print("d:%s\n"% d_val)
  print("phi:%s\n"% phi_val)

  p_val = sympy.Symbol('p_val')
  eq = sympy.Eq(p_val*p_val + (n_val+1-phi_val)*p_val + n_val)
  solved = sympy.solve(eq, p_val)

  p_val = int(-1*(solved[0]))
  q_val = int(-1*(solved[1]))

  print n_val == p_val*q_val

  print("p:%s\n"% p_val)
  print("q:%s\n"% q_val)

  print repr(p_val)
  print type(p_val)
  print asn1_encode_priv_key(n_val, e_val, d_val, p_val, q_val)
```

**Expected:** shows that RSA is involved (see asn1_encode_priv_key).

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `hack-lu-ctf-2014/wiener/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/hack-lu-ctf-2014/wiener/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
