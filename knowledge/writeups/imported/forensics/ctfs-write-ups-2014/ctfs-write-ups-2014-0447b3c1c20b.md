# Plaid CTF 2014: rsa

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-07F4297F312AADCC`
> Repository: ctfs/write-ups-2014
> Original path: plaid-ctf-2014/rsa/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/plaid-ctf-2014/rsa/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Plaid CTF 2014
**Difficulty:** 

## Description

_This write-up is made by Steven of the HacknamStyle CTF team._ After some Googling, a tool can be found to recover corrupted RSA private keys, linked to the paper _Reconstructing RSA Private Keys from Random Key Bits_ by Nadia Heninger and Hovav Shacham. The rsabits tool takes a corrupted private and public key as input, and then recovers the missing bits. To distinguish actual vs. missing bits, rsabits uses a ‘mask’ where an ‘on’ bit means ‘known’ and an ‘off’ bit means ‘unknown’. Since this is an academic prototype, the code needs some patching to actually output the recovered private key. The input file for rsabits consists of two parts: the public key information and the private key inf

## Concept

_This write-up is made by Steven of the HacknamStyle CTF team._ After some Googling, a tool can be found to recover corrupted RSA private keys, linked to the paper _Reconstructing RSA Private Keys from Random Key Bits_ by Nadia Heninger and Hovav Shacham. The rsabits tool takes a corrupted private and public key as input, and then recovers the missing bits. To distinguish actual vs. missing bits, rsabits uses a ‘mask’ where an ‘on’ bit means ‘known’ and an ‘off’ bit means ‘unknown’. Since this is an academic prototype, the code needs some patching to actually output the recovered private key. The input file for rsabits consists of two parts: the public key information and the private key inf

## Objective

Reproduce the documented solution for Plaid CTF 2014: rsa and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

file, openssl

## Phases

### analysis: Write-up

_This write-up is made by Steven of the HacknamStyle CTF team._ After some Googling, a tool can be found to recover corrupted RSA private keys, linked to the paper _Reconstructing RSA Private Keys from Random Key Bits_ by Nadia Heninger and Hovav Shacham. The rsabits tool takes a corrupted private and public key as input, and then recovers the missing bits. To distinguish actual vs. missing bits, rsabits uses a ‘mask’ where an ‘on’ bit means ‘known’ and an ‘off’ bit means ‘unknown’. Since this i

```bash
cat public.pub | grep -v -- ----- | tr -d '\n' | base64 -d | openssl asn1parse -inform DER -i -strparse 18
0:d=0  hl=3 l= 137 cons: SEQUENCE
3:d=1  hl=3 l= 129 prim:  INTEGER           :DBFABDB1495D3276E7626B84796E9FC20FA13C1744F10C8C3F3E3C2C6040C2E7F313DFA3D1FE10D1AE577CFEAB7452AA53102EEF7BE0099C022560E57A5C30D50940642D1B097DD2109AE02F2DCFF8198CD5A395FCAC4266107848B9DD63C387D2538E50415343042033EA09C084155E652B0F062340D5D4717A402A9D806A6B
135:d=1  hl=2 l=   3 prim:  INTEGER           :010001
```

**Expected:** 12643740637395110652894262209502063899047520218436247735878188180335985789877601396069401620713231058940443043891453952791936466967524033214476598572706213
12217494205780318874865198006759446969679921137474855298485716817925925911890415286181103665676748660959871257808447814451048738105000263500773868071134927

### analysis: Write-up (command 2)

_This write-up is made by Steven of the HacknamStyle CTF team._ After some Googling, a tool can be found to recover corrupted RSA private keys, linked to the paper _Reconstructing RSA Private Keys from Random Key Bits_ by Nadia Heninger and Hovav Shacham. The rsabits tool takes a corrupted private and public key as input, and then recovers the missing bits. To distinguish actual vs. missing bits, rsabits uses a ‘mask’ where an ‘on’ bit means ‘known’ and an ‘off’ bit means ‘unknown’. Since this i

```bash
./rsa -i input-numbers.txt
```

**Expected:** 12643740637395110652894262209502063899047520218436247735878188180335985789877601396069401620713231058940443043891453952791936466967524033214476598572706213
12217494205780318874865198006759446969679921137474855298485716817925925911890415286181103665676748660959871257808447814451048738105000263500773868071134927

### analysis: Write-up (command 3)

_This write-up is made by Steven of the HacknamStyle CTF team._ After some Googling, a tool can be found to recover corrupted RSA private keys, linked to the paper _Reconstructing RSA Private Keys from Random Key Bits_ by Nadia Heninger and Hovav Shacham. The rsabits tool takes a corrupted private and public key as input, and then recovers the missing bits. To distinguish actual vs. missing bits, rsabits uses a ‘mask’ where an ‘on’ bit means ‘known’ and an ‘off’ bit means ‘unknown’. Since this i

```bash
./rsatool.py -p 12643740637395110652894262209502063899047520218436247735878188180335985789877601396069401620713231058940443043891453952791936466967524033214476598572706213 -q 12217494205780318874865198006759446969679921137474855298485716817925925911890415286181103665676748660959871257808447814451048738105000263500773868071134927 -o recovered.key
```

**Expected:** 12643740637395110652894262209502063899047520218436247735878188180335985789877601396069401620713231058940443043891453952791936466967524033214476598572706213
12217494205780318874865198006759446969679921137474855298485716817925925911890415286181103665676748660959871257808447814451048738105000263500773868071134927

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `plaid-ctf-2014/rsa/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/plaid-ctf-2014/rsa/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
