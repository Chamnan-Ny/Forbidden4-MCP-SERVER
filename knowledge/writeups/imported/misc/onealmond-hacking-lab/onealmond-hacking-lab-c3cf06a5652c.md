# baby rsa

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6D07D6DE0C24BE97`
> Repository: onealmond/hacking-lab
> Original path: circlecitycon-2021/baby-rsa/writeup.md
> Source: https://github.com/onealmond/hacking-lab/blob/631e615944add02db3c2afef47bf1de7171eb065/circlecitycon-2021/baby-rsa/writeup.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Circlecitycon 2021
**Difficulty:** 

## Description

The encryption used a small *e*, so find the *e-th* root of *ct* to decrypt it. The decrypted message was the flag short_and_to_the_point.

## Concept

The encryption used a small *e*, so find the *e-th* root of *ct* to decrypt it. The decrypted message was the flag short_and_to_the_point.

## Objective

Reproduce the documented solution for baby rsa and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
e = 3

n = 21240130069302595435883573568292543584653982426668643904196630885984119007899960150162877143271928662185885422702123670222165981446412189843665571992895649937195036232374014356896167929469467494531756153911013832353810970941919101050971790197002016280790620714887304192321101311465703150098410331176735899796484284165771555960758054286754565310439163189954842301676099617954811528874343372426916478057819577132937062857039063351856289801979923260408285890418889829381378968646646737194160697920287161229178345666260994127087040393511692642122516019055570881253021165130706539874713965212158253699181636631222365809257 

ct = 80505397907128518326368510654343095894448384569115420624567650731853204381479599216226376345254941090872832963619259274943986478887206647256170253591735005504
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
plain, _ =gmpy.root(80505397907128518326368510654343095894448384569115420624567650731853204381479599216226376345254941090872832963619259274943986478887206647256170253591735005504, 3)
print(number.long_to_bytes(int(plain)))
```

## Source

- Repository: `onealmond/hacking-lab`
- Path: `circlecitycon-2021/baby-rsa/writeup.md`
- Commit: `631e615944add02db3c2afef47bf1de7171eb065`
- URL: https://github.com/onealmond/hacking-lab/blob/631e615944add02db3c2afef47bf1de7171eb065/circlecitycon-2021/baby-rsa/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
