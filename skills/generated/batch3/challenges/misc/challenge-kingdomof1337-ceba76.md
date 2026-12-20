---
id: challenge-kingdomof1337-ceba76
name: kingdomof1337
description: The Target is to get the flag that is somewhere on the server where vuln.py is running. The servers vuln.py could be run by connecting to it using netcat. A pyc file of vuln.py was provided.
category: misc
triggers: [kingdomof1337, general, dbh 2023 qualifiers]
tools: [netcat, python, file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: gh05t-1337-ctf-writeups-6861dbf8a691
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# kingdomof1337

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `gh05t-1337-ctf-writeups-6861dbf8a691.json` (`TECH-FF950415E031232C`)
**Source validation:** `imported`

## When to use

- kingdomof1337
- general
- DBH 2023 Qualifiers

## Steps

### 1. Solution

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

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
