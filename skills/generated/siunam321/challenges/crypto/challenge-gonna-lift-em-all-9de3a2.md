---
id: challenge-gonna-lift-em-all-9de3a2
name: Gonna-Lift-Em-All
description: Quick, there's a new custom Pokemon in the bush called "The Custom Pokemon". Can you find out what its weakness is and capture it? Difficulty: Easy Overall difficulty for me: Very hard In this challenge, we can download a file:
category: crypto
triggers: [gonna-lift-em-all, general, unknown]
tools: [python, file, pycryptodome]
artifacts: [.zip, .txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-cd475a2092cb
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [gmpy2]
---
# Gonna-Lift-Em-All

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-cd475a2092cb.json` (`TECH-942290685024CAFD`)
**Source validation:** `imported`

## When to use

- Gonna-Lift-Em-All
- general
- Unknown

## Steps

### 1. Background

Quick, there's a new custom Pokemon in the bush called "The Custom Pokemon". Can you find out what its weakness is and capture it? Difficulty: Easy Overall difficulty for me: Very hard In this challenge, we can download a file: Documented artifact: ┌──(root🌸siunam)-[~/ctf/HackTheBoo/Crypto/Gonna-Lift-Em-All] └─# unzip crypto_gonna-lift-em-all.zip Archive: crypto_gonna-lift-em-all.zip creating: gonna-lift-em-all/ inflating: gonna-lift-em-all/chall.py inflating: gonna-lift-em-all/data.txt ┌──(root🌸siunam)-[~/…/HackTheBoo/Crypto/Gonna-Lift-Em-All/gonna-lift-em-all] └─# file * chall.py: Python script, ASCII text executable, with CRLF line terminators data.txt: ASCII text, with very long lines (633), with CRLF line terminators

### 2. Find the flag

chall.py: data.txt: Oh boi, looks like we have to do some math. Let's break down the chall.py first! In the main() function, pubkey and privkey is assigned by function gen_params(): Function gen_params() p = Random 1024 bit prime number g = Random integer between 2 to p - 2 x = Random integer between 2 to p - 2 h = g x %(modulo) p After running this function, we'll get the value of pubkey and privkey After running the function gen_params(), c1 and c2 will be assigned by function encrypt(pubkey),

```python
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

**Expected:** ┌──(root🌸siunam)-[~/…/HackTheBoo/Crypto/Gonna-Lift-Em-All/gonna-lift-em-all] └─# mv data.txt data.txt.bak

### 3. Find the flag (command 2)

chall.py: data.txt: Oh boi, looks like we have to do some math. Let's break down the chall.py first! In the main() function, pubkey and privkey is assigned by function gen_params(): Function gen_params() p = Random 1024 bit prime number g = Random integer between 2 to p - 2 x = Random integer between 2 to p - 2 h = g x %(modulo) p After running this function, we'll get the value of pubkey and privkey After running the function gen_params(), c1 and c2 will be assigned by function encrypt(pubkey), Documented artifact: p = 163096280281091423983210248406915712517889481034858950909290409636473708049935881617682030048346215988640991054059665720267702269812372029514413149200077540372286640767440712609200928109053348791072129620291461211782445376287196340880230151621619967077864403170491990385250500736122995129377670743204192511487 g = 9001386741503381554678886568313878734098111477979502704984910673516306553023811255892543395066925788277371924554032812277448531813223338023265937818929445493441

**Expected:** ┌──(root🌸siunam)-[~/…/HackTheBoo/Crypto/Gonna-Lift-Em-All/gonna-lift-em-all] └─# mv data.txt data.txt.bak

### 4. Find the flag (command 3)

chall.py: data.txt: Oh boi, looks like we have to do some math. Let's break down the chall.py first! In the main() function, pubkey and privkey is assigned by function gen_params(): Function gen_params() p = Random 1024 bit prime number g = Random integer between 2 to p - 2 x = Random integer between 2 to p - 2 h = g x %(modulo) p After running this function, we'll get the value of pubkey and privkey After running the function gen_params(), c1 and c2 will be assigned by function encrypt(pubkey), Documented artifact: p = 163096280281091423983210248406915712517889481034858950909290409636473708049935881617682030048346215988640991054059665720267702269812372029514413149200077540372286640767440712609200928109053348791072129620291461211782445376287196340880230151621619967077864403170491990385250500736122995129377670743204192511487 g = 9001386741503381554678886568313878734098111477979502704984910673516306553023811255892543395066925788277371924554032812277448531813223338023265937818929445493441

**Expected:** ┌──(root🌸siunam)-[~/…/HackTheBoo/Crypto/Gonna-Lift-Em-All/gonna-lift-em-all] └─# mv data.txt data.txt.bak

## Placeholders to review

`REDACTED_FLAG`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
