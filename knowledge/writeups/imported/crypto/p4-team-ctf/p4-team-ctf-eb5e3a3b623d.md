# ppc 60

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-81785693C5E61BEF`
> Repository: p4-team/ctf
> Original path: 2016-02-20-internetwache/ppc_60/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-02-20-internetwache/ppc_60/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 2016 02 20 Internetwache
**Difficulty:** 

## Description

Description: We all know that prime numbers are quite important in cryptography. Can you help me to find some? ENG PL The server sends input as: Hi, you know that prime numbers are important, don't you? Help me calculating the next prime! Level 1.: Find the next prime number after 8: And our task is to provide next prime numer after given number. Numbers were small so we could have implemented a naive algorithm or a sieve, but instead we just used gmpy2.next_prime: And after 100 examples we got a flag: <REDACTED_FLAG> PL version Serwer przysyła dane w formacie: Hi, you know that prime numbers are important, don't you? Help me calculating the next prime! Level 1.: Find the next prime

## Concept

Description: We all know that prime numbers are quite important in cryptography. Can you help me to find some? ENG PL The server sends input as: Hi, you know that prime numbers are important, don't you? Help me calculating the next prime! Level 1.: Find the next prime number after 8: And our task is to provide next prime numer after given number. Numbers were small so we could have implemented a naive algorithm or a sieve, but instead we just used gmpy2.next_prime: And after 100 examples we got a flag: <REDACTED_FLAG> PL version Serwer przysyła dane w formacie: Hi, you know that prime numbers are important, don't you? Help me calculating the next prime! Level 1.: Find the next prime

## Objective

Reproduce the documented solution for ppc 60 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- It's Prime Time! (PPC, 60p)
- It's Prime Time! (PPC, 60p) (command 2)

## Tools

python, gmpy2

## Phases

### analysis: It's Prime Time! (PPC, 60p)

Description: We all know that prime numbers are quite important in cryptography. Can you help me to find some? ENG PL The server sends input as: Hi, you know that prime numbers are important, don't you? Help me calculating the next prime! Level 1.: Find the next prime number after 8: And our task is to provide next prime numer after given number. Numbers were small so we could have implemented a naive algorithm or a sieve, but instead we just used gmpy2.next_prime: And after 100 examples we got

```python
import re
import socket
import gmpy2
from time import sleep

def main():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect(("{target_ip}", 11059))
    regex = "Level \d+\.: .* (\d+)"
    initial_data = str(s.recv(4096))
    print(initial_data)
    while True:
        sleep(1)
        task = str(s.recv(4096))
        m = re.search(regex, task)
        print(task)
        previous_number = int(m.group(1))
        result = int(gmpy2.next_prime(previous_number))
        print("result = "+str(result))
        s.sendall(str(result) + "\n")
    pass

main()
```

### analysis: It's Prime Time! (PPC, 60p) (command 2)

Description: We all know that prime numbers are quite important in cryptography. Can you help me to find some? ENG PL The server sends input as: Hi, you know that prime numbers are important, don't you? Help me calculating the next prime! Level 1.: Find the next prime number after 8: And our task is to provide next prime numer after given number. Numbers were small so we could have implemented a naive algorithm or a sieve, but instead we just used gmpy2.next_prime: And after 100 examples we got

```python
import re
import socket
import gmpy2
from time import sleep

def main():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect(("{target_ip}", 11059))
    regex = "Level \d+\.: .* (\d+)"
    initial_data = str(s.recv(4096))
    print(initial_data)
    while True:
        sleep(1)
        task = str(s.recv(4096))
        m = re.search(regex, task)
        print(task)
        previous_number = int(m.group(1))
        result = int(gmpy2.next_prime(previous_number))
        print("result = "+str(result))
        s.sendall(str(result) + "\n")
    pass

main()
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-02-20-internetwache/ppc_60/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-02-20-internetwache/ppc_60/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
