# solve

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FDE91F79D5EF5187`
> Repository: UofTCTF/uoftctf-2026-chals-public
> Original path: symbol-of-hope/solve/solve.py
> Source: https://github.com/UofTCTF/uoftctf-2026-chals-public/blob/8519e2bb29b3e49b0e48a2078728f9fc6e6cb0ac/symbol-of-hope/solve/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Uoftctf 2026 Chals Public
**Difficulty:** 

## Description

!/usr/bin/env python3 run `upx -d checker` before executing this script

## Concept

!/usr/bin/env python3 run `upx -d checker` before executing this script

## Objective

Use the documented solve script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solve
- miscellaneous
- Python

## Tools

python

## Phases

### analysis: Review the documented script

!/usr/bin/env python3 run `upx -d checker` before executing this script

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solve

Run the documented solve script with challenge-specific values.

```python
#!/usr/bin/env python3
import angr
import claripy
# run `upx -d checker` before executing this script
def main():
    proj = angr.Project("./checker", auto_load_libs=False)
    flag_len = 44
    flag_chars = [claripy.BVS(f"b{i}", 8) for i in range(flag_len)]
    flag = claripy.Concat(*flag_chars)
    stdin = claripy.Concat(flag, claripy.BVV(b"\n"))
    simfile = angr.SimFileStream(name="stdin", content=stdin, has_end=False)
    state = proj.factory.full_init_state(stdin=simfile)
    prefix = b"<REDACTED_FLAG>"))

    simgr = proj.factory.simgr(state)

    def success(s):
        out = s.posix.dumps(1)
        return b"Yes" in out

    simgr.explore(find=success)

    if simgr.found:
        found = simgr.found[0]
        model = found.solver.eval(flag, cast_to=bytes)
        print(model.decode("ascii", errors="replace").strip())
    else:
        print("No solution found")

if __name__ == "__main__":
    main()
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `UofTCTF/uoftctf-2026-chals-public`
- Path: `symbol-of-hope/solve/solve.py`
- Commit: `8519e2bb29b3e49b0e48a2078728f9fc6e6cb0ac`
- URL: https://github.com/UofTCTF/uoftctf-2026-chals-public/blob/8519e2bb29b3e49b0e48a2078728f9fc6e6cb0ac/symbol-of-hope/solve/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
