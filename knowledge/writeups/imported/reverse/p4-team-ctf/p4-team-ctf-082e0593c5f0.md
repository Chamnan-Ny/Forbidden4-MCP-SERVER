# re 5 Frog Fractions 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-50F6D9E1B393A5F8`
> Repository: p4-team/ctf
> Original path: 2016-03-06-bkpctf/re_5_Frog_Fractions_2/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-03-06-bkpctf/re_5_Frog_Fractions_2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** 2016 03 06 Bkpctf
**Difficulty:** 

## Description

Turns out Frog Fractions 2 is not battletoads We're given a 64bit elf file, let's start by disassembling it and describing important points in the program. The program uses a library called libgmp to handle big numbers, it makes the debugging less friendly. After analysing the binary come we come up with a replacement script in python: While searching through the binary we stumble into two big, interesting integers: 62834...(6955 chars) and 50209...(8423 chars). What's interesting about them is that if we run them through our factor_print function we get the 2 messages available: Nope! You need to practice your fractions! Congratulations! Treat yourself to some durians! So we need to find a

## Concept

Turns out Frog Fractions 2 is not battletoads We're given a 64bit elf file, let's start by disassembling it and describing important points in the program. The program uses a library called libgmp to handle big numbers, it makes the debugging less friendly. After analysing the binary come we come up with a replacement script in python: While searching through the binary we stumble into two big, interesting integers: 62834...(6955 chars) and 50209...(8423 chars). What's interesting about them is that if we run them through our factor_print function we get the 2 messages available: Nope! You need to practice your fractions! Congratulations! Treat yourself to some durians! So we need to find a

## Objective

Reproduce the documented solution for re 5 Frog Fractions 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Frog Fractions 2(reversing, 5 points, 65 solves)
- Frog Fractions 2(reversing, 5 points, 65 solves) (command 2)

## Tools

python, file

## Phases

### exploitation: Frog Fractions 2(reversing, 5 points, 65 solves)

Turns out Frog Fractions 2 is not battletoads We're given a 64bit elf file, let's start by disassembling it and describing important points in the program. The program uses a library called libgmp to handle big numbers, it makes the debugging less friendly. After analysing the binary come we come up with a replacement script in python: While searching through the binary we stumble into two big, interesting integers: 62834...(6955 chars) and 50209...(8423 chars). What's interesting about them is

```python
data = [] #scraped data array from binary
primes = [] #init primes somewhere
v11 = 1019
line = "A sample line input" #our input

def factor_print(a1):
	v4 = a1
	for x in range(200):
		c = 0
		while(v4 % primes[x] == 0):
			v4 = v4/primes[x];
			c = c+1
		if(c != 0):
			sys.stdout.write(chr(c))
	print

for i in range(len(line)):
	v11 = v11* pow(primes[i], ord(line[i]))
j =0
while(j < len(data)/2):
	v6 = data[j*2]
	v7 = data[j*2+1]

	v10 = v11*v6
	if(v10 % v7 == 0): 
		v11 = v10/v7
		j = 0
	else:
		j = j+1
factor_print(v11)
```

### exploitation: Frog Fractions 2(reversing, 5 points, 65 solves) (command 2)

Turns out Frog Fractions 2 is not battletoads We're given a 64bit elf file, let's start by disassembling it and describing important points in the program. The program uses a library called libgmp to handle big numbers, it makes the debugging less friendly. After analysing the binary come we come up with a replacement script in python: While searching through the binary we stumble into two big, interesting integers: 62834...(6955 chars) and 50209...(8423 chars). What's interesting about them is

```python
def crack(v11):
	j = 0
	while(j < len(data)/2):
		v7 = data[j*2]
		v6 = data[j*2+1]

		v10 = v11*v6
		if(v10 % v7 == 0): 
			v11 = v10/v7
			j = 0
		else:
			j = j+1
	factor_print(v11)
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-03-06-bkpctf/re_5_Frog_Fractions_2/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-03-06-bkpctf/re_5_Frog_Fractions_2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
