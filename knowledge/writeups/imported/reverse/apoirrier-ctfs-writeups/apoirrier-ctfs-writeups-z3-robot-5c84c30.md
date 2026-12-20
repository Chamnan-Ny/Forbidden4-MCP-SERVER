# z3 robot

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-316972E1F43962AC`
> Repository: apoirrier/CTFs-writeups
> Original path: SharkyCTF2020/Reversing/z3_robot.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/SharkyCTF2020/Reversing/z3_robot.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** SharkyCTF 2020
**Difficulty:** 

## Description

We are given a binary. Let's run it. The robot asks for a Passz3rd. Let's reverse the binary to find the password with Ghidra. Well this looks intimidating, but actually it is quite simple: the code prints the welcome message, asks for our input (the fgets line), replace the \n by 0 and pass this string to check_flag. If it is correct, it prints a robot and Well done, ..., otherwise it prints the robot and 3Z Z3 z3 zz3 3zz33. What about the check_flag function? This one is really messy, there are a bunch of checks, if they are all true the function returns 1 and 0 otherwise. No way I'm trying to reverse thoses checks by hand!

## Concept

Reproduce the documented solution for z3 robot and recover the flag.

## Objective

Reproduce the documented solution for z3 robot and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Solution

## Tools

python, gdb, ghidra, z3

## Phases

### exploitation: Solution

The challenge description hints for using Z3 which is an SMT solver (it solves satisfiability problems). This is exactly what we need here, however it is quite cumbersome to transform the C program into something readable for Z3. Instead I'm using Angr symbolic execution feature, which is also based on Z3. Using gdb, I retrieve the addresses of main, of the success and of the failure instructions. Flag:

```python
import angr

proj = angr.Project('./z3_robot')

state = proj.factory.blank_state(addr=0x401337) # Address of main
good = 0x401329 # Address of print flag
bad = 0x401330 # Address of print failure
simgr = proj.factory.simgr(state)
print(simgr)
print(simgr.active)
print(simgr.explore(find=good,avoid=bad))
s = simgr.found[0]
print(s.posix.dumps(1))

result = s.posix.dumps(0)
print(result)
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `SharkyCTF2020/Reversing/z3_robot.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/SharkyCTF2020/Reversing/z3_robot.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
