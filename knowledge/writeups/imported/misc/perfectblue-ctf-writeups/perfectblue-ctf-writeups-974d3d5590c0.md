# prog03

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-10794A6EE7B8B59B`
> Repository: perfectblue/ctf-writeups
> Original path: 2020/whitehat-grandprix-2020/prog03/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2020/whitehat-grandprix-2020/prog03/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** 2020
**Difficulty:** 

## Description

WhiteHat 2020 Quals: Programming 03 =============================== In this challenge, we are give two random boolean expressions, and are asked to evaluate if they are equivalent: They start off simple, but we can assume that it will get much more complex towards the end, so we have to write a solver for this. SAT Solvers can easily do this for us. We need to parse the equations into the format for the SAT solver and then check if they are equivalent or not. If you are stupid like me and do not know that there exist libraries that can do this for you, you can waste time writing a stack based parse for the infix operations, and lose first blood. See parse_expr in solve.py for how it is done. Once we have the expression parsing implemented, we can give it to a SAT solver and ask it to check if they are different or not. We tell the SAT solver that the two expressions are not equivalent to

## Concept

WhiteHat 2020 Quals: Programming 03 =============================== In this challenge, we are give two random boolean expressions, and are asked to evaluate if they are equivalent: They start off simple, but we can assume that it will get much more complex towards the end, so we have to write a solver for this. SAT Solvers can easily do this for us. We need to parse the equations into the format for the SAT solver and then check if they are equivalent or not. If you are stupid like me and do not know that there exist libraries that can do this for you, you can waste time writing a stack based parse for the infix operations, and lose first blood. See parse_expr in solve.py for how it is done. Once we have the expression parsing implemented, we can give it to a SAT solver and ask it to check if they are different or not. We tell the SAT solver that the two expressions are not equivalent to

## Objective

Reproduce the documented solution for prog03 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
Given two expressions, are they equal? Enter either [YES/NO]
E1: ~(A+A)
E2: (~A)
>

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```py
while True:
    e1 = proc.recvline().strip().split(": ")[1]
    e2 = proc.recvline().strip().split(": ")[1]
    print e1
    print e2

    z1 = parse_expr(e1)
    z2 = parse_expr(e2)
    print z1
    print z2
    s = Solver()
    s.add(z1 != z2)
    if s.check() == unsat:
        print "YES"
        proc.sendline("YES")
    else:
        print "NO"
        proc.sendline("NO")
    print proc.recvline()
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
> Very well, you've done it the right way! Your flag is: <REDACTED_FLAG>

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2020/whitehat-grandprix-2020/prog03/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2020/whitehat-grandprix-2020/prog03/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
