# V1rus3pidem1c (web 100)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-038123FBBB80CD98`
> Repository: p4-team/ctf
> Original path: 2017-08-25-hackit/web100/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-08-25-hackit/web100/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** 2017 08 25 Hackit
**Difficulty:** 

## Description

PL In the task we get a webpage where we can select a country from dropdown and for some countries this shows us file upload form and for some of them it doesn't. For example there is a form for Germany and no form for Russia. The country name is passed as GET parameter in the query, and we decide to see what exactly is done with it. A little bit of fuzzing tells us that it goes into some SQL query into where condition. With classic country=Russia' or '1'='1 we get a form for Germany, which means we managed to exploit the task with SQL Injection. We tried a bit to get some echo here, but couldn't, so we simply switched to run Blind SQLi attack. We got a simple oracle function: And with this

## Concept

PL In the task we get a webpage where we can select a country from dropdown and for some countries this shows us file upload form and for some of them it doesn't. For example there is a form for Germany and no form for Russia. The country name is passed as GET parameter in the query, and we decide to see what exactly is done with it. A little bit of fuzzing tells us that it goes into some SQL query into where condition. With classic country=Russia' or '1'='1 we get a form for Germany, which means we managed to exploit the task with SQL Injection. We tried a bit to get some echo here, but couldn't, so we simply switched to run Blind SQLi attack. We got a simple oracle function: And with this

## Objective

Reproduce the documented solution for V1rus3pidem1c (web 100) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- ENG
- ENG (command 2)
- PL version
- PL version (command 2)

## Tools

file

## Phases

### analysis: ENG

PL In the task we get a webpage where we can select a country from dropdown and for some countries this shows us file upload form and for some of them it doesn't. For example there is a form for Germany and no form for Russia. The country name is passed as GET parameter in the query, and we decide to see what exactly is done with it. A little bit of fuzzing tells us that it goes into some SQL query into where condition. With classic country=Russia' or '1'='1 we get a form for Germany, which mean

```text
import requests
session = requests.session()

def is_true(condition):
    url = "http://tasks.ctf.com.ua:13372/index.php?country=Russia' or (%s) -- a" % condition
    result = session.get(url)
    return 'virus for Germany' in result.text

def main():
    print(is_true("1=1"))
    print(is_true("1=0"))

main()
```

**Expected:** shows us file upload form and for some of them it doesn't.

### analysis: ENG (command 2)

PL In the task we get a webpage where we can select a country from dropdown and for some countries this shows us file upload form and for some of them it doesn't. For example there is a form for Germany and no form for Russia. The country name is passed as GET parameter in the query, and we decide to see what exactly is done with it. A little bit of fuzzing tells us that it goes into some SQL query into where condition. With classic country=Russia' or '1'='1 we get a form for Germany, which mean

**Expected:** shows us file upload form and for some of them it doesn't.

### analysis: PL version

W zadaniu dostajemy link do strony internetowej gdzie możemy wybrać z listy jeden z krajów i dla niektórych pojawia się formularz uploadu plików a dla innych nie. Na przykład dla Germany mamy formularz a dla Russia nie. Nazwa kraju jest przesyłana jako parametr GET i spróbowaliśmy przetestować co się może dziać z tym parametrem. Troche fuzzowania pokazało że parametr idzie bezpośrednio do query SQL do warunku where. Klasycznym country=Russia' or '1'='1 dostaliśmy formular dla Niemiec, co znaczy

```text
import requests
session = requests.session()

def is_true(condition):
    url = "http://tasks.ctf.com.ua:13372/index.php?country=Russia' or (%s) -- a" % condition
    result = session.get(url)
    return 'virus for Germany' in result.text

def main():
    print(is_true("1=1"))
    print(is_true("1=0"))

main()
```

### analysis: PL version (command 2)

W zadaniu dostajemy link do strony internetowej gdzie możemy wybrać z listy jeden z krajów i dla niektórych pojawia się formularz uploadu plików a dla innych nie. Na przykład dla Germany mamy formularz a dla Russia nie. Nazwa kraju jest przesyłana jako parametr GET i spróbowaliśmy przetestować co się może dziać z tym parametrem. Troche fuzzowania pokazało że parametr idzie bezpośrednio do query SQL do warunku where. Klasycznym country=Russia' or '1'='1 dostaliśmy formular dla Niemiec, co znaczy

## Source

- Repository: `p4-team/ctf`
- Path: `2017-08-25-hackit/web100/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-08-25-hackit/web100/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
