# PlaidCTF CTF 2015: Kolmogorov

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BBA4000C78885850`
> Repository: ctfs/write-ups-2015
> Original path: plaidctf-2015/misc/kolmogorov/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/plaidctf-2015/misc/kolmogorov/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** PlaidCTF 2015
**Difficulty:** 

## Description

by jorenverspeurt The bunch of gibberish in the assignment is a program in the code golf-centric programming language Pyth. It translates to Python, that's probably where the pet snake in the name comes from. The code below is what the (patched! there's a bug in the run-length encoding code, a single line is indented wrongly, I hope it'll be fixed by the time you read this) interpreter for Pyth translates the terse code to: (All non-standard functions are from the Pyth library) As all of the Pyth functions are massively multifunctional I provide a rough translation of what the code inside the equal() means (in some semi-pseudocode). And here's what it does in human-speak: The program takes t

## Concept

by jorenverspeurt The bunch of gibberish in the assignment is a program in the code golf-centric programming language Pyth. It translates to Python, that's probably where the pet snake in the name comes from. The code below is what the (patched! there's a bug in the run-length encoding code, a single line is indented wrongly, I hope it'll be fixed by the time you read this) interpreter for Pyth translates the terse code to: (All non-standard functions are from the Pyth library) As all of the Pyth functions are massively multifunctional I provide a rough translation of what the code inside the equal() means (in some semi-pseudocode). And here's what it does in human-speak: The program takes t

## Objective

Reproduce the documented solution for PlaidCTF CTF 2015: Kolmogorov and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

python

## Phases

### analysis: Write-up

by jorenverspeurt The bunch of gibberish in the assignment is a program in the code golf-centric programming language Pyth. It translates to Python, that's probably where the pet snake in the name comes from. The code below is what the (patched! there's a bug in the run-length encoding code, a single line is indented wrongly, I hope it'll be fixed by the time you read this) interpreter for Pyth translates the terse code to: (All non-standard functions are from the Pyth library) As all of the Pyt

```python
z=copy(input())
J=copy(chop(z,"_"))
Pprint("\n",
  equal(
    Psum(
      Pmap(lambda d:Pchr(d)
          ,join(
            base_10(
              plus(
                Psum(
                  run_length_encoding(
                    Pmap(lambda k:Plen(k)
                        ,J)))
                ,Pmap(lambda k:index(G,k)
                     ,Psum(J)))
              ,25)
            ,(126))))
    ,"\n^[8^T^^Edi^Ep^H/]+^[?\n^H^[L.vD^Y{^F^Gr6c^UpE^PXT}Jfu^D,\"9iKhW4Xmmv;gf"))
```

**Expected:** concat(map(chr, tobase(tobase10from(concat(runLengthEncoding(map(len, J))) + map(letterOfAlphabet,concat(J)),25),126)))
...
join(base_10(Pmap(lambda d:Pchr(d),"..."),126),25)
[3, 4, 4, 17, 7, 14, 22, 2, 0, 13, 19, 7, 4, 10, 4, 24, 5, 17, 14, 12, 18, 20, 2, 7, 21, 4, 17, 24, 18, 7, 17, 19, 2, 14, 3, 4, 12, 0, 10, 4, 18, 20, 2, 7, 11, 14, 13, 6, 5, 11, 0, 6, 22, 7, 0, 19, 19, 7, 4, 4, 7, 4, 11, 11, 7, 14, 22, 18, 19, 7, 0, 19, 18, 7, 8, 19, 15, 14, 18, 18, 8, 1, 11, 4]

Pmap(lambda k: lookup(G,k),...
['d', 'e', 'e', 'r', 'h', 'o', 'w', 'c', 'a', 'n', 't', 'h', 'e', 'k', 'e', 'y', 'f', 'r', 'o', 'm', 's', 'u', 'c', 'h', 'v', 'e', 'r', 'y', 's', 'h', 'r', 't', 'c', 'o', 'd', 'e', 'm', 'a', 'k', 'e', 's', 'u', 'c', 'h', 'l', 'o', 'n', 'g', 'f', 'l', 'a', 'g', 'w', 'h', 'a', 't', 't', 'h', 'e', 'e', 'h', 'e', 'l', 'l', 'h', 'o', 'w', 's', 't', 'h', 'a', 't', 's', 'h', 'i', 't', 'p', 'o', 's', 's', 'i', 'b', 'l', 'e']
...
how_can_the_key_from_such_very_shrt_code_make_such_long_flag_what_thee_hell_hows_that_shit_poss_ible

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `plaidctf-2015/misc/kolmogorov/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/plaidctf-2015/misc/kolmogorov/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
