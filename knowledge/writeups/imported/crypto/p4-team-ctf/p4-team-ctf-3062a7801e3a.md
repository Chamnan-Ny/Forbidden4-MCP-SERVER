# MITM (crypto, 243p, 34 sovled)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E19AD7C216B1CE11`
> Repository: p4-team/ctf
> Original path: 2018-06-23-google-ctf/crypto_mitm/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-06-23-google-ctf/crypto_mitm/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `diffie_hellman`
**Platform:** 2018 06 23 Google CTF
**Difficulty:** 

## Description

Public 2018 06 23 google ctf write-up for MITM (crypto, 243p, 34 sovled).

## Concept

Public 2018 06 23 google ctf write-up for MITM (crypto, 243p, 34 sovled).

## Objective

Reproduce the documented solution for MITM (crypto, 243p, 34 sovled) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

netcat, python, strings

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
def Handshake(password, reader, writer):
  myPrivateKey = Private()
  myNonce = os.urandom(32)

  WriteBin(writer, myPrivateKey.get_public().serialize())
  WriteBin(writer, myNonce)

  theirPublicKey = ReadBin(reader)
  theirNonce = ReadBin(reader)

  if myNonce == theirNonce:
    return None
  if theirPublicKey in (b'\x00'*32, b'\x01' + (b'\x00' * 31)):
    return None

  theirPublicKey = Public(theirPublicKey)

  sharedKey = myPrivateKey.get_shared_key(theirPublicKey)
  myProof = ComputeProof(sharedKey, theirNonce + password)

  WriteBin(writer, myProof)
  theirProof = ReadBin(reader)

  if not VerifyProof(sharedKey, myNonce + password, theirProof):
    return None

  return sharedKey
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
if myNonce == theirNonce:
    return None
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
if theirPublicKey in (b'\x00'*32, b'\x01' + (b'\x00' * 31)):
    return None
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
def zeroSecret():
    import hashlib
    from curve25519 import Private, Public

    myPrivateKey = Private()
    public_test = ['\1'+('\0'*31),
                   '\0'+('\0'*31)]
    for key in public_test:
        pub = Public(key)
        print(myPrivateKey.get_shared_key(pub, hashlib.sha256)).hexdigest()
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** There are some unusual non-Diffie-Hellman elliptic-curve protocols that need to ensure ``contributory'' behavior. In those protocols, you should reject the 32-byte strings that, in little-endian form, represent 0, 1, 325606250916557431795983626356110631294008115727848805560023387167927233504 (which has order 8), 39382357235489614581723060781553021112529911719440698176882885853963445705823 (which also has order 8), 2^255 - 19 - 1, 2^255 - 19, 2^255 - 19 + 1, 2^255 - 19 + 325606250916557431795983626356110631294008115727848805560023387167927233504, 2^255 - 19 + 39382357235489614581723060781553021112529911719440698176882885853963445705823, 2(2^255 - 19) - 1, 2(2^255 - 19), and 2(2^255 - 19) + 1

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```python
from curve25519 import Private, Public
from crypto_commons.generic import long_to_bytes

def riggedHandshake(server, client):
    zeroPublicKey = long_to_bytes(39382357235489614581723060781553021112529911719440698176882885853963445705823)[::-1]

    print("Rigging handshake")
    clientPublicKey = Public(readBin(client))
    print("Client key = "+str(clientPublicKey))
    clientNonce = readBin(client)
    print("Client nonce = " + clientNonce.encode("hex"))

    serverPublicKey = Public(readBin(server))
    print("Server key = " + str(serverPublicKey))
    serverNonce = readBin(server)
    print("Server nonce = " + serverNonce.encode("hex"))

    print("Sending to server")
    writeBin(server, zeroPublicKey)
    writeBin(server, clientNonce)

    print("Sending to client")
    writeBin(client, zeroPublicKey)
    writeBin(client, serverNonce)

    serverProof = readBin(server)
    clientProof = readBin(client)
    print("Server proof = "+serverProof.encode("hex"))
    print("Client proof = "+clientProof.encode("hex"))

    print("Forwarding proofs")
    writeBin(server, clientProof)
    writeBin(client, serverProof)

    return Private().get_shared_key(Public(zeroPublicKey))
```

## Source

- Repository: `p4-team/ctf`
- Path: `2018-06-23-google-ctf/crypto_mitm/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-06-23-google-ctf/crypto_mitm/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
