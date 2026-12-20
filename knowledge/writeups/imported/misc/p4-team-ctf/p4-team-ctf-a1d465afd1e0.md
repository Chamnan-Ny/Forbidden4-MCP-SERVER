# Misc 04 (misc, 140p, 36 solved)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7D7D3E62C6C54B92`
> Repository: p4-team/ctf
> Original path: 2018-08-18-whitehat/misc04_faces/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-08-18-whitehat/misc04_faces/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2018 08 18 Whitehat
**Difficulty:** 

## Description

Public 2018 08 18 whitehat write-up for Misc 04 (misc, 140p, 36 solved).

## Concept

Public 2018 08 18 whitehat write-up for Misc 04 (misc, 140p, 36 solved).

## Objective

Reproduce the documented solution for Misc 04 (misc, 140p, 36 solved) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

netcat, python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
Wellcom to Friendly face challenge
According to experts, the formula for measuring the friendliness of a face is
    (lip point**nose point)**(eyes point**forehead point) mod Face_index
                              Now play!
------------------------------Stage 1--------------------------------------
Face_index: 9928546
Face           Lip point      Nose point     Eyes point     Forehead point 
:-)            568824892      457742011      941012180      253144504      
(';')          23952035       628931911      972045092      777026341      
(=^..^=)       686029537      64319452       611190375      112129192      
:)             617374078      81959857       20649197       24703650       
:-]            280039606      627778866      988980689      684158291      
:]             60783119       594342583      347303300      539141757      
:-3            321261378      928676123      34262697       822086619      
:3             321223152      802095261      306245331      746806683      
:->            267149366      274650373      453784293      155962876      
:>             147037766      878265535      332179064      544535138      
:-*            282364953      414082899

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
(lip point**nose point) = a
(eyes point**forehead point) = b
Face_index = n

(lip point**nose point)**(eyes point**forehead point) mod Face_index = a**b mod n
a**b mod n = (a mod n)**b mod n
a**b mod n = a**(b mod phi(n)) mod n

a**b mod n = (a mod n)**(b mod phi(n)) mod n = pow(a%n, b%phi(n), n)
a**b mod n = pow(pow(lip point, nose point, Face_index), pow(eyes point, forehead point, phi(Face_index)), mod Face_index)`

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
import re

from crypto_commons.generic import factor
from crypto_commons.netcat.netcat_commons import nc, receive_until_match, send
from crypto_commons.rsa.rsa_commons import get_fi_repeated_prime

def main():
    s = nc("misc04.grandprix.whitehatvn.com", 1337)
    while True:
        data = receive_until_match(s, "So, what is the most friendly face\?", 5.0)
        print(data)
        modulus = int(re.findall("Face_index: (\d+)", data)[0])
        primes = factor(modulus)[0]
        phi = 1
        for prime in set(primes):
            k = primes.count(prime)
            phi *= get_fi_repeated_prime(prime, k)
        max = (0, "")
        for dataset in re.findall("(.*?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)", data):
            face, lip, nose, eye, fore = dataset
            a = pow(int(lip), int(nose), modulus)
            b = pow(int(eye), int(fore), phi)
            result = pow(a, b, modulus)
            if result > max[0]:
                max = (result, face)
        print("sending", max)
        send(s, max[1])
        send(s, str(max[0]))
    pass

main()
```

## Source

- Repository: `p4-team/ctf`
- Path: `2018-08-18-whitehat/misc04_faces/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-08-18-whitehat/misc04_faces/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
