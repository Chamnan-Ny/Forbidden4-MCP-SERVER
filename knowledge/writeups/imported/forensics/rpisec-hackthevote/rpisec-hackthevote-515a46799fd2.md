# sol

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-42454880FF160BD5`
> Repository: RPISEC/HackTheVote
> Original path: 2020/forensics/caught/sol/solve.py
> Source: https://github.com/RPISEC/HackTheVote/blob/266fab23b441169435aa9fbaa8814cf33250b293/2020/forensics/caught/sol/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** 2020
**Difficulty:** 

## Description

Found using the asidstory plugin with the CLI interface # Build buffer of memory being written # Search for password every 1k characters

## Concept

Found using the asidstory plugin with the CLI interface # Build buffer of memory being written # Search for password every 1k characters

## Objective

Use the documented sol script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- sol
- forensics

## Phases

### analysis: Review the documented script

Found using the asidstory plugin with the CLI interface # Build buffer of memory being written # Search for password every 1k characters

**Expected:** The script's inputs and assumptions match the target.

### exploitation: sol

Run the documented sol script with challenge-specific values.

```python
import re
from pandare import Panda

panda = Panda(generic='x86_64')
panda.load_plugin('osi')

# Found using the asidstory plugin with the CLI interface
passwd_asid = 0x3bd7c000

flag_re = re.compile(rb"<REDACTED_FLAG>")

pass_buf=b""
@panda.cb_virt_mem_after_write(enabled=False)
def mem_write(env, pc, addr, size, buf):
    # Build buffer of memory being written
    try:
        current_write = panda.virtual_memory_read(env, addr, size, fmt='str')
    except: # bad mem read
        return

    global pass_buf
    pass_buf += current_write

    # Search for password every 1k characters
    if len(pass_buf) > 1000:
        matches = flag_re.findall(pass_buf)
        if len(matches):
            print(matches)
        else:
            pass_buf = b""

@panda.cb_asid_changed
def asid_changed(cpu, old_asid, new_asid):
    '''
    Only enable callback when we're in passwd
    '''
    if new_asid == passwd_asid:
        panda.enable_callback('mem_write')
    else:
        panda.disable_callback('mem_write')
    return 0

panda.enable_memcb()
panda.run_replay('vote')
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `RPISEC/HackTheVote`
- Path: `2020/forensics/caught/sol/solve.py`
- Commit: `266fab23b441169435aa9fbaa8814cf33250b293`
- URL: https://github.com/RPISEC/HackTheVote/blob/266fab23b441169435aa9fbaa8814cf33250b293/2020/forensics/caught/sol/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
