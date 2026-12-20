# la cifra de

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C2665E5927FA2C65`
> Repository: Dvd848/CTFs
> Original path: 2019_picoCTF/la_cifra_de.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_picoCTF/la_cifra_de.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** picoCTF
**Difficulty:** 

## Description

I found this cipher in an old book. Can you figure out what it says?

## Concept

I found this cipher in an old book. Can you figure out what it says?

## Objective

Reproduce the documented solution for la cifra de and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution:
- Solution: (command 2)
- Solution: (command 3)

## Tools

netcat

## Phases

### exploitation: Solution:

We connect to the service and get the following output: This site is great at breaking Vigenère ciphers without knowing the key. The result: The flag: <REDACTED_FLAG>. The key was:

```bash
root@kali:/media/sf_CTFs/pico/la_cifra_de# nc 2019shell1.picoctf.com 37608
Encrypted message:
 Ne iy nytkwpsznyg nth it mtsztcy vjzprj zfzjy rkhpibj nrkitt ltc tnnygy ysee itd tte cxjltk

Ifrosr tnj noawde uk siyyzre, yse Bnretèwp Cousex mls hjpn xjtnbjytki xatd eisjd

Iz bls lfwskqj azycihzeej yz Brftsk ip Volpnèxj ls oy hay tcimnyarqj dkxnrogpd os 1553 my Mnzvgs Mazytszf Merqlsu ny hox moup Wa inqrg ipl. Ynr. Gotgat Gltzndtg Gplrfdo

Ltc tnj tmvqpmkseaznzn uk ehox nivmpr g ylbrj ts ltcmki my yqtdosr tnj wocjc hgqq ol fy oxitngwj arusahje fuw ln guaaxjytrd catizm tzxbkw zf vqlckx hizm ceyupcz yz tnj fpvjc <REDACTED_FLAG>

Zmp fowdt cjwl-jtnusjytki oeyhcivytot tq a vtwygqahggptoh nivmpr nthebjc, wgx xajj lruzyd 1467 hd Weus Mazytszf Llhjcto.

Yse Bnretèwp Cousex nd tnjceltce ytxeznxey hllrjo tnj Llhjcto Itsi tc Argprzn Nivmpr.

Os 1508, Uonfynkx Eroysesnfs osgetypd zmp su-hllrjo tggflg wpczf (l mgycid tq snnqtki llvmlbkyd) tnfe wuzwd rfeex gp a iwttohll itxpuspnz tq tnj Gimjyèrk Htpnjc.

Bkqwayt’d skhznj gzoqqpt guaegwpd os 1555 ls g hznznyugytot tq tnj qixxe. Tnj wocjc hgqgey tq tnj llvmlbkyd axj yoc xsilypd xjrurfcle, gft zmp arusahjes gso tnj tnjji lkyeexx lrk rtxki my sjlny tq a sspmustc qjj pnwlsk, bsiim nat gp dokqexjyt cneh kfnh itcrkxaotipnz.
```

**Expected:** output: This site is great at breaking Vigenère ciphers without knowing the key.

### exploitation: Solution: (command 2)

We connect to the service and get the following output: This site is great at breaking Vigenère ciphers without knowing the key. The result: The flag: <REDACTED_FLAG>. The key was:

Documented artifact:
It is interesting how in history people often receive credit for things they did not create

During the course of history, the Vigenère Cipher has been reinvented many times

It was falsely attributed to Blaise de Vigenère as it was originally described in 1553 by Giovan Battista Bellaso in his book La cifra del. Sig. Giovan Battista Bellaso

For the implementation of this cipher a table is formed by sliding the lower half of an ordinary alphabet for an apparently random number of places with respect to the upper <REDACTED_FLAG>

The first well-documented description of a polyalphabetic cipher however, was made around 1467 by Leon Battista Alberti.

The Vigenère Cipher is therefore sometimes called the Alberti Disc or Alberti Cipher.

In 1508, Johannes Trithemius invented the so-called tabula recta (a matrix of shifted alphabets) that would later be a critical component of the Vigenère Cipher.

Bellaso’s second booklet appeared in 1555 as a continuation of the first. The lower halves of the alphabets are now shifted regularly, but the alphabets and the index letters are mixed by means of a mnemonic key phrase, which can be different with each correspo

**Expected:** output: This site is great at breaking Vigenère ciphers without knowing the key.

### exploitation: Solution: (command 3)

We connect to the service and get the following output: This site is great at breaking Vigenère ciphers without knowing the key. The result: The flag: <REDACTED_FLAG>. The key was:

Documented artifact:
Key	"flag"
Key length	4
Cipher text length	952
Ratio
(cipher_len:key_len)	238.00
Difficulty
	easy
Clear text score (fitness)
	99.57

**Expected:** output: This site is great at breaking Vigenère ciphers without knowing the key.

## Source

- Repository: `Dvd848/CTFs`
- Path: `2019_picoCTF/la_cifra_de.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_picoCTF/la_cifra_de.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
