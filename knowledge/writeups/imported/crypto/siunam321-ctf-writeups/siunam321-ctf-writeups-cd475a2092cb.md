# Gonna-Lift-Em-All

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-942290685024CAFD`
> Repository: siunam321/CTF-Writeups
> Original path: HackTheBoo/Crypto/Gonna-Lift-Em-All/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HackTheBoo/Crypto/Gonna-Lift-Em-All/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Quick, there's a new custom Pokemon in the bush called "The Custom Pokemon". Can you find out what its weakness is and capture it? Difficulty: Easy Overall difficulty for me: Very hard In this challenge, we can download a file:

## Concept

Quick, there's a new custom Pokemon in the bush called "The Custom Pokemon". Can you find out what its weakness is and capture it? Difficulty: Easy Overall difficulty for me: Very hard In this challenge, we can download a file:

## Objective

Reproduce the documented solution for Gonna-Lift-Em-All and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Background
- Find the flag
- Find the flag (command 2)
- Find the flag (command 3)

## Tools

python, file, gmpy2, pycryptodome

## Phases

### analysis: Background

Quick, there's a new custom Pokemon in the bush called "The Custom Pokemon". Can you find out what its weakness is and capture it? Difficulty: Easy Overall difficulty for me: Very hard In this challenge, we can download a file:

Documented artifact:
┌──(root🌸siunam)-[~/ctf/HackTheBoo/Crypto/Gonna-Lift-Em-All]
└─# unzip crypto_gonna-lift-em-all.zip 
Archive:  crypto_gonna-lift-em-all.zip
   creating: gonna-lift-em-all/
  inflating: gonna-lift-em-all/chall.py  
  inflating: gonna-lift-em-all/data.txt

┌──(root🌸siunam)-[~/…/HackTheBoo/Crypto/Gonna-Lift-Em-All/gonna-lift-em-all]
└─# file *                                                    
chall.py: Python script, ASCII text executable, with CRLF line terminators
data.txt: ASCII text, with very long lines (633), with CRLF line terminators

### flag_recovery: Find the flag

chall.py: data.txt: Oh boi, looks like we have to do some math. Let's break down the chall.py first! In the main() function, pubkey and privkey is assigned by function gen_params(): Function gen_params() p = Random 1024 bit prime number g = Random integer between 2 to p - 2 x = Random integer between 2 to p - 2 h = g x %(modulo) p After running this function, we'll get the value of pubkey and privkey After running the function gen_params(), c1 and c2 will be assigned by function encrypt(pubkey),

```py
from Crypto.Util.number import bytes_to_long, getPrime
import random

FLAG = b'<REDACTED_FLAG>'

def gen_params():
  p = getPrime(1024)
  g = random.randint(2, p-2)
  x = random.randint(2, p-2)
  h = pow(g, x, p)
  return (p, g, h), x

def encrypt(pubkey):
  p, g, h = pubkey
  m = bytes_to_long(FLAG)
  y = random.randint(2, p-2)
  s = pow(h, y, p)
  return (g * y % p, m * s % p)

def main():
  pubkey, privkey = gen_params()
  c1, c2 = encrypt(pubkey)

  with open('data.txt', 'w') as f:
    f.write(f'p = {pubkey[0]}\ng = {pubkey[1]}\nh = {pubkey[2]}\n(c1, c2) = ({c1}, {c2})\n')

if __name__ == "__main__":
  main()
```

**Expected:** ┌──(root🌸siunam)-[~/…/HackTheBoo/Crypto/Gonna-Lift-Em-All/gonna-lift-em-all]
└─# mv data.txt data.txt.bak

### flag_recovery: Find the flag (command 2)

chall.py: data.txt: Oh boi, looks like we have to do some math. Let's break down the chall.py first! In the main() function, pubkey and privkey is assigned by function gen_params(): Function gen_params() p = Random 1024 bit prime number g = Random integer between 2 to p - 2 x = Random integer between 2 to p - 2 h = g x %(modulo) p After running this function, we'll get the value of pubkey and privkey After running the function gen_params(), c1 and c2 will be assigned by function encrypt(pubkey),

Documented artifact:
p = 163096280281091423983210248406915712517889481034858950909290409636473708049935881617682030048346215988640991054059665720267702269812372029514413149200077540372286640767440712609200928109053348791072129620291461211782445376287196340880230151621619967077864403170491990385250500736122995129377670743204192511487
g = 90013867415033815546788865683138787340981114779795027049849106735163065530238112558925433950669257882773719245540328122774485318132233380232659378189294454934415433502907419484904868579770055146403383222584313613545633012035801235443658074554570316320175379613006002500159040573384221472749392328180810282909
h = 36126929766421201592898598390796462047092189488294899467611358820068759559145016809953567417997852926385712060056759236355651329519671229503584054092862591820977252929713375230785797177168714290835111838057125364932429350418633983021165325131930984126892231131770259051468531005183584452954169653119524751729
(c1, c2) = (1598884010674735051582289

**Expected:** ┌──(root🌸siunam)-[~/…/HackTheBoo/Crypto/Gonna-Lift-Em-All/gonna-lift-em-all]
└─# mv data.txt data.txt.bak

### flag_recovery: Find the flag (command 3)

chall.py: data.txt: Oh boi, looks like we have to do some math. Let's break down the chall.py first! In the main() function, pubkey and privkey is assigned by function gen_params(): Function gen_params() p = Random 1024 bit prime number g = Random integer between 2 to p - 2 x = Random integer between 2 to p - 2 h = g x %(modulo) p After running this function, we'll get the value of pubkey and privkey After running the function gen_params(), c1 and c2 will be assigned by function encrypt(pubkey),

Documented artifact:
p = 163096280281091423983210248406915712517889481034858950909290409636473708049935881617682030048346215988640991054059665720267702269812372029514413149200077540372286640767440712609200928109053348791072129620291461211782445376287196340880230151621619967077864403170491990385250500736122995129377670743204192511487

g = 90013867415033815546788865683138787340981114779795027049849106735163065530238112558925433950669257882773719245540328122774485318132233380232659378189294454934415433502907419484904868579770055146403383222584313613545633012035801235443658074554570316320175379613006002500159040573384221472749392328180810282909

h = 36126929766421201592898598390796462047092189488294899467611358820068759559145016809953567417997852926385712060056759236355651329519671229503584054092862591820977252929713375230785797177168714290835111838057125364932429350418633983021165325131930984126892231131770259051468531005183584452954169653119524751729

**Expected:** ┌──(root🌸siunam)-[~/…/HackTheBoo/Crypto/Gonna-Lift-Em-All/gonna-lift-em-all]
└─# mv data.txt data.txt.bak

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `HackTheBoo/Crypto/Gonna-Lift-Em-All/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HackTheBoo/Crypto/Gonna-Lift-Em-All/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
