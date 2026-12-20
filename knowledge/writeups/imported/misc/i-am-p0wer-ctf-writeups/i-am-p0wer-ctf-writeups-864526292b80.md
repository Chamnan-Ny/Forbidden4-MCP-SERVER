# Central Texas 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6C925B842020AEB3`
> Repository: I-am-p0wer/CTF-Writeups
> Original path: 316ctf/Password_Cracking/Central_Texas_2/README.md
> Source: https://github.com/I-am-p0wer/CTF-Writeups/blob/d57a6c7da6af93620fc81a6a5864ab8310906225/316ctf/Password_Cracking/Central_Texas_2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 316 CTF
**Difficulty:** 

## Description

Ensure you know, by now, what each field of the /etc/shadow line below indicates. https://linuxize.com/post/etc-shadow-file/ Anyways, what is alice's password? That is the flag. alice:$6$yy0vXVKc0f6qKzwh$bzF9LLevBnOzPTeU0keuU/ODInMli8vLEOqiSesUzbJ2eiqrJ9PTJCCPACCOl8r.b3ON2Ex9XUWiPL2ugfemj/:19408:0:99999:7:::

## Concept

Ensure you know, by now, what each field of the /etc/shadow line below indicates. https://linuxize.com/post/etc-shadow-file/ Anyways, what is alice's password? That is the flag. alice:$6$yy0vXVKc0f6qKzwh$bzF9LLevBnOzPTeU0keuU/ODInMli8vLEOqiSesUzbJ2eiqrJ9PTJCCPACCOl8r.b3ON2Ex9XUWiPL2ugfemj/:19408:0:99999:7:::

## Objective

Reproduce the documented solution for Central Texas 2 and recover the flag.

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
from passlib.hash import sha512_crypt

#ターゲットハッシュ
#$6はSHA256
target = "alice:$6$yy0vXVKc0f6qKzwh$bzF9LLevBnOzPTeU0keuU/ODInMli8vLEOqiSesUzbJ2eiqrJ9PTJCCPACCOl8r.b3ON2Ex9XUWiPL2ugfemj/:19408:0:99999:7:::"
#$6$Q2ZhqUOflRhDWexT...を取り出す
#print(target.split(':')[1])
target_hash = target.split(":")[1]

with open("dictionary-list.txt", "r") as f:
    for line in f:
        word = line.strip()
        if sha512_crypt.verify(word, target_hash):
            print(word)
            break
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** {Caernarvonshire}

## Source

- Repository: `I-am-p0wer/CTF-Writeups`
- Path: `316ctf/Password_Cracking/Central_Texas_2/README.md`
- Commit: `d57a6c7da6af93620fc81a6a5864ab8310906225`
- URL: https://github.com/I-am-p0wer/CTF-Writeups/blob/d57a6c7da6af93620fc81a6a5864ab8310906225/316ctf/Password_Cracking/Central_Texas_2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
