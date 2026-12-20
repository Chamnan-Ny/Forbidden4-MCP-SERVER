# substitution2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E925097C0547049E`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2022/Cryptography/substitution2.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Cryptography/substitution2.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/309

## Concept

Let's start by using quipqiup as in the previous challenges. Input the entire message in the Puzzle text field and press Solve (with the default setting). After a short while, you have what seems to be a solution at the top of the suggested solutions But wait, the flag isn't complete (flag is pico c t f n r m ny duff c). There are no digits or underscores. Sigh...

## Objective

Reproduce the documented solution for substitution2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution
- Initial analysis with quipquip
- Manual analysis started and then aborted

## Tools

python

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/309

**Expected:** Level: Medium
Points: 100
Tags: picoCTF 2022, Cryptography, Substitution
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: WILL HONG

Description:
It seems that another encrypted message has been intercepted. 
The encryptor seems to have learned their lesson though and now there isn't any punctuation! 
Can you still crack the cipher?

Download the message here.

Hints:
1. Try refining your frequency attack, maybe analyzing groups of letters would improve your results?

### exploitation: Solution

The message we were given looks like this

**Expected:** xidcddhsgxgdqdcjvwxidczdvvdgxjyvsgidrisoigtiwwvtwufbxdcgdtbcsxltwufdxsxswpgsptvbrspotlydcfjxcswxjprbgtlydctijvvdpodxidgdtwufdxsxswpgawtbgfcsujcsvlwpglgxdugjruspsgxcjxswpabprjudpxjvgzistijcdqdclbgdabvjprujcmdxjyvdgmsvvgiwzdqdczdydvsdqdxidfcwfdcfbcfwgdwajisoigtiwwvtwufbxdcgdtbcsxltwufdxsxswpsgpwxwpvlxwxdjtiqjvbjyvdgmsvvgybxjvgwxwodxgxbrdpxgspxdcdgxdrspjprdhtsxdrjywbxtwufbxdcgtsdptdrdadpgsqdtwufdxsxswpgjcdwaxdpvjywcswbgjaajscgjprtwudrwzpxwcbppspotidtmvsgxgjprdhdtbxspotwpasogtcsfxgwaadpgdwpxidwxidcijprsgidjqsvlawtbgdrwpdhfvwcjxswpjprsufcwqsgjxswpjprwaxdpijgdvdudpxgwafvjlzdydvsdqdjtwufdxsxswpxwbtispowpxidwaadpgsqddvdudpxgwatwufbxdcgdtbcsxlsgxidcdawcdjydxxdcqdistvdawcxdtidqjpodvsguxwgxbrdpxgspjudcstjpisoigtiwwvgabcxidczdydvsdqdxijxjpbprdcgxjprspowawaadpgsqdxdtipsnbdgsgdggdpxsjvawcuwbpxspojpdaadtxsqdrdadpgdjprxijxxidxwwvgjprtwpasobcjxswpawtbgdptwbpxdcdrsprdadpgsqdtwufdxsxswpgrwdgpwxvdjrgxbrdpxgxwmpwzxidscdpduljgdaadtxsqdvljgxdjtispoxiduxwjtxsqdvlxispmvsmdjpjxxjtmdcfstwtxasgjpwaadpgsqdvlwcsdpx

### analysis: Initial analysis with quipquip

Let's start by using quipqiup as in the previous challenges. Input the entire message in the Puzzle text field and press Solve (with the default setting). After a short while, you have what seems to be a solution at the top of the suggested solutions But wait, the flag isn't complete (flag is pico c t f n r m ny duff c). There are no digits or underscores. Sigh...

**Expected:** there exist several other well established high school computer security competitions including cyber patriot and us cyber challenge these competitions focus primarily on systems administration fundamentals which are very useful and marketable skills however we believe the proper purpose of a high school computer security competition is not only to teach valuable skills but also to get students interested in and excited about computer science defensive competitions are often laborious affairs and come down to running checklists and executing config scripts offense on the other hand is heavily focused on exploration and improvisation and often has elements of play we believe a competition touching on the offensive elements of computer security is therefore a better vehicle for tech evangelism to students in american high schools further we believe that an understanding of offensive techniques is essential for mounting an effective defense and that the tools and configuration focus encou

### analysis: Manual analysis started and then aborted

I first started to do manual analysis by adding spaces corresponding to the quipquip solution to the cipher text. The first words became like this I then started to compile a key, comparing cipher text words with plain text words. The first word: "xidcd" decodes to "there". Adding the second word: "dhsgx" which decodes to "exist". This quickly became too tedious, so I abandoned the work and decided to write a Python script instead.

**Expected:** xidcd dhsgx gdqdcjv wxidc zdvv dgxjyvsgidr isoi gtiwwv twufbxdc gdtbcsxl

### analysis: Python script to create the key

The plan was to map the quipquip plain text solution to the cipher text and create a substitution key like the one given in the substitution0 challenge. Here is the result called create_key.py (including some debug print statements) I then made the script executable and run it So the key is JYTRDAOIS@MVUPWFNCGXBQZHL@ where the '@' characters are unknown mappings.

