# very-safe-pickle

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F40E7D58FDFE99B1`
> Repository: infobahnctf/CTF-2025
> Original path: misc/very-safe-pickle/README.md
> Source: https://github.com/infobahnctf/CTF-2025/blob/4fd49c2a87ef83fbb19d5eb674b149c99a43122d/misc/very-safe-pickle/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF 2025
**Difficulty:** 

## Description

Public ctf 2025 write-up for very-safe-pickle.

## Concept

Public ctf 2025 write-up for very-safe-pickle.

## Objective

Reproduce the documented solution for very-safe-pickle and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python, strings

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
def load_build(self):
    stack = self.stack
    state = stack.pop()
    inst = stack[-1]
    setstate = getattr(inst, "__setstate__", _NoValue)
    if setstate is not _NoValue:
        setstate(state)
        return
    slotstate = None
    if isinstance(state, tuple) and len(state) == 2:
        state, slotstate = state
    if state:
        inst_dict = inst.__dict__
        intern = sys.intern
        for k, v in state.items():
            if type(k) is str:
                inst_dict[intern(k)] = v
            else:
                inst_dict[k] = v
    if slotstate:
        for k, v in slotstate.items():
            setattr(inst, k, v)
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
import enum

def f(arg):
    print('f is called with:', arg)

enum.__dict__["__getattr__"] = f
getattr(enum, 'foobar') # prints "f is called with: foobar"
```

## Source

- Repository: `infobahnctf/CTF-2025`
- Path: `misc/very-safe-pickle/README.md`
- Commit: `4fd49c2a87ef83fbb19d5eb674b149c99a43122d`
- URL: https://github.com/infobahnctf/CTF-2025/blob/4fd49c2a87ef83fbb19d5eb674b149c99a43122d/misc/very-safe-pickle/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
