# waves over lambda

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CBD46E06E9320652`
> Repository: Dvd848/CTFs
> Original path: 2019_picoCTF/waves_over_lambda.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_picoCTF/waves_over_lambda.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** picoCTF
**Difficulty:** 

## Description

We made alot of substitutions to encrypt this. Can you decrypt it?

## Concept

We made alot of substitutions to encrypt this. Can you decrypt it?

## Objective

Reproduce the documented solution for waves over lambda and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution:
- Solution: (command 2)

## Tools

netcat

## Phases

### exploitation: Solution:

We connect to the service and receive the following output: This site can easily break the substitution cipher using frequency analysis. The key: The result:

```bash
root@kali:/media/sf_CTFs/pico/waves_over_lambda# nc 2019shell1.picoctf.com 37925
-------------------------------------------------------------------------------
eymxicfz tbib uz dyhi pvcx - pibghbmed_uz_e_ykbi_vcojac_ocizjlnyni
-------------------------------------------------------------------------------
tckumx tca zyob fuob cf od auznyzcv ltbm um vymaym, u tca kuzufba ftb jiufuzt ohzbho, cma ocab zbciet coymx ftb jyyqz cma ocnz um ftb vujicid ibxciaumx ficmzdvkcmuc; uf tca zfiheq ob ftcf zyob pyibqmylvbaxb yp ftb eyhmfid eyhva tciavd pcuv fy tckb zyob uonyifcmeb um abcvumx luft c myjvbocm yp ftcf eyhmfid. u puma ftcf ftb auzfiuef tb mcoba uz um ftb brfibob bczf yp ftb eyhmfid, whzf ym ftb jyiabiz yp ftibb zfcfbz, ficmzdvkcmuc, oyvackuc cma jhqykumc, um ftb ouazf yp ftb ecincftucm oyhmfcumz; ymb yp ftb luvabzf cma vbczf qmylm nyifuymz yp bhiynb. u lcz myf cjvb fy vuxtf ym cmd ocn yi lyiq xukumx ftb brcef vyecvufd yp ftb eczfvb aicehvc, cz ftbib cib my ocnz yp ftuz eyhmfid cz dbf fy eyoncib luft yhi ylm yiamcmeb zhikbd ocnz; jhf u pyhma ftcf juzfiufs, ftb nyzf fylm mcoba jd eyhmf aicehvc, uz c pcuivd lbvv-qmylm nvceb. u ztcvv bmfbi tbib zyob yp od myfbz, cz ftbd ocd ibpibzt od oboyid ltbm u fcvq ykbi od fickbvz luft oumc.
```

**Expected:** abcdefghijklmnopqrstuvwxyz
cjeabpxtuwqvomyngizfhklrds

### exploitation: Solution: (command 2)

We connect to the service and receive the following output: This site can easily break the substitution cipher using frequency analysis. The key: The result:

Documented artifact:
-------------------------------------------------------------------------------
congrats here is your flag - frequency_is_c_over_lambda_marsbwpopr
-------------------------------------------------------------------------------
having had some time at my disposal when in london, i had visited the british museum, and made search among the books and maps in the library regarding transylvania; it had struck me that some foreknowledge of the country could hardly fail to have some importance in dealing with a nobleman of that country. i find that the district he named is in the extreme east of the country, just on the borders of three states, transylvania, moldavia and bukovina, in the midst of the carpathian mountains; one of the wildest and least known portions of europe. i was not able to light on any map or work giving the exact locality of the castle dracula, as there are no maps of this country as yet to compare with our own ordnance survey maps; but i found that bistritz, the post town named by count dracula, is a fairly well-known place. i shall enter here some of my notes, as they may refresh my memory when i talk over my travels with mina.

**Expected:** abcdefghijklmnopqrstuvwxyz
cjeabpxtuwqvomyngizfhklrds

## Source

- Repository: `Dvd848/CTFs`
- Path: `2019_picoCTF/waves_over_lambda.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_picoCTF/waves_over_lambda.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
