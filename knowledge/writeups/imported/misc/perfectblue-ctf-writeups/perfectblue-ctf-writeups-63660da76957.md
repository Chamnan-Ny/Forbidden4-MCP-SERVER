# misc04

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E2A89FE2867817DD`
> Repository: perfectblue/ctf-writeups
> Original path: 2018/whitehat-grandprix-2018/misc04.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/whitehat-grandprix-2018/misc04.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2018
**Difficulty:** 

## Description

Public 2018 write-up for misc04.

## Concept

Reproduce the documented solution for misc04 and recover the flag.

## Objective

Reproduce the documented solution for misc04 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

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

```bash
nc misc04.grandprix.whitehatvn.com 1337
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** Hint: After get the message "It's a friendly point", you should send the friendly point value.

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
Wellcom to Friendly face challenge
According to experts, the formula for measuring the friendliness of a face is
    (lip point**nose point)**(eyes point**forehead point) mod Face_index
                              Now play!
------------------------------Stage 1--------------------------------------
Face_index: 1910376
Face           Lip point      Nose point     Eyes point     Forehead point 
:-)            472171579      245526306      778201813      669801574      
(';')          679338970      834668040      858879714      34000936       
(=^..^=)       599084933      840017205      898884656      495207986      
:)             478798910      64786568       651228607      757494369      
:-]            645498364      774918305      852709356      318865727      
:]             332549593      601642896      736060684      545686999      
:-3            699244084      9518068        822665489      234986331      
:3             587684706      12120137       811817503      16056778       
:->            775944299      112438703      731894073      481745766      
:>             68279904       632469479      854249392      196630690      
:-*            645935839      37053271

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
def totient(n) :          # n - unsigned int
    result = 1
    p = 2                 #prime numbers - 'iterator'
    while p**2 <= n :
        if(n%p == 0) :    # * (p-1)
            result *= (p-1)
            n /= p
        while(n%p == 0) : # * p^(k-1)
            result *=  p
            n /= p
        p += 1
    if n != 1 :
        result *= (n-1)
    return result         # in O(sqrt(n))
def modpow(p, z, b, c, m) : # (p^z)^(b^c) mod m
    cp = 0
    while m % p == 0 :
        cp += 1
        m /= p              # m = m' now
    t = totient(m)
    exponent = ((pow(b,c,t)*z)%t + t - (cp%t))%t
                            # exponent = z*(b^c)-cp mod t
    return pow(p, cp)*pow(p, exponent, m)

from pwn import *

r = remote('misc04.grandprix.whitehatvn.com', 1337)

def solveStage():
	print(r.recvuntil('Face_index: '))
	faceIndex = int(r.recvline())
	r.recvline() # Key

	data = r.recvuntil('So, what is the most friendly face?')
	split = [tuple(x.split()) for x in data.split('\n')[:-1]]

	def func(lipPoint, nosePoint, eyesPoint, foreheadPoint, faceIndex):
		return modpow(lipPoint, nosePoint, eyesPoint, foreheadPoint, faceIndex)

	results = {face: func(int(a), int(b), int(c), int(d), int(faceIndex)) for face, a, b, c, d in split}

	best = max(results, key=results.get)
	r.sendline(best)
	sleep(0.1)
	r.sendline(str(results[best]))

solveStage()
solveStage()
solveStage()
solveStage()
solveStage()
r.interactive()

r.close()
```

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2018/whitehat-grandprix-2018/misc04.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/whitehat-grandprix-2018/misc04.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
