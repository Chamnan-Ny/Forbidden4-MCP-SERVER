# cryptoquizz (crypto/misc 50)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B01CACEF5AB00F30`
> Repository: p4-team/ctf
> Original path: 2017-01-21-insomnihack/cryptoquizz/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-01-21-insomnihack/cryptoquizz/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `padding_oracle`
**Platform:** 2017 01 21 Insomnihack
**Difficulty:** 

## Description

Public 2017 01 21 insomnihack write-up for cryptoquizz (crypto/misc 50).

## Concept

Public 2017 01 21 insomnihack write-up for cryptoquizz (crypto/misc 50).

## Objective

Reproduce the documented solution for cryptoquizz (crypto/misc 50) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

netcat, python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
import re
import requests
from crypto_commons.netcat.netcat_commons import nc, receive_until_match

def get_birth_year(name):
    url = "https://www.google.pl/search?q=" + (name.replace(" ", "+"))
    content = requests.get(url).content
    reg = "Data i miejsce urodzenia:.+?(\d{4})"
    potential = re.findall(reg, content)
    if len(potential) > 0:
        return potential[0]
    reg = "Data urodzenia:.+?(\d{4})"
    potential = re.findall(reg, content)
    if len(potential) > 0:
        return potential[0]
    else:
        url = "https://en.wikipedia.org/wiki/" + (name.replace(" ", "_"))
        content = requests.get(url).content
        reg = "\(.*born.*(\d{4})\)"
        return re.findall(reg, content)[0]

def main():
    dictionary = {'David Chaum': '1955', 'Paul Kocher': '1973', 'Jean-Jacques Quisquater': '1945',
                  'Gilles Brassard': '1955', 'David Naccache': '1967', 'Claus-Peter Schnorr': '1943',
                  'Oded Goldreich': '1957', 'Scott Vanstone': '1947', 'Douglas Stinson': '1956',
                  'Vincent Rijmen': '1970', 'Yehuda Lindell': '1971', 'Daniel Bleichenbacher': '1964',
                  'Rafail Ostrovsky': '1963', 'Wang Xiaoyun': '1966', 'Donald Davies': '1924', 'Claude Shannon': '1916',
                  'Daniel J. Bernstein': '1971', 'Neal Koblitz': '1948', 'Tatsuaki Okamoto': '1952',
                  'Horst Feistel': '1915', 'Paul van Oorschot': '1962', 'Whitfield Diffie': '1944',
                  'Kaisa Nyberg': '1948', 'Lars Knudsen': '1962', 'Alan Turing': '1912', 'Markus Jakobsson': '1968',
                  'Silvio Micali': '1954', 'Nigel P. Smart': '1967', 'Ivan Damgard': '1956', 'Jacques Patarin': '1965',
                  'Serge Vaudenay': '1968', 'Jacques Stern': '1949', 'Ron Rivest': '1947', 'Yvo Desmedt': '1956',
                  'Arjen K. Lenstra': '1956'}
    s = nc("quizz.teaser.insomnihack.ch", 1031)
    reg = "What is the birth year of (.*) \?\n\n"
    try:
        while True:
            data = receive_until_match(s, reg, 1000)
            print(data)
            name = re.findall(reg, data)[0]
            print(name)
            if name in dictionary:
                year = dictionary[name]
            else:
                year = get_birth_year(name)
                dictionary[name] = year
            print(year)
            s.sendall(year + "\n")
            print(dictionary)
    except:
        print(data)
        print(dictionary)

main()
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
import re
import requests
from crypto_commons.netcat.netcat_commons import nc, receive_until_match

def get_birth_year(name):
    url = "https://www.google.pl/search?q=" + (name.replace(" ", "+"))
    content = requests.get(url).content
    reg = "Data i miejsce urodzenia:.+?(\d{4})"
    potential = re.findall(reg, content)
    if len(potential) > 0:
        return potential[0]
    reg = "Data urodzenia:.+?(\d{4})"
    potential = re.findall(reg, content)
    if len(potential) > 0:
        return potential[0]
    else:
        url = "https://en.wikipedia.org/wiki/" + (name.replace(" ", "_"))
        content = requests.get(url).content
        reg = "\(.*born.*(\d{4})\)"
        return re.findall(reg, content)[0]

def main():
    dictionary = {'David Chaum': '1955', 'Paul Kocher': '1973', 'Jean-Jacques Quisquater': '1945',
                  'Gilles Brassard': '1955', 'David Naccache': '1967', 'Claus-Peter Schnorr': '1943',
                  'Oded Goldreich': '1957', 'Scott Vanstone': '1947', 'Douglas Stinson': '1956',
                  'Vincent Rijmen': '1970', 'Yehuda Lindell': '1971', 'Daniel Bleichenbacher': '1964',
                  'Rafail Ostrovsky': '1963', 'Wang Xiaoyun': '1966', 'Donald Davies': '1924', 'Claude Shannon': '1916',
                  'Daniel J. Bernstein': '1971', 'Neal Koblitz': '1948', 'Tatsuaki Okamoto': '1952',
                  'Horst Feistel': '1915', 'Paul van Oorschot': '1962', 'Whitfield Diffie': '1944',
                  'Kaisa Nyberg': '1948', 'Lars Knudsen': '1962', 'Alan Turing': '1912', 'Markus Jakobsson': '1968',
                  'Silvio Micali': '1954', 'Nigel P. Smart': '1967', 'Ivan Damgard': '1956', 'Jacques Patarin': '1965',
                  'Serge Vaudenay': '1968', 'Jacques Stern': '1949', 'Ron Rivest': '1947', 'Yvo Desmedt': '1956',
                  'Arjen K. Lenstra': '1956'}
    s = nc("quizz.teaser.insomnihack.ch", 1031)
    reg = "What is the birth year of (.*) \?\n\n"
    try:
        while True:
            data = receive_until_match(s, reg, 1000)
            print(data)
            name = re.findall(reg, data)[0]
            print(name)
            if name in dictionary:
                year = dictionary[name]
            else:
                year = get_birth_year(name)
                dictionary[name] = year
            print(year)
            s.sendall(year + "\n")
            print(dictionary)
    except:
        print(data)
        print(dictionary)

main()
```

## Source

- Repository: `p4-team/ctf`
- Path: `2017-01-21-insomnihack/cryptoquizz/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-01-21-insomnihack/cryptoquizz/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
