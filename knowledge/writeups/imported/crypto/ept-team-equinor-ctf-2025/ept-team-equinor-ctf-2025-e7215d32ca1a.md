# PKCSTIMING: Bleichbacher PKCS#1 chosen-ciphertext timing attack

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3B2AE7C0BE2E699A`
> Repository: ept-team/equinor-ctf-2025
> Original path: writeups/crypto/pkcstiming/coldboots/README.md
> Source: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/crypto/pkcstiming/coldboots/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Equinor CTF 2025
**Difficulty:** 

## Description

Description: Handouts: public.pem, message.txt (ciphertext) and a connection_helper.py (see at the bottom)

## Concept

Description: Handouts: public.pem, message.txt (ciphertext) and a connection_helper.py (see at the bottom)

## Objective

Reproduce the documented solution for PKCSTIMING: Bleichbacher PKCS#1 chosen-ciphertext timing attack and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, pycryptodome

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** Team: coldboots (https://ctftime.org/team/144114/)
Author: @ciphr
Date: 12.11.2025

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
You've discovered a misconfigured oracle. During your investigation, you've intercepted a message—along with its corresponding public key.

By poking around, you've managed to connect to the oracle using the connection helper. However, you haven't yet figured out the correct message size required to communicate with it properly.

Hint: The key to solving this lies in the timing. Strongly recommend utalizing the pwnbox for the best performance.

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
THRESHOLD = 0.1 

def oracle(payload, verbose:bool=False):    
    global ssl_sock
    assert isinstance(payload, bytes) == True    
    start = time.time()
    ssl_sock.sendall(payload)    
    ssl_sock.recv(64)    
    diff = time.time() - start
    if verbose:
        print(f"[+] took={diff}s") 
    return True if diff > THRESHOLD else False
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
-----BEGIN PUBLIC KEY-----
MIGfMA0GCSqGSIb3DQEBAQUAA4GNADCBiQKBgQCPQJc4NNEA0uvCTFZ5N/EJxyl1
bAbO3+nYYe8eXyG6rQtMhn1yBDprlc5bkttXxVdroh+UJOpWtnaFvsQ4pu/rXOh3
QgiYWt5qN+DV/A4ZW0KVj2zfONn/PFaXYFk7ZpeAWNV0yy6ajV9RulfmI1cVfRmi
sT4A8fmNhJzqfkNHdQIDAQAB
-----END PUBLIC KEY-----

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** 770382871fa49bf54d4ff3985d248e9de94258f773a105556b3782e8b4669f0f5f93f3d64c8e0c3e17d9316df7851da568b997348f308fee3f3854c60c8b0179c0dd12c4af057b3c6aca5fec7a305c9d8822b51f2ffdf78233e04a5f57b802cd473a508e0e4e738d3578cf63af54b125d4643635df70de70017a4f157600bc8b

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```python
import socket
import ssl

HOST = ""  
PORT =   
k = 1  # Insert the correct modulus length

def send_test(test: bytes) -> bytes:
    # Create an SSL context
    context = ssl.create_default_context()

    # Establish a secure connection 
    with socket.create_connection((HOST, PORT)) as sock:
        with context.wrap_socket(sock, server_hostname=HOST) as ssl_sock:
            ssl_sock.sendall(test)

            # Receive the response (up to 64 bytes)
            response = ssl_sock.recv(64)

    return response

if __name__ == "__main__":
    # Example message:
    test = b"\x00" * k
    response = send_test(test)
    print("Oracle response:", response)
```

## Source

- Repository: `ept-team/equinor-ctf-2025`
- Path: `writeups/crypto/pkcstiming/coldboots/README.md`
- Commit: `98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d`
- URL: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/crypto/pkcstiming/coldboots/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