```python
#!/usr/bin/python
# -*- coding: latin-1 -*-

import string
import operator

enc_msg = "xidcddhsgxgdqdcjvwxidczdvvdgxjyvsgidrisoigtiwwvtwufbxdcgdtbcsxltwufdxsxswpgsptvbrspotlydcfjxcswxjprbgtlydctijvvdpodxidgdtwufdxsxswpgawtbgfcsujcsvlwpglgxdugjruspsgxcjxswpabprjudpxjvgzistijcdqdclbgdabvjprujcmdxjyvdgmsvvgiwzdqdczdydvsdqdxidfcwfdcfbcfwgdwajisoigtiwwvtwufbxdcgdtbcsxltwufdxsxswpsgpwxwpvlxwxdjtiqjvbjyvdgmsvvgybxjvgwxwodxgxbrdpxgspxdcdgxdrspjprdhtsxdrjywbxtwufbxdcgtsdptdrdadpgsqdtwufdxsxswpgjcdwaxdpvjywcswbgjaajscgjprtwudrwzpxwcbppspotidtmvsgxgjprdhdtbxspotwpasogtcsfxgwaadpgdwpxidwxidcijprsgidjqsvlawtbgdrwpdhfvwcjxswpjprsufcwqsgjxswpjprwaxdpijgdvdudpxgwafvjlzdydvsdqdjtwufdxsxswpxwbtispowpxidwaadpgsqddvdudpxgwatwufbxdcgdtbcsxlsgxidcdawcdjydxxdcqdistvdawcxdtidqjpodvsguxwgxbrdpxgspjudcstjpisoigtiwwvgabcxidczdydvsdqdxijxjpbprdcgxjprspowawaadpgsqdxdtipsnbdgsgdggdpxsjvawcuwbpxspojpdaadtxsqdrdadpgdjprxijxxidxwwvgjprtwpasobcjxswpawtbgdptwbpxdcdrsprdadpgsqdtwufdxsxswpgrwdgpwxvdjrgxbrdpxgxwmpwzxidscdpduljgdaadtxsqdvljgxdjtispoxiduxwjtxsqdvlxispmvsmdjpjxxjtmdcfstwtxasgjpwaadpgsqdvlwcsdpxdrisoigtiwwvtwufbxdcgdtbcsxltwufdxsxswpxijxgddmgxwodpdcjxdspxdcdgxsptwufbxdcgtsdptdjuwpoisoigtiwwvdcgxdjtispoxidudpwboijywbxtwufbxdcgdtbcsxlxwfsnbdxidsctbcswgsxluwxsqjxspoxiduxwdhfvwcdwpxidscwzpjprdpjyvspoxiduxwydxxdcrdadprxidscujtispdgxidavjosgfstwTXA{P6C4U_4P41L515_15_73R10B5_702A03AT}"
dec_msg = "there exist several other well established high school computer security competitions including cyber patriot and us cyber challenge these competitions focus primarily on systems administration fundamentals which are very useful and marketable skills however we believe the proper purpose of a high school computer security competition is not only to teach valuable skills but also to get students interested in and excited about computer science defensive competitions are often laborious affairs and come down to running checklists and executing config scripts offense on the other hand is heavily focused on exploration and improvisation and often has elements of play we believe a competition touching on the offensive elements of computer security is therefore a better vehicle for tech evangelism to students in american high schools further we believe that an understanding of offensive techniques is essential for mounting an effective defense and that the tools and configuration focus encountered in defensive competitions does not lead students to know their enemy as effectively as teaching them to actively think like an attacker pico c t f is an offensively oriented high school computer security competition that seeks to generate interest in computer science among high schoolers teaching them enough about computer security to pique their curiosity motivating them to explore on their own and enabling them to better defend their machines the flag is pico"

enc_index = 0
dec_index = 0
dict_key = {}

while dec_index  %c" % (d, e))
            dict_key[d] = e
        enc_index += 1
    dec_index += 1
    
key = ''
for c in string.ascii_lowercase:
    lookup = dict_key.get(c)
    if lookup:
        key += lookup.upper()
    else:
        key += '@'
    
print(key)
```

### analysis: Python script to create the key (command 2)

The plan was to map the quipquip plain text solution to the cipher text and create a substitution key like the one given in the substitution0 challenge. Here is the result called create_key.py (including some debug print statements) I then made the script executable and run it So the key is JYTRDAOIS@MVUPWFNCGXBQZHL@ where the '@' characters are unknown mappings.

```bash
┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Cryptography/Substitution2]
└─$ chmod +x create_key.py

┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Cryptography/Substitution2]
└─$ ./create_key.py
Update: t -> x
Update: h -> i
Update: e -> d
Update: r -> c
Update: x -> h
Update: i -> s
Update: s -> g
Update: v -> q
Update: a -> j
Update: l -> v
Update: o -> w
Update: w -> z
Update: b -> y
Update: d -> r
Update: g -> o
Update: c -> t
Update: m -> u
Update: p -> f
Update: u -> b
Update: y -> l
Update: n -> p
Update: f -> a
Update: k -> m
Update: q -> n
JYTRDAOIS@MVUPWFNCGXBQZHL@
```

### flag_recovery: Python script to get the flag

I then re-used the solve.py script from the substitution0 challenge. As cipher text I only used the last part of it containing the flag, like this Running it gave me the flag. For additional information, please see the references below.

```python
#!/usr/bin/python
# -*- coding: latin-1 -*-

import string

encrypted_msg = """dadprxidscujtispdgxidavjosgfstwTXA{P6C4U_4P41L515_15_73R10B5_702A03AT}"""

key = "JYTRDAOIS@MVUPWFNCGXBQZHL@"
alphabet = string.ascii_uppercase

decrypted_msg = ""
for c in encrypted_msg:
    if c.isupper():
        decrypted_msg += alphabet[key.index(c)]
    elif c.islower():
        decrypted_msg += alphabet[key.index(c.upper())].lower()
    else:
        decrypted_msg += c

print(decrypted_msg)
```

### flag_recovery: Python script to get the flag (command 2)

I then re-used the solve.py script from the substitution0 challenge. As cipher text I only used the last part of it containing the flag, like this Running it gave me the flag. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Cryptography/Substitution2]
└─$ ./solve.py
efendtheirmachinestheflagispicoCTF{}
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2022/Cryptography/substitution2.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Cryptography/substitution2.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
