# Anonymous exchange (misc, 253p)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AACCAED22D44CBB2`
> Repository: p4-team/ctf
> Original path: 2017-06-17-googlectf/anonymous_exchange/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-06-17-googlectf/anonymous_exchange/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2017 06 17 Googlectf
**Difficulty:** 

## Description

Public 2017 06 17 googlectf write-up for Anonymous exchange (misc, 253p).

## Concept

Public 2017 06 17 googlectf write-up for Anonymous exchange (misc, 253p).

## Objective

Reproduce the documented solution for Anonymous exchange (misc, 253p) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
Hey. Could you tell me if my cards ccard0x1 through ccard0x40 have attracted the wrong type of attention? Flagged cards are displayed in their dumps, and their encryption is deterministic. I seem to have the wrong encoding on my terminal, so I'll need help there.
I'll patch you into a management interface in a few seconds.

Welcome to our telnet dogecoin exchange !.
We've currently frozen most of the operations pending an investigation into potential credit card fraud with law enforcement.
 - NEWACC to create an account.
 - NEWCARD to create a test credit card.
 - ASSOC   to associate cardx to accounty.
 - BACKUP to generate a anonymized encrypted jsonified maybe-emojified backup.

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** NEWACC
OK: Account uaccount0x1 created.
NEWCARD
OK: Card ucard0x1 created.
ASSOC ccard0x1 uaccount0x1
OK: Card ccard0x1 associated with account uaccount0x1.
BACKUP
[{"cards":[],"account":"d5d061c7916d633d"},
{"account":"2e110af22576601e","cards":[]},
{"account":"c514f2320ec707bf","cards":[{"card":"f3d94eb824490d44"}]},
{"account":"2dc5381fae066a60","cards":[{"card":"9573c3b0c238bf93"}]},
{"cards":[],"account":"746cb63871de2c89"},

[...]
]

So, which cards are burnt?
Answer with a string of zeroes and ones, no spaces.

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
ucard0xff
    |
uaccount0x1 - ucard0x1 - uaccount0x2 - ucard0x2 - uaccount0x3 - ... - ucard0x41 - uaccount0x42
    |
ucard0xfe

## Source

- Repository: `p4-team/ctf`
- Path: `2017-06-17-googlectf/anonymous_exchange/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-06-17-googlectf/anonymous_exchange/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
