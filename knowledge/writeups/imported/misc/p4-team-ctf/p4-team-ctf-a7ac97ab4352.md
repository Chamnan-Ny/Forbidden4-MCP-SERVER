# ppc isolve

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BC308638A3D7DC03`
> Repository: p4-team/ctf
> Original path: 2016-06-04-backdoor-ctf/ppc_isolve/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-06-04-backdoor-ctf/ppc_isolve/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** 2016 06 04 Backdoor CTF
**Difficulty:** 

## Description

ENG PL The task was pretty obvious: the server provides us with a regular expression and we need to supply a string which can be matched by this regex. Since we're lazy we checked if someone has not done this already, and of course they did: https://bitbucket.org/leapfrogdevelopment/rstr/ So we simply write a short parser for the communication with server, and use xeger to get answers. We had to modify the xeger code a bit because it was generating \n in place of whitespace placeholders and the server was not handling this well, so we forced the library to use \t always for \s. There was also some issue with non-alphanumeric characters so we also forced those to a single chosen character. Re

## Concept

ENG PL The task was pretty obvious: the server provides us with a regular expression and we need to supply a string which can be matched by this regex. Since we're lazy we checked if someone has not done this already, and of course they did: https://bitbucket.org/leapfrogdevelopment/rstr/ So we simply write a short parser for the communication with server, and use xeger to get answers. We had to modify the xeger code a bit because it was generating \n in place of whitespace placeholders and the server was not handling this well, so we forced the library to use \t always for \s. There was also some issue with non-alphanumeric characters so we also forced those to a single chosen character. Re

## Objective

Reproduce the documented solution for ppc isolve and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- ISolve (PPC)
- ISolve (PPC) (command 2)
- ISolve (PPC) (command 3)

## Tools

python

## Phases

### exploitation: ISolve (PPC)

ENG PL The task was pretty obvious: the server provides us with a regular expression and we need to supply a string which can be matched by this regex. Since we're lazy we checked if someone has not done this already, and of course they did: https://bitbucket.org/leapfrogdevelopment/rstr/ So we simply write a short parser for the communication with server, and use xeger to get answers. We had to modify the xeger code a bit because it was generating \n in place of whitespace placeholders and the

```python
import rstr
import socket
import re
from time import sleep

def recvuntil(s, pattern, tryouts):
    data = ""
    for i in range(tryouts):
        sleep(1)
        data += s.recv(9999)
        if pattern in data:
            return data
    return data

def main():
    url = "hack.bckdr.in"
    port = 7070
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect((url, port))
    while True:
        task = recvuntil(s, "Pass your solution:", 10)
        print(task)
        to_solve = re.findall("Your regex:\s+(.*)\s+Pass your solution", task)
        if len(to_solve) == 0:
            print(task)
        else:
            print("to solve = '%s'" % to_solve[0])
            solution = rstr.xeger(to_solve[0])
            print("solution  = %s" % solution)
            s.sendall(solution + "\n")

main()
```

### exploitation: ISolve (PPC) (command 2)

ENG PL The task was pretty obvious: the server provides us with a regular expression and we need to supply a string which can be matched by this regex. Since we're lazy we checked if someone has not done this already, and of course they did: https://bitbucket.org/leapfrogdevelopment/rstr/ So we simply write a short parser for the communication with server, and use xeger to get answers. We had to modify the xeger code a bit because it was generating \n in place of whitespace placeholders and the

Documented artifact:
Passed regex! Way to go.
################################
#######     ROUND 47        #####
################################

Your regex:
ab*

Pass your solution:

to solve = 'ab*'
solution  = ab
Passed regex! Way to go.
Congratulations, you can now say ISOLVE
<REDACTED_FLAG>

### exploitation: ISolve (PPC) (command 3)

ENG PL The task was pretty obvious: the server provides us with a regular expression and we need to supply a string which can be matched by this regex. Since we're lazy we checked if someone has not done this already, and of course they did: https://bitbucket.org/leapfrogdevelopment/rstr/ So we simply write a short parser for the communication with server, and use xeger to get answers. We had to modify the xeger code a bit because it was generating \n in place of whitespace placeholders and the

```python
import rstr
import socket
import re
from time import sleep

def recvuntil(s, pattern, tryouts):
    data = ""
    for i in range(tryouts):
        sleep(1)
        data += s.recv(9999)
        if pattern in data:
            return data
    return data

def main():
    url = "hack.bckdr.in"
    port = 7070
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect((url, port))
    while True:
        task = recvuntil(s, "Pass your solution:", 10)
        print(task)
        to_solve = re.findall("Your regex:\s+(.*)\s+Pass your solution", task)
        if len(to_solve) == 0:
            print(task)
        else:
            print("to solve = '%s'" % to_solve[0])
            solution = rstr.xeger(to_solve[0])
            print("solution  = %s" % solution)
            s.sendall(solution + "\n")

main()
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-06-04-backdoor-ctf/ppc_isolve/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-06-04-backdoor-ctf/ppc_isolve/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
