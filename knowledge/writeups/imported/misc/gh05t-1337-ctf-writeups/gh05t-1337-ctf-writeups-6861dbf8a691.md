# kingdomof1337

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FF950415E031232C`
> Repository: Gh05t-1337/CTF-Writeups
> Original path: DBH2023-Qualifiers/kingdom1337/Readme.md
> Source: https://github.com/Gh05t-1337/CTF-Writeups/blob/4c43d13e2c10e47ae4cdd4ca1d67f3a973209ec3/DBH2023-Qualifiers/kingdom1337/Readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** DBH 2023 Qualifiers
**Difficulty:** 

## Description

The Target is to get the flag that is somewhere on the server where vuln.py is running. The servers vuln.py could be run by connecting to it using netcat. A pyc file of vuln.py was provided.

## Concept

The Target is to get the flag that is somewhere on the server where vuln.py is running. The servers vuln.py could be run by connecting to it using netcat. A pyc file of vuln.py was provided.

## Objective

Reproduce the documented solution for kingdomof1337 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

netcat, python, file

## Phases

### exploitation: Solution

Using a pyc decompiler like pycdc, one can get most of the python code of vuln.py. using a debugger like trepan-xpy, one can understand it further (see decompiled.py for my decompilation). The important functions are run_message and King.modt: We want king.modt to return f'''{popen('echo ' + say).read().strip()}!''', so we can inject bash code. Therefore, we somehow need to add a shout attribute to king during run_message. This can be accomplished using following json: Why does this work? Well,

```python
class King(Kingdom):    
    def motd(self):
        say = self.shout if hasattr(self, 'shout') else 'I have no messages today.'
        if not hasattr(self, 'shout'):
            return say

        return f'''{popen('echo ' + say).read().strip()}!'''

def run_message(src, dst):
    for k, v in src.items():
        if hasattr(dst, '__getitem__'):
            if dst.get(k) and type(v) == dict:
                run_message(v, dst.get(k))
                continue
            dst[k] = v
            continue
        if hasattr(dst, k) and type(v) == dict:
            run_message(v, getattr(dst, k))
            continue
        setattr(dst, k, v)
```

**Expected:** {"__class__":{"__base__":{"__base__":{"__base__":{"shout":"our_message"}}}}}

## Source

- Repository: `Gh05t-1337/CTF-Writeups`
- Path: `DBH2023-Qualifiers/kingdom1337/Readme.md`
- Commit: `4c43d13e2c10e47ae4cdd4ca1d67f3a973209ec3`
- URL: https://github.com/Gh05t-1337/CTF-Writeups/blob/4c43d13e2c10e47ae4cdd4ca1d67f3a973209ec3/DBH2023-Qualifiers/kingdom1337/Readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
