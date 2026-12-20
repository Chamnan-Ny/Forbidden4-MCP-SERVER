# Heist

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EC9B9DA1848F6280`
> Repository: HeroCTF/HeroCTF_v4
> Original path: Prog/heist/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v4/blob/33057ed37e9c119c4ac9f949c9c14c451e46af4c/Prog/heist/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** HeroCTF V 4
**Difficulty:** 

## Description

This new online bank is supposely unbreakable. They want us to prove it to the world. Here is the source code. It's messy, but simple. I can feel something's wrong, but I am not sure what. Help me out will you ? Host : prog.heroctf.fr Port : 7001 Format : <REDACTED_FLAG> Author : Log_s

## Concept

This new online bank is supposely unbreakable. They want us to prove it to the world. Here is the source code. It's messy, but simple. I can feel something's wrong, but I am not sure what. Help me out will you ? Host : prog.heroctf.fr Port : 7001 Format : <REDACTED_FLAG> Author : Log_s

## Objective

Reproduce the documented solution for Heist and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write up
- Write up (command 2)

## Tools

python

## Phases

### analysis: Write up

The interesting part is the part handling the money transfers : The only check is that the entered value shouldn't be greater than the money available on the account. This should provent us to spend money we don't have. But some simple math rules are not taken into account. What if we passed it a negative number ? Well the first check is successfully passed, since the amount will be smaller than what is available on the account. Let's take -100 as an example, it would translate as : Since there

```python
def wireMoney(self, amount, receiver):
        if amount > self.balance:
            print("[!] DEBUG MESSAGE : You don't have enough money on your account to make this transfer")
            return False
        else:
            self.balance -= amount
            receiver.balance += amount
            return True
```

### analysis: Write up (command 2)

The interesting part is the part handling the money transfers : The only check is that the entered value shouldn't be greater than the money available on the account. This should provent us to spend money we don't have. But some simple math rules are not taken into account. What if we passed it a negative number ? Well the first check is successfully passed, since the amount will be smaller than what is available on the account. Let's take -100 as an example, it would translate as : Since there

```python
self.balance = self.balance - (-100)
# self.balance = self.balance + 100
receiver.balance = receiver.balance + (-100)
# receiver.balance = receiver.balance - 100
```

## Source

- Repository: `HeroCTF/HeroCTF_v4`
- Path: `Prog/heist/README.md`
- Commit: `33057ed37e9c119c4ac9f949c9c14c451e46af4c`
- URL: https://github.com/HeroCTF/HeroCTF_v4/blob/33057ed37e9c119c4ac9f949c9c14c451e46af4c/Prog/heist/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
