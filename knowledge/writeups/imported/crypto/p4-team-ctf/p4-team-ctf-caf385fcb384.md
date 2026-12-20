# Real baby rsa (crypto, 40p, 505 solved)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FC2E0543D8A36A28`
> Repository: p4-team/ctf
> Original path: 2019-09-02-tokyowesterns/baby_rsa/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2019-09-02-tokyowesterns/baby_rsa/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 2019 09 02 Tokyowesterns
**Difficulty:** 

## Description

Public 2019 09 02 tokyowesterns write-up for Real baby rsa (crypto, 40p, 505 solved).

## Concept

Public 2019 09 02 tokyowesterns write-up for Real baby rsa (crypto, 40p, 505 solved).

## Objective

Reproduce the documented solution for Real baby rsa (crypto, 40p, 505 solved) and recover the flag.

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
flag = '<REDACTED_FLAG>'

# Public Parameters
N = 36239973541558932215768154398027510542999295460598793991863043974317503405132258743580804101986195705838099875086956063357178601077684772324064096356684008573295186622116931603804539480260180369510754948354952843990891989516977978839158915835381010468654190434058825525303974958222956513586121683284362090515808508044283236502801777575604829177236616682941566165356433922623572630453807517714014758581695760621278985339321003215237271785789328502527807304614754314937458797885837846005142762002103727753034387997014140695908371141458803486809615038309524628617159265412467046813293232560959236865127539835290549091
e = 65537

# Encrypt the flag!
for char in flag:
    print(pow(ord(char), e, N))
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
import codecs

def main():
    N = 36239973541558932215768154398027510542999295460598793991863043974317503405132258743580804101986195705838099875086956063357178601077684772324064096356684008573295186622116931603804539480260180369510754948354952843990891989516977978839158915835381010468654190434058825525303974958222956513586121683284362090515808508044283236502801777575604829177236616682941566165356433922623572630453807517714014758581695760621278985339321003215237271785789328502527807304614754314937458797885837846005142762002103727753034387997014140695908371141458803486809615038309524628617159265412467046813293232560959236865127539835290549091
    e = 65537
    lookup_table = {str(pow(i, e, N)): i for i in range(256)}
    res = ""
    with codecs.open("output", "r") as input_file:
        for line in input_file:
            res += chr(lookup_table[line[:-1]])
    print(res)

main()
```

## Source

- Repository: `p4-team/ctf`
- Path: `2019-09-02-tokyowesterns/baby_rsa/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2019-09-02-tokyowesterns/baby_rsa/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
