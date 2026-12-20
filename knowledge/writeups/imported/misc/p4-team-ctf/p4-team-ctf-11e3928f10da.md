# ppc 50

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-77CB8F32795D8878`
> Repository: p4-team/ctf
> Original path: 2016-02-20-internetwache/ppc_50/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-02-20-internetwache/ppc_50/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** 2016 02 20 Internetwache
**Difficulty:** 

## Description

Description: People either love or hate math. Do you love it? Prove it! You just need to solve a bunch of equations without a mistake. ENG PL Server sends input in format: Hi, I heard that you're good in math. Prove it! Level 1.: x - 18 = -12 And we are supposed to send the solution to the equation. So for the example above we parse - as operation, 18 as operand and -12 as result, and thus the solution is -12 + 18. We automate is wih a simple script that parses operation, operand and result and then applies corresponding operation (eg. + for -). After 100 examples we get a flag: <REDACTED_FLAG> PL version Serwer dostarcza dane w formacie: Hi, I heard that you're good in math. Prove it! Leve

## Concept

Description: People either love or hate math. Do you love it? Prove it! You just need to solve a bunch of equations without a mistake. ENG PL Server sends input in format: Hi, I heard that you're good in math. Prove it! Level 1.: x - 18 = -12 And we are supposed to send the solution to the equation. So for the example above we parse - as operation, 18 as operand and -12 as result, and thus the solution is -12 + 18. We automate is wih a simple script that parses operation, operand and result and then applies corresponding operation (eg. + for -). After 100 examples we get a flag: <REDACTED_FLAG> PL version Serwer dostarcza dane w formacie: Hi, I heard that you're good in math. Prove it! Leve

## Objective

Reproduce the documented solution for ppc 50 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- A numbers game (PPC, 50p)
- A numbers game (PPC, 50p) (command 2)

## Tools

python

## Phases

### analysis: A numbers game (PPC, 50p)

Description: People either love or hate math. Do you love it? Prove it! You just need to solve a bunch of equations without a mistake. ENG PL Server sends input in format: Hi, I heard that you're good in math. Prove it! Level 1.: x - 18 = -12 And we are supposed to send the solution to the equation. So for the example above we parse - as operation, 18 as operand and -12 as result, and thus the solution is -12 + 18. We automate is wih a simple script that parses operation, operand and result and

```python
import re
import socket
from time import sleep

def main():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect(("{target_ip}", 11027))
    regex = "Level \d+\.: x (.) (\d+) = (.+)"
    initial_data = str(s.recv(4096))
    print(initial_data)
    while True:
        sleep(1)
        task = str(s.recv(4096))
        m = re.search(regex, task)
        print(task)
        operation = m.group(1)
        operand = int(m.group(2))
        result = int(m.group(3))
        x = result
        if operation == "+":
            x = result - operand
        elif operation == "-":
            x = result + operand
        elif operation == "*":
            x = result / operand
        elif operation == "/":
            x = result * operand
        s.sendall(str(x) + "\n")
    pass

main()
```

### analysis: A numbers game (PPC, 50p) (command 2)

Description: People either love or hate math. Do you love it? Prove it! You just need to solve a bunch of equations without a mistake. ENG PL Server sends input in format: Hi, I heard that you're good in math. Prove it! Level 1.: x - 18 = -12 And we are supposed to send the solution to the equation. So for the example above we parse - as operation, 18 as operand and -12 as result, and thus the solution is -12 + 18. We automate is wih a simple script that parses operation, operand and result and

```python
import re
import socket
from time import sleep

def main():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect(("{target_ip}", 11027))
    regex = "Level \d+\.: x (.) (\d+) = (.+)"
    initial_data = str(s.recv(4096))
    print(initial_data)
    while True:
        sleep(1)
        task = str(s.recv(4096))
        m = re.search(regex, task)
        print(task)
        operation = m.group(1)
        operand = int(m.group(2))
        result = int(m.group(3))
        x = result
        if operation == "+":
            x = result - operand
        elif operation == "-":
            x = result + operand
        elif operation == "*":
            x = result / operand
        elif operation == "/":
            x = result * operand
        s.sendall(str(x) + "\n")
    pass

main()
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-02-20-internetwache/ppc_50/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-02-20-internetwache/ppc_50/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
