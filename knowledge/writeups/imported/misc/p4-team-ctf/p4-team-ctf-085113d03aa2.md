# misc 50 cheetah

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EE73C1EE8E9CAAF2`
> Repository: p4-team/ctf
> Original path: 2016-02-05-sharif/misc_50_cheetah/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-02-05-sharif/misc_50_cheetah/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2016 02 05 Sharif
**Difficulty:** 

## Description

We have hidden a message in png file using jar file. Flag is hidden message. Flag is in this format: <REDACTED_FLAG> Download cheetah.tar.gz ENG PL In this task we had an image and a Java program used to hide flag in it. Decompiling the program allows us to notice that least significant bits are used to hide the message. We can easliy get the flag using the following script: PL version W zadaniu dostaliśmy obrazek i program w Javie, którego użyto do ukrycia w nim flagi. Dekompilacja programu pozwala nam dostrzec fakt użycia najmłodszych bitów do zakodowania wiadomości. Flagę możemy otrzymać używając tego skryptu:

## Concept

We have hidden a message in png file using jar file. Flag is hidden message. Flag is in this format: <REDACTED_FLAG> Download cheetah.tar.gz ENG PL In this task we had an image and a Java program used to hide flag in it. Decompiling the program allows us to notice that least significant bits are used to hide the message. We can easliy get the flag using the following script: PL version W zadaniu dostaliśmy obrazek i program w Javie, którego użyto do ukrycia w nim flagi. Dekompilacja programu pozwala nam dostrzec fakt użycia najmłodszych bitów do zakodowania wiadomości. Flagę możemy otrzymać używając tego skryptu:

## Objective

Reproduce the documented solution for misc 50 cheetah and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Asian Cheetah (Misc, 50p)
- Asian Cheetah (Misc, 50p) (command 2)

## Tools

file

## Phases

### analysis: Asian Cheetah (Misc, 50p)

We have hidden a message in png file using jar file. Flag is hidden message. Flag is in this format: <REDACTED_FLAG> Download cheetah.tar.gz ENG PL In this task we had an image and a Java program used to hide flag in it. Decompiling the program allows us to notice that least significant bits are used to hide the message. We can easliy get the flag using the following script: PL version W zadaniu dostaliśmy obrazek i program w Javie, którego użyto do ukrycia w nim flagi. Dekompilacja programu poz

```text
from PIL import Image

im=Image.open("AsianCheetah1.png")
l=list(im.getdata())
b=[]
for x in l:
    b.append(x[2]&1)

s=[]
for i in range(100):
    c=0
    for j in range(8):
        c*=2
        c+=b[i*8+j]
    s.append(chr(c))
print repr("".join(s))
```

### analysis: Asian Cheetah (Misc, 50p) (command 2)

We have hidden a message in png file using jar file. Flag is hidden message. Flag is in this format: <REDACTED_FLAG> Download cheetah.tar.gz ENG PL In this task we had an image and a Java program used to hide flag in it. Decompiling the program allows us to notice that least significant bits are used to hide the message. We can easliy get the flag using the following script: PL version W zadaniu dostaliśmy obrazek i program w Javie, którego użyto do ukrycia w nim flagi. Dekompilacja programu poz

```text
from PIL import Image

im=Image.open("AsianCheetah1.png")
l=list(im.getdata())
b=[]
for x in l:
    b.append(x[2]&1)

s=[]
for i in range(100):
    c=0
    for j in range(8):
        c*=2
        c+=b[i*8+j]
    s.append(chr(c))
print repr("".join(s))
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-02-05-sharif/misc_50_cheetah/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-02-05-sharif/misc_50_cheetah/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
