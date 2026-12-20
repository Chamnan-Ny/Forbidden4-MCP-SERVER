# Pretty Ridiculous

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-864A65E3537B5629`
> Repository: apoirrier/CTFs-writeups
> Original path: AUCTF2020/Cryptography/PrettyRidiculous.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/AUCTF2020/Cryptography/PrettyRidiculous.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** AUCTF 2020
**Difficulty:** 

## Description

Eve discovered that a piece of paper had been shoved into her pocket.. what could it be? The message she found can be downloaded at the following link: (n,e) = (627585038806247, 65537) https://drive.google.com/file/d/17z7C5i_TOx_838QNPbZvNCKW4DcPCaEF/view?usp=sharing The file on the drive is the following:

## Concept

Reproduce the documented solution for Pretty Ridiculous and recover the flag.

## Objective

Reproduce the documented solution for Pretty Ridiculous and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Solution

## Tools

python, file

## Phases

### exploitation: Solution

(n,e) looks like an RSA public key. However n is very small and should be super easy to factorize. So let's factorize it, find the private key d, and decrypt the message. Flag:

```python
n = 627585038806247

for p in range(3,n,2):
    if n % p == 0:
        break
q = n // p
print(p, q)
# p = 13458281
# q = 46631887

def egcd(a, b):
    if a == 0:
        return (b, 0, 1)
    else:
        g, y, x = egcd(b % a, a)
        return (g, x - (b // a) * y, y)

def modinv(a, m):
    g, x, y = egcd(a, m)
    if g != 1:
        raise Exception('modular inverse does not exist')
    else:
        return x % m

e = 65537
d = modinv(e, (p-1)*(q-1))
print(d)

# d = 119987789848673

cipher = [145213650433152, 4562349440334, 24272724667960, 598242834066721, 89584939111364, 426756492371444, 511701778613016, 551732685650248, 296367799892003, 63113462897284, 198510931603899, 321201931522255, 401044612595398, 542697603423052, 213898535689643, 275839755798105, 185841409622217, 551732685650248, 121188708737752, 401044612595398, 512808963720303, 275839755798105, 198510931603899, 275839755798105, 401044612595398, 174484844253615, 551732685650248, 174486913717420, 575163265381617, 213898535689643, 401044612595398, 49103824223436, 551732685650248, 401044612595398, 598242834066721, 202722428784490, 306606077829794, 53801100921263, 401044612595398, 184805755675232, 405971446461049, 296367799892003, 275839755798105, 275839755798105, 401044612595398, 358054299396778, 4562349440334, 320837325468842, 401044612595398, 202722428784490, 551732685650248, 321201931522255, 228350651363859]

def pow(a, x, n):
    if x == 0:
        return 1
    if x == 1:
        return a%n
    s = pow(a,x//2,n)
    s *= s
    if x%2 == 1:
        s *= a
    return s%n

plaintext = [pow(a, d, n) for a in cipher]
print("".join([chr(c) for c in plaintext]))
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `AUCTF2020/Cryptography/PrettyRidiculous.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/AUCTF2020/Cryptography/PrettyRidiculous.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
