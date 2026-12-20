# Slot Machine Reloaded

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-249694F90072C3E0`
> Repository: Dvd848/CTFs
> Original path: 2021_CheckPoint_CSA/Slot_Machine_Reloaded.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_CheckPoint_CSA/Slot_Machine_Reloaded.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** 2021 CheckPoint CSA
**Difficulty:** 

## Description

Remember the Slot Machine from CSA 2019? Well, this one is a little harder...

## Concept

Remember the Slot Machine from CSA 2019? Well, this one is a little harder...

## Objective

Reproduce the documented solution for Slot Machine Reloaded and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

curl, python, pwntools, dig

## Phases

### exploitation: Solution

This is a follow-up for the slot-machine challenge in CSA 2019. In that challenge, the slot machine leaked us its random seed, allowing us to recreate the list of random number that Python's random library would produce. In this challenge, the creators took care of this problem, by using SystemRandom to generate the seed for random: Now we can't predict the random seed, and therefore can't predict the values received from random. Or can we? When visiting the documentation page of Python's random

```python
seed = random.SystemRandom().getrandbits(64) # Using SystemRandom is slow, use only for seed.
        self.random = random.Random(seed) # This will make sure no one messes with my seeds!
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/checkpoint/Slot_Machine_Reloaded]
└─$ curl http://slot-machine-reloaded.csa-challenge.com/ -I
HTTP/1.1 200 OK
Server: nginx/1.14.0 (Ubuntu)
Date: Sat, 18 Sep 2021 10:27:00 GMT
Content-Type: text/html; charset=utf-8
Content-Length: 3026
Connection: keep-alive
X-Frame-Options: SAMEORIGIN
Vary: Cookie
Set-Cookie: sessionid=4hr4aukcc0bxmv3c98q1xneb73wqrof0; expires=Sat, 02 Oct 2021 10:27:00 GMT; HttpOnly; Max-Age=1209600; Path=/; SameSite=Lax

┌──(user@kali)-[/media/sf_CTFs/checkpoint/Slot_Machine_Reloaded]
└─$ curl "http://slot-machine-reloaded.csa-challenge.com/spin/?coins=1" -H "Cookie: sessionid=4hr4aukcc0bxmv3c98q1xneb73wqrof0"
{"result": "K^U[0P}JA89P}^_;>KNLZTE]T]Z0>> rand_num = ""
>>> for i in range(32):
...     rand_num += get_bits(i)
...
>>> rand_num
'010100111011011110111001000000011001111111010011001010001000001001011001111111111011111100110011110110010100010111010101100011011101001110111010011101111010100011000000110100101110011001100001'
>>> int(rand_num, 2)
2052751215110038155256122112235701712256845575377300678241
...
┌──(user@kali)-[/media/sf_CTFs/checkpoint/Slot_Machine_Reloaded]
└─$ python3

### exploitation: Solution (command 2)

This is a follow-up for the slot-machine challenge in CSA 2019. In that challenge, the slot machine leaked us its random seed, allowing us to recreate the list of random number that Python's random library would produce. In this challenge, the creators took care of this problem, by using SystemRandom to generate the seed for random: Now we can't predict the random seed, and therefore can't predict the values received from random. Or can we? When visiting the documentation page of Python's random

```python
self.slots = [list(PRINTABLE) for i in range(flag_len)]
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/checkpoint/Slot_Machine_Reloaded]
└─$ curl http://slot-machine-reloaded.csa-challenge.com/ -I
HTTP/1.1 200 OK
Server: nginx/1.14.0 (Ubuntu)
Date: Sat, 18 Sep 2021 10:27:00 GMT
Content-Type: text/html; charset=utf-8
Content-Length: 3026
Connection: keep-alive
X-Frame-Options: SAMEORIGIN
Vary: Cookie
Set-Cookie: sessionid=4hr4aukcc0bxmv3c98q1xneb73wqrof0; expires=Sat, 02 Oct 2021 10:27:00 GMT; HttpOnly; Max-Age=1209600; Path=/; SameSite=Lax

┌──(user@kali)-[/media/sf_CTFs/checkpoint/Slot_Machine_Reloaded]
└─$ curl "http://slot-machine-reloaded.csa-challenge.com/spin/?coins=1" -H "Cookie: sessionid=4hr4aukcc0bxmv3c98q1xneb73wqrof0"
{"result": "K^U[0P}JA89P}^_;>KNLZTE]T]Z0>> rand_num = ""
>>> for i in range(32):
...     rand_num += get_bits(i)
...
>>> rand_num
'010100111011011110111001000000011001111111010011001010001000001001011001111111111011111100110011110110010100010111010101100011011101001110111010011101111010100011000000110100101110011001100001'
>>> int(rand_num, 2)
2052751215110038155256122112235701712256845575377300678241
...
┌──(user@kali)-[/media/sf_CTFs/checkpoint/Slot_Machine_Reloaded]
└─$ python3

### exploitation: Solution (command 3)

This is a follow-up for the slot-machine challenge in CSA 2019. In that challenge, the slot machine leaked us its random seed, allowing us to recreate the list of random number that Python's random library would produce. In this challenge, the creators took care of this problem, by using SystemRandom to generate the seed for random: Now we can't predict the random seed, and therefore can't predict the values received from random. Or can we? When visiting the documentation page of Python's random

```python
# My cat wrote this function
    def choice(self):
        rand_num = format(self.random._randbelow((1 << (flag_len*len(f'{len(PRINTABLE) - 1:b}'))) - 1),
            '#0%db' % (len(self.slots)*int(math.log(len(PRINTABLE), 2)) + 2))[2:]
        result = ""
        j = 0
        for i in range(0,len(rand_num),len(f'{len(PRINTABLE) - 1:b}')):
            result += self.slots[j][int(rand_num[i:i+len(f'{len(PRINTABLE) - 1:b}')],2)]
            j += 1
        return result
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/checkpoint/Slot_Machine_Reloaded]
└─$ curl http://slot-machine-reloaded.csa-challenge.com/ -I
HTTP/1.1 200 OK
Server: nginx/1.14.0 (Ubuntu)
Date: Sat, 18 Sep 2021 10:27:00 GMT
Content-Type: text/html; charset=utf-8
Content-Length: 3026
Connection: keep-alive
X-Frame-Options: SAMEORIGIN
Vary: Cookie
Set-Cookie: sessionid=4hr4aukcc0bxmv3c98q1xneb73wqrof0; expires=Sat, 02 Oct 2021 10:27:00 GMT; HttpOnly; Max-Age=1209600; Path=/; SameSite=Lax

┌──(user@kali)-[/media/sf_CTFs/checkpoint/Slot_Machine_Reloaded]
└─$ curl "http://slot-machine-reloaded.csa-challenge.com/spin/?coins=1" -H "Cookie: sessionid=4hr4aukcc0bxmv3c98q1xneb73wqrof0"
{"result": "K^U[0P}JA89P}^_;>KNLZTE]T]Z0>> rand_num = ""
>>> for i in range(32):
...     rand_num += get_bits(i)
...
>>> rand_num
'010100111011011110111001000000011001111111010011001010001000001001011001111111111011111100110011110110010100010111010101100011011101001110111010011101111010100011000000110100101110011001100001'
>>> int(rand_num, 2)
2052751215110038155256122112235701712256845575377300678241
...
┌──(user@kali)-[/media/sf_CTFs/checkpoint/Slot_Machine_Reloaded]
└─$ python3

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_CheckPoint_CSA/Slot_Machine_Reloaded.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_CheckPoint_CSA/Slot_Machine_Reloaded.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
