# double dash

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-52EFAFBFA242C155`
> Repository: ZeroDay-AGH/cyber-kampus-ctf-25-writeups
> Original path: double_dash/exploit.py
> Source: https://github.com/ZeroDay-AGH/cyber-kampus-ctf-25-writeups/blob/a16b35c70c9fa1661f2997019b57770b3cbf17f8/double_dash/exploit.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `elliptic_curve`
**Platform:** Unknown
**Difficulty:** 

## Description

Exploit client for ECDSA malleability challenge.
Reads the original sig printed by server, computes (r, n-s), and submits it.

## Concept

Exploit client for ECDSA malleability challenge.
Reads the original sig printed by server, computes (r, n-s), and submits it.

## Objective

Use the documented exploit local script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- double dash
- crypto
- Python
- exploit local

## Tools

python

## Phases

### analysis: Review the documented script

Exploit client for ECDSA malleability challenge.
Reads the original sig printed by server, computes (r, n-s), and submits it.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: double dash

Run the documented double dash script with challenge-specific values.

```python
#!/usr/bin/env python3
"""
Exploit client for ECDSA malleability challenge.
Reads the original sig printed by server, computes (r, n-s), and submits it.
"""
import socket
import re
from ecdsa import SECP256k1
import binascii

HOST = "127.0.0.1"
PORT = 1337
SIG_LEN = 64  # bytes

def extract_sig_hex(text):
    # find first 128-hex-character block
    match = re.search(r"([0-9a-fA-F]{128})", text)
    if not match:
        raise ValueError("Cannot find signature hex in server output")
    return match.group(1)

def malleate(sig_hex):
    r = int(sig_hex[:64], 16)
    s = int(sig_hex[64:], 16)
    n = SECP256k1.order
    s_alt = (n - s) % n
    r_bytes = r.to_bytes(32, "big")
    s_bytes = s_alt.to_bytes(32, "big")
    return (r_bytes + s_bytes).hex()

def main():
    with socket.create_connection((HOST, PORT)) as s:
        # read initial banner until prompt
        data = b""
        while b"Whisper your signature" not in data:
            chunk = s.recv(4096)
            if not chunk:
                break
            data += chunk
        text = data.decode(errors="ignore")
        print("[<] Server output:")
        print(text)

        sig_hex = extract_sig_hex(text)
        mal_sig_hex = malleate(sig_hex)
        print(f"[+] Original sig: {sig_hex}")
        print(f"[+] Malleated sig (r||n-s): {mal_sig_hex}")

        # send malleated signature
        s.sendall((mal_sig_hex + "\n").encode())
        # print(mal_sig_hex)

        # read response
        reply = b""
        while True:
            chunk = s.recv(4096)
            if not chunk:
                break
            reply += chunk
        print("[<] Server response:")
        print(reply.decode(errors="ignore"))

if __name__ == "__main__":
    main()
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: exploit local

Run the documented exploit local script with challenge-specific values.

```python
#!/usr/bin/env python3
"""
Exploit client for ECDSA malleability challenge.
Reads the original sig printed by server, computes (r, n-s), and submits it.
"""
import socket
import re
from ecdsa import SECP256k1
import binascii

SIG_LEN = 64  # bytes

def extract_sig_hex(text):
    # find first 128-hex-character block
    match = re.search(r"([0-9a-fA-F]{128})", text)
    if not match:
        raise ValueError("Cannot find signature hex in server output")
    return match.group(1)

def malleate(sig_hex):
    r = int(sig_hex[:64], 16)
    s = int(sig_hex[64:], 16)
    n = SECP256k1.order
    s_alt = (n - s) % n
    r_bytes = r.to_bytes(32, "big")
    s_bytes = s_alt.to_bytes(32, "big")
    return (r_bytes + s_bytes).hex()

def main():
    text = input('Insert signature:')
    sig_hex = extract_sig_hex(text)
    mal_sig_hex = malleate(sig_hex)
    print(f"[+] Original sig: {sig_hex}")
    print(f"[+] Malleated sig (r||n-s): {mal_sig_hex}")

if __name__ == "__main__":
    main()
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `ZeroDay-AGH/cyber-kampus-ctf-25-writeups`
- Path: `double_dash/exploit.py`
- Commit: `a16b35c70c9fa1661f2997019b57770b3cbf17f8`
- URL: https://github.com/ZeroDay-AGH/cyber-kampus-ctf-25-writeups/blob/a16b35c70c9fa1661f2997019b57770b3cbf17f8/double_dash/exploit.py
- Source: https://github.com/ZeroDay-AGH/cyber-kampus-ctf-25-writeups/blob/a16b35c70c9fa1661f2997019b57770b3cbf17f8/double_dash/exploit_local.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
