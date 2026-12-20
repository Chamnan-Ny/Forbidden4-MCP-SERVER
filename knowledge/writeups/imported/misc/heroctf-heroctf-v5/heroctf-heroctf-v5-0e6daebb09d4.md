# PyJail

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4D4A419A451D4377`
> Repository: HeroCTF/HeroCTF_v5
> Original path: Misc/pyjail/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Misc/pyjail/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** HeroCTF V 5
**Difficulty:** 

## Description

Welcome in jail. If it's not your first time, you should be out quickly. If it is your first rodeo, people have escape before you... I'm sure you'll be fine. Deploy on deploy.heroctf.fr Format : <REDACTED_FLAG> Author : Log_s

## Concept

Welcome in jail. If it's not your first time, you should be out quickly. If it is your first rodeo, people have escape before you... I'm sure you'll be fine. Deploy on deploy.heroctf.fr Format : <REDACTED_FLAG> Author : Log_s

## Objective

Reproduce the documented solution for PyJail and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write up

## Tools

python

## Phases

### analysis: Write up

They are countless ways to espape this pyjail. The easiest way to get a command execution in most pyjails is to find a way to either the import function, or directly to the os module. In this case, the payload is the following : The detailed steps of this method are described here : https://ctftime.org/writeup/25816 But like I said, you probably found your own way, as this pyjail was pretty open x). The next should not be that easy !

```python
print(().__class__.__base__.__subclasses__()[132].__init__.__globals__['popen']('cat pyjail.py').read())
```

## Source

- Repository: `HeroCTF/HeroCTF_v5`
- Path: `Misc/pyjail/README.md`
- Commit: `2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0`
- URL: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Misc/pyjail/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
