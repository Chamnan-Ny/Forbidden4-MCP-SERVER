# Extremely Convenient Breaker

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-72E032222991C7F5`
> Repository: CUCTF/ctf-writeups
> Original path: lactf-2025/crypto/extremely-convenient-breaker/README.md
> Source: https://github.com/CUCTF/ctf-writeups/blob/735ab9bae56924b6ef14323a8f57b96076d0c19c/lactf-2025/crypto/extremely-convenient-breaker/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Lactf 2025
**Difficulty:** 

## Description

This challenge uses an insecure implementation of AES encryption (AES EBC mode) with an oracle to allow the user to decrypt the flag with a chosen ciphertext attack. The attacker can decrypt the flag in two chunks, as the the server uses ECB mode and gives a decryption oracle, so blocks will always be decrypted and encrytped the same way. The attacker can then stitch the two chunks together to get the full flag. Artifacts: chall.py: vulnerable python process which communicates over a socket solve.py: Python script to solve the challenge Dockerfile: Dockerfile to build the challenge flag.txt: Flag file challenge.yaml: Challenge metadata file

## Concept

While it is generally bad form to allow an attacker to make arbitrary calls to a decryption function, the real problem here is that the server uses electronic code book (ECB) mode. AES is a block cipher, meaning that it encrypts 16 bytes at a time. In most modes, such as cipher block chaining (CBC), the ciphertext is dependent on the previous ciphertext. In other commonly used modes, like counter (CTR) mode, the ciphertext is dependent on a nonce and a counter, which allows for faster computation while ensuring a given block of plaintext will be encrypted to a different ciphertext on successive encryptions. This implementation uses ECB mode, which is the simplest mode of AES. In ECB mode, th

## Objective

Reproduce the documented solution for Extremely Convenient Breaker and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Context
- Vulnerability
- Exploitation
- Configuration Notes

## Tools

python, file, docker

## Phases

### analysis: Context

The extremely-convenient-breaker challenge authors provide a domain and port to connect to the challenge. They also provide a copy of the source code (chall.py). When a user connects to the server, they are greeted with the following message: Digging into the (chall.py) source code, we can analyze what is going on. The server first generates a key key = os.urandom(16): 16 random bytes and unique for each user. The server then encrypts the flag with the line: cipher = AES.new(key, AES.MODE_ECB).

Documented artifact:
Here's the encrypted flag in hex:
f0ab46e5aaed7c3583dc07aa0d92ff5d0678dee818e4f8446b97d065689c330469167cc09701d519cc5b1a3d24e44419141b701d53504e2e056f46d65515f8be
Alright, lemme spin up my Extremely Convenient Breaker (trademark copyright all rights reserved).
What ciphertext do you want me to break in an extremely convenient manner? Enter as hex:

### analysis: Vulnerability

While it is generally bad form to allow an attacker to make arbitrary calls to a decryption function, the real problem here is that the server uses electronic code book (ECB) mode. AES is a block cipher, meaning that it encrypts 16 bytes at a time. In most modes, such as cipher block chaining (CBC), the ciphertext is dependent on the previous ciphertext. In other commonly used modes, like counter (CTR) mode, the ciphertext is dependent on a nonce and a counter, which allows for faster computatio

Documented artifact:
b'
\x9f\xd9q\xef\xf3\xbc\xd9\x15bZ\xbei\xb7\xe8\xff\xeb
\x9f\xd9q\xef\xf3\xbc\xd9\x15bZ\xbei\xb7\xe8\xff\xeb
\x9f\xd9q\xef\xf3\xbc\xd9\x15bZ\xbei\xb7\xe8\xff\xeb
\x9f\xd9q\xef\xf3\xbc\xd9\x15bZ\xbei\xb7\xe8\xff\xeb'

### exploitation: Exploitation

Exploit overview: The exploit uses the fact that blocks will always be encrypted the same using to pull out the flag piece by piece. Input restrictions: The program checks to ensure the flag ciphertext is not being decrypted directly, and that the input is 64 bytes. Exploit Description: The program creates a key, encrypts the flag, and then allows the user to decrypt arbitrary ciphertexts. The user can send any ciphertext they want, as long as it is 64 bytes and not the encrypted flag, but it on

**Expected:** |--valid--|--valid--|--valid--|--TRASH--|
...
|--TRASH--|--valid--|--valid--|--valid--|

### analysis: Configuration Notes

The challenge is run in a docker container. The Dockerfile is provided in the repository. To build the container, run: To execute the script against the target running in the container, set the port in the file (if you needed to change it when starting the docker container), and run: To run it against a remote deployment, set the HOST and PORT variables in solve.py to the remote host and port, and run:

```bash
docker build -t extremly-convenient-breaker .
```

### analysis: Configuration Notes (command 2)

The challenge is run in a docker container. The Dockerfile is provided in the repository. To build the container, run: To execute the script against the target running in the container, set the port in the file (if you needed to change it when starting the docker container), and run: To run it against a remote deployment, set the HOST and PORT variables in solve.py to the remote host and port, and run:

```bash
docker run -it -p 5000:5000 extremly-convenient-breaker
```

### analysis: Configuration Notes (command 3)

The challenge is run in a docker container. The Dockerfile is provided in the repository. To build the container, run: To execute the script against the target running in the container, set the port in the file (if you needed to change it when starting the docker container), and run: To run it against a remote deployment, set the HOST and PORT variables in solve.py to the remote host and port, and run:

```bash
python3 solve.py
```

## Source

- Repository: `CUCTF/ctf-writeups`
- Path: `lactf-2025/crypto/extremely-convenient-breaker/README.md`
- Commit: `735ab9bae56924b6ef14323a8f57b96076d0c19c`
- URL: https://github.com/CUCTF/ctf-writeups/blob/735ab9bae56924b6ef14323a8f57b96076d0c19c/lactf-2025/crypto/extremely-convenient-breaker/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
