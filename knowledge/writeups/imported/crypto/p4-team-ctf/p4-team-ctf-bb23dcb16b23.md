# crypto 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-93B0A57E52B52358`
> Repository: p4-team/ctf
> Original path: 2016-01-29-nullcon/crypto_2/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-01-29-nullcon/crypto_2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** 2016 01 29 Nullcon
**Difficulty:** 

## Description

Caesar (Crypto, 400p) Some one was here, some one had breached the security and had infiltrated here. All the evidences are touched, Logs are altered, records are modified with key as a text from book. The Operation was as smooth as CAESAR had Conquested Gaul. After analysing the evidence we have some extracts of texts in a file. We need the title of the book back, but unfortunately we only have a portion of it... PL ENG Dostajemy plik a z treści zadania wynika, że może być on szyfrowany za pomocą szyfru Cezara. Uruchamiamy więc prosty skrypt: Który wypisuje wszystkie możliwe dekodowania, wśród których mamy: Dr. Sarah Tu races against time to block the most dangerous Internet malware ever created, a botnet called QUALNTO. While Sarah is closed off in her comzuter lab, her sister, Hanna, is brutally attacked and left in a coma. As Sarah reels with guilt over not being there for her sister

## Concept

Caesar (Crypto, 400p) Some one was here, some one had breached the security and had infiltrated here. All the evidences are touched, Logs are altered, records are modified with key as a text from book. The Operation was as smooth as CAESAR had Conquested Gaul. After analysing the evidence we have some extracts of texts in a file. We need the title of the book back, but unfortunately we only have a portion of it... PL ENG Dostajemy plik a z treści zadania wynika, że może być on szyfrowany za pomocą szyfru Cezara. Uruchamiamy więc prosty skrypt: Który wypisuje wszystkie możliwe dekodowania, wśród których mamy: Dr. Sarah Tu races against time to block the most dangerous Internet malware ever created, a botnet called QUALNTO. While Sarah is closed off in her comzuter lab, her sister, Hanna, is brutally attacked and left in a coma. As Sarah reels with guilt over not being there for her sister

## Objective

Reproduce the documented solution for crypto 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
import codecs

with codecs.open("The_extract.txt") as input_file:
    data = input_file.read()
    for i in range(26):
        text = ""
        for x in data:
            c = ord(x)
            if ord('a') <= c < ord('z'):
                text += chr((c - ord('a') + i) % 26 + ord('a'))
            elif ord('A') <= c < ord('Z'):
                text += chr((c - ord('A') + i) % 26 + ord('A'))
            else:
                text += chr(c)
        print(text)
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
import codecs

with codecs.open("The_extract.txt") as input_file:
    data = input_file.read()
    for i in range(26):
        text = ""
        for x in data:
            c = ord(x)
            if ord('a') <= c < ord('z'):
                text += chr((c - ord('a') + i) % 26 + ord('a'))
            elif ord('A') <= c < ord('Z'):
                text += chr((c - ord('A') + i) % 26 + ord('A'))
            else:
                text += chr(c)
        print(text)
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-01-29-nullcon/crypto_2/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-01-29-nullcon/crypto_2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
