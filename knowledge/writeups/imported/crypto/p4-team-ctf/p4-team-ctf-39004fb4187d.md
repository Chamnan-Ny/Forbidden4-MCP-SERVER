# Boxes of ballots (crypto 200)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-488592FAA1FEC6D3`
> Repository: p4-team/ctf
> Original path: 2016-11-05-hack-the-vote/ballots_crypto_200/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-11-05-hack-the-vote/ballots_crypto_200/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** 2016 11 05 Hack The Vote
**Difficulty:** 

## Description

Public 2016 11 05 hack the vote write-up for Boxes of ballots (crypto 200).

## Concept

Public 2016 11 05 hack the vote write-up for Boxes of ballots (crypto 200).

## Objective

Reproduce the documented solution for Boxes of ballots (crypto 200) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
import socket
import string

import sys
from flask import json

url = "boxesofballots.pwn.republican"
port = 9001
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect((url, port))

def blackbox_encrypt(data):
    data = '{"op": "enc", "data": "' + data + '"}'
    s.sendall(data + "\n")
    result = s.recv(9999)
    loaded = json.loads(result)
    return loaded['data']

def chunk(input_data, size):
    return [input_data[i * size:(i + 1) * size] for i in range(len(input_data) / size)]

if __name__ == "__main__":
    suffix = ""
    for i in range(63 - len(suffix), 0, -1):
        data = 'A' * i
        correct = chunk(blackbox_encrypt(data), 32)[3]
        for c in '{' + "}" + "_" + string.letters + string.digits:
            test = data + suffix + c
            try:
                encrypted = chunk(blackbox_encrypt(test), 32)[3]
                if correct == encrypted:
                    suffix += c
                    print('FOUND', 63 - i, c)
                    if c == "}":
                        print(suffix)
                        sys.exit()
                    break
            except:
                pass
    print(suffix)
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
import socket
import string

import sys
from flask import json

url = "boxesofballots.pwn.republican"
port = 9001
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect((url, port))

def blackbox_encrypt(data):
    data = '{"op": "enc", "data": "' + data + '"}'
    s.sendall(data + "\n")
    result = s.recv(9999)
    loaded = json.loads(result)
    return loaded['data']

def chunk(input_data, size):
    return [input_data[i * size:(i + 1) * size] for i in range(len(input_data) / size)]

if __name__ == "__main__":
    suffix = ""
    for i in range(63 - len(suffix), 0, -1):
        data = 'A' * i
        correct = chunk(blackbox_encrypt(data), 32)[3]
        for c in '{' + "}" + "_" + string.letters + string.digits:
            test = data + suffix + c
            try:
                encrypted = chunk(blackbox_encrypt(test), 32)[3]
                if correct == encrypted:
                    suffix += c
                    print('FOUND', 63 - i, c)
                    if c == "}":
                        print(suffix)
                        sys.exit()
                    break
            except:
                pass
    print(suffix)
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-11-05-hack-the-vote/ballots_crypto_200/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-11-05-hack-the-vote/ballots_crypto_200/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
