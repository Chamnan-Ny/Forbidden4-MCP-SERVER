# crypto1a

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6644A8D6E2849A91`
> Repository: jesusgavancho/writeups
> Original path: cct2019/crypto1/crypto1a/README.md
> Source: https://github.com/jesusgavancho/writeups/blob/fe9a270b46baf7ba2b5065c8942a5ab1c2997a7c/cct2019/crypto1/crypto1a/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Cct 2019
**Difficulty:** 

## Description

Original String: Best option here seemed ceaser cipher, but because of all the symbols it fucked up, so instead I tried some online tools to check what else it could be, which led me to "Keyboard Change". Keyboard Change Result (Dvorak -> QWERTY): Now I need some manual Changes to make it prettier, so I changed the following: I also switched the lower and upper cases. Manually Modified String: And so here I knew the password to crypto1a.zip was 'dvorakdvorakdvorak'. unzipping the file revealed the flag!

## Concept

Original String: Best option here seemed ceaser cipher, but because of all the symbols it fucked up, so instead I tried some online tools to check what else it could be, which led me to "Keyboard Change". Keyboard Change Result (Dvorak -> QWERTY): Now I need some manual Changes to make it prettier, so I changed the following: I also switched the lower and upper cases. Manually Modified String: And so here I knew the password to crypto1a.zip was 'dvorakdvorakdvorak'. unzipping the file revealed the flag!

## Objective

Reproduce the documented solution for crypto1a and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file

## Phases

### exploitation: Solution

Original String: Best option here seemed ceaser cipher, but because of all the symbols it fucked up, so instead I tried some online tools to check what else it could be, which led me to "Keyboard Change". Keyboard Change Result (Dvorak -> QWERTY): Now I need some manual Changes to make it prettier, so I changed the following: I also switched the lower and upper cases. Manually Modified String: And so here I knew the password to crypto1a.zip was 'dvorakdvorakdvorak'. unzipping the file revealed t

Documented artifact:
aN EASY TECHNIQUE FOR SOLVING cAESAR SUBSTITUTION CIPHERS WILL ONLY GET YOU SO FAR BECAUSE OF PUNCTUATION SYMBOLS>  sTILL  bUT CAN YOU FIGURE OUT THE KEY WHICH HAPPENS TO BE THE NAME OF THE 'LAYOUT' WHICH CREATED THIS> aCTUALLY

**Expected:** Ab .aof y.jdbc'g. urp ornkcbi Ja.oap ogxoycygycrb jcld.po ,cnn rbnf i.y frg or uap x.jago. ru lgbjygaycrb ofmxrnov  Oycnnw cy odrgne i.y frg jnro. .brgid yr ucigp. rgy yd. p.oyv  Xgy jab frg ucigp. rgy yd. t.f ,dcjd dall.bo yr x. yd. bam. ru yd. _nafrgy_ ,dcjd jp.ay.e ydcov Ajygannfw frg dae x.yy.p .by.p cy ydpcj. hgoy yr x. oau. (ann nr,.p[jao. cu frg ln.ao.)v
...
An easy technique for solving Caesar substitution ciphers will only get you so far because of punctuation symbols.  Still, it should get you close enough to figure out the rest.  But can you figure out the key which happens to be the name of the "layout" which created this. Actually, you had better enter it thrice just to be safe (all lower-case if you please).

## Source

- Repository: `jesusgavancho/writeups`
- Path: `cct2019/crypto1/crypto1a/README.md`
- Commit: `fe9a270b46baf7ba2b5065c8942a5ab1c2997a7c`
- URL: https://github.com/jesusgavancho/writeups/blob/fe9a270b46baf7ba2b5065c8942a5ab1c2997a7c/cct2019/crypto1/crypto1a/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
