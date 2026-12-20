# regexpire

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2651B980A60BAED5`
> Repository: p4-team/ctf
> Original path: 2016-09-16-csaw/regexpire/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-09-16-csaw/regexpire/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** 2016 09 16 CSAW
**Difficulty:** 

## Description

ENG PL Task almost identical to https://github.com/p4-team/ctf/tree/master/2016-06-04-backdoor-ctf/ppc_isolve so we solved it pretty much the same way - with simplified xeger: With modifications to: because the server did not handle everything. <REDACTED_FLAG> PL version Zadanie prawie identyczne jak https://github.com/p4-team/ctf/tree/master/2016-06-04-backdoor-ctf/ppc_isolve więc rozwiązaliśmy je tak samo, zmodyfikowanym xegerem: Z modyfikacją dla: Bo serwer nie wszystko dobrze parsował. <REDACTED_FLAG>

## Concept

ENG PL Task almost identical to https://github.com/p4-team/ctf/tree/master/2016-06-04-backdoor-ctf/ppc_isolve so we solved it pretty much the same way - with simplified xeger: With modifications to: because the server did not handle everything. <REDACTED_FLAG> PL version Zadanie prawie identyczne jak https://github.com/p4-team/ctf/tree/master/2016-06-04-backdoor-ctf/ppc_isolve więc rozwiązaliśmy je tak samo, zmodyfikowanym xegerem: Z modyfikacją dla: Bo serwer nie wszystko dobrze parsował. <REDACTED_FLAG>

## Objective

Reproduce the documented solution for regexpire and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Regexpire (Misc/PPC, 100p)
- Regexpire (Misc/PPC, 100p) (command 2)
- Regexpire (Misc/PPC, 100p) (command 3)

## Tools

python

## Phases

### analysis: Regexpire (Misc/PPC, 100p)

ENG PL Task almost identical to https://github.com/p4-team/ctf/tree/master/2016-06-04-backdoor-ctf/ppc_isolve so we solved it pretty much the same way - with simplified xeger: With modifications to: because the server did not handle everything. <REDACTED_FLAG> PL version Zadanie prawie identyczne jak https://github.com/p4-team/ctf/tree/master/2016-06-04-backdoor-ctf/ppc_isolve więc rozwiązaliśmy je tak samo, zmodyfikowanym xegerem: Z modyfikacją dla: Bo serwer nie wszystko dob

```python
import socket
from rstr import xeger

def recvuntil(s, tails):
    data = ""
    while True:
        for tail in tails:
            if tail in data:
                return data
        data += s.recv(1)

def main():
    url = "misc.chal.csaw.io"
    port = 8001
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect((url, port))
    task1 = recvuntil(s, "\n")
    print(task1)
    while True:
        task2 = recvuntil(s, "\n")
        print(task2)
        to_solve = task2[:-1]
        if len(to_solve) != 0:
            print("to solve = '%s'" % to_solve)
            solution = xeger(to_solve)
            print("solution  = %s" % solution)
            s.sendall(solution + "\n")
main()
```

### analysis: Regexpire (Misc/PPC, 100p) (command 2)

ENG PL Task almost identical to https://github.com/p4-team/ctf/tree/master/2016-06-04-backdoor-ctf/ppc_isolve so we solved it pretty much the same way - with simplified xeger: With modifications to: because the server did not handle everything. <REDACTED_FLAG> PL version Zadanie prawie identyczne jak https://github.com/p4-team/ctf/tree/master/2016-06-04-backdoor-ctf/ppc_isolve więc rozwiązaliśmy je tak samo, zmodyfikowanym xegerem: Z modyfikacją dla: Bo serwer nie wszystko dob

```python
ALPHABETS = {'printable': ['a'],
             'letters': ['a'],
             'uppercase': ['A'],
             'lowercase': ['a'],
             'digits': ['1'],
             'punctuation': [','],
             'nondigits': ['a'],
             'nonletters': ['1'],
             'whitespace': [' '],
             'nonwhitespace': ['a'],
             'normal': ['a'],
             'word': ['a'],
             'nonword': ['#'],
             'postalsafe': string.ascii_letters + string.digits + ' .-#/',
             'urlsafe': string.ascii_letters + string.digits + '-._~',
             'domainsafe': string.ascii_letters + string.digits + '-'
             }
```

### analysis: Regexpire (Misc/PPC, 100p) (command 3)

ENG PL Task almost identical to https://github.com/p4-team/ctf/tree/master/2016-06-04-backdoor-ctf/ppc_isolve so we solved it pretty much the same way - with simplified xeger: With modifications to: because the server did not handle everything. <REDACTED_FLAG> PL version Zadanie prawie identyczne jak https://github.com/p4-team/ctf/tree/master/2016-06-04-backdoor-ctf/ppc_isolve więc rozwiązaliśmy je tak samo, zmodyfikowanym xegerem: Z modyfikacją dla: Bo serwer nie wszystko dob

```python
import socket
from rstr import xeger

def recvuntil(s, tails):
    data = ""
    while True:
        for tail in tails:
            if tail in data:
                return data
        data += s.recv(1)

def main():
    url = "misc.chal.csaw.io"
    port = 8001
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect((url, port))
    task1 = recvuntil(s, "\n")
    print(task1)
    while True:
        task2 = recvuntil(s, "\n")
        print(task2)
        to_solve = task2[:-1]
        if len(to_solve) != 0:
            print("to solve = '%s'" % to_solve)
            solution = xeger(to_solve)
            print("solution  = %s" % solution)
            s.sendall(solution + "\n")
main()
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-09-16-csaw/regexpire/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-09-16-csaw/regexpire/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
