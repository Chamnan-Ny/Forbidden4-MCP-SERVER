# sol

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D0AABFB4188278FB`
> Repository: RPISEC/HackTheVote
> Original path: 2016/crypto/trumpTrump/sol/solve.py
> Source: https://github.com/RPISEC/HackTheVote/blob/266fab23b441169435aa9fbaa8814cf33250b293/2016/crypto/trumpTrump/sol/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 2016
**Difficulty:** 

## Description

DOMAIN = "trumptrump.pwn.republican" DOMAIN = "localhost" PORT=1337 create an INET, STREAMing socket s.send(str(tosign) + '\r\n') print s.recv(4096)

## Concept

DOMAIN = "trumptrump.pwn.republican" DOMAIN = "localhost" PORT=1337 create an INET, STREAMing socket s.send(str(tosign) + '\r\n') print s.recv(4096)

## Objective

Use the documented sol script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- sol
- crypto

## Phases

### analysis: Review the documented script

DOMAIN = "trumptrump.pwn.republican" DOMAIN = "localhost" PORT=1337 create an INET, STREAMing socket s.send(str(tosign) + '\r\n') print s.recv(4096)

**Expected:** The script's inputs and assumptions match the target.

### exploitation: sol

Run the documented sol script with challenge-specific values.

```python
import socket
import sys

#DOMAIN = "trumptrump.pwn.republican"
DOMAIN = "{target_ip}"
PORT = 3609

#DOMAIN = "localhost"
#PORT=1337

tosign = int(open("../handout/trump.jpg", "rb").read().encode("hex"), 16)
n = int(open("../handout/trumpkey").readlines()[1].split()[1])
#create an INET, STREAMing socket
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect((DOMAIN, PORT))

s.recv(1024)

#s.send(str(tosign) + '\r\n')
#print s.recv(4096)
s.send(str((pow(2,65537,n)*tosign)%n) + '\r\n')
r = s.recv(4096)
r = r[r.index("kid: ")+5:]
r = int(r[:r.index('\n')])
s.close()
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect((DOMAIN, PORT))
s.send(str((r/2)%n) + '\r\n')

while True:
    sys.stdout.write(s.recv(1).strip())
    sys.stdout.flush()
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `RPISEC/HackTheVote`
- Path: `2016/crypto/trumpTrump/sol/solve.py`
- Commit: `266fab23b441169435aa9fbaa8814cf33250b293`
- URL: https://github.com/RPISEC/HackTheVote/blob/266fab23b441169435aa9fbaa8814cf33250b293/2016/crypto/trumpTrump/sol/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
