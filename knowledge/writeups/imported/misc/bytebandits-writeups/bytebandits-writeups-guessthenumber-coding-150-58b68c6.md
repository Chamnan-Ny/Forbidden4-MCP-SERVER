# GuessTheNumber (coding-150)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BADA9A33D5923329`
> Repository: ByteBandits/writeups
> Original path: hack.lu-ctf-2015/coding/GuessTheNumber/sudhackar/README.md
> Source: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/hack.lu-ctf-2015/coding/GuessTheNumber/sudhackar/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** Hack.lu CTF 2015
**Difficulty:** 

## Description

Public hack.lu ctf 2015 write-up for GuessTheNumber (coding-150).

## Concept

Reproduce the documented solution for GuessTheNumber (coding-150) and recover the flag.

## Objective

Reproduce the documented solution for GuessTheNumber (coding-150) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 0/2 snippets parsed; none executed.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

netcat, python, pwntools

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
The teacher of your programming class gave you a tiny little task: just write a guess-my-number script that beats his script. He also gave you some hard facts:
he uses some LCG with standard glibc LCG parameters
the LCG is seeded with server time using number format YmdHMS (python strftime syntax)
numbers are from 0 up to (including) 99
numbers should be sent as ascii string
You can find the service on school.fluxfingers.net:1523

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
nc school.fluxfingers.net 1523
Welcome to the awesome guess-my-number game!
It's 22.10.2015 today and we have 13:01:49 on the server right now. Today's goal is easy:
just guess my 100 numbers on the first try within at least 30 seconds from now on.
Ain't difficult, right?
Now, try the first one:
99
Wrong! You lost the game. The right answer would have been '61'. Quitting.
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```c
int main(int argc, char **argv)
{
	rseed = atoi(argv[1]);
	int i;
	for (i = 0; i <100; i++)
		printf("%d ", rand()%100);
 
	return 0;
}
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
from pwn import *
import subprocess
s=remote('school.fluxfingers.net',1523)
a=s.recv(1000,timeout=1)
print a
all=re.search('have .* on',a).group()[5:13].split(':')
seed=20151021000000
seed+=int(all[0])*10000
seed+=int(all[1])*100
seed+=int(all[2])
res=subprocess.check_output(["./lol", str(seed)]).split()[::-1]
print res,"len",len(res)
for i in res:
	print i,
	s.send(str(i))
	a=s.recv(100)	
	print a
```

## Source

- Repository: `ByteBandits/writeups`
- Path: `hack.lu-ctf-2015/coding/GuessTheNumber/sudhackar/README.md`
- Commit: `dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778`
- URL: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/hack.lu-ctf-2015/coding/GuessTheNumber/sudhackar/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
