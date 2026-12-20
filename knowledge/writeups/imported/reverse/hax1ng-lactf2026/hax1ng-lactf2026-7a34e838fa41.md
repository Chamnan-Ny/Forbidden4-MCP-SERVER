# Three-Sat Problem Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1FB741672937B75A`
> Repository: hax1ng/LACTF2026
> Original path: rev/three_sat_problem/README.md
> Source: https://github.com/hax1ng/LACTF2026/blob/53a87adf323c6e03326965f13b4286ea2867df82/rev/three_sat_problem/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** LACTF 2026
**Difficulty:** 

## Description

We're given a binary called three_sat_problem. When you run it, it asks: And waits for input. If you type something wrong, it says "I see you haven't." Pretty rude, honestly.

## Concept

We're given a binary called three_sat_problem. When you run it, it asks: And waits for input. If you type something wrong, it says "I see you haven't." Pretty rude, honestly.

## Objective

Reproduce the documented solution for Three-Sat Problem Writeup and recover the flag.

## Prerequisites

- Binary Ninja (for reversing) Python + Z3 (for SAT solving) Way too much coffee Writeup by someone who now knows way more about SAT problems than they ever wanted to.*

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The Challenge
- The Monster Function
- Finding the Bug
- The Solution

## Tools

python, z3

## Phases

### analysis: The Challenge

We're given a binary called three_sat_problem. When you run it, it asks: And waits for input. If you type something wrong, it says "I see you haven't." Pretty rude, honestly.

**Expected:** Have you solved the Three-Sat Problem?

### analysis: The Monster Function

The validation function sub_401289 is absolutely massive - over 13,000 lines of intermediate code. Looking at it, it's doing exactly what I described above: checking hundreds of 3-SAT clauses. The structure looks like: If the result is non-zero (meaning ALL clauses are satisfied), we win.

Documented artifact:
result = (bit_A OR bit_B OR bit_C)
       AND (bit_D OR NOT bit_E OR bit_F)
       AND (NOT bit_G OR bit_H OR bit_I)
       AND ... (repeat ~2800 times)

**Expected:** the result is non-zero (meaning ALL clauses are satisfied), we win.

### analysis: Finding the Bug

I used Z3's MaxSAT feature to find out how many clauses COULD be satisfied with bit754=1. The answer: 2847 out of 2848. Only ONE clause was causing the entire formula to be unsatisfiable: This clause was extracted from line 13754 in the IL, where a register rcx#60 was being AND-ed with something else. But tracing back, this clause seemed fishy - it was likely a bug in my extraction logic where register state wasn't being tracked correctly through some complex operation.

**Expected:** Clause 2833: bit_1095 OR bit_0 must be True

### exploitation: The Solution

Simple fix: just remove that one bad clause and solve again. Z3 found a solution in seconds. I converted it to a string of '0's and '1's and fed it to the binary:

```python
# Remove the problematic clause
clauses = [c for c in clauses if c['lits'] != [(1095, True), (0, True)]]

# Solve with Z3
solver = Solver()
solver.add(bits[754] == True)  # Required by main
for clause in clauses:
    solver.add(Or(*[bits[i] if pos else Not(bits[i]) for i, pos in clause]))

result = solver.check()  # sat!
```

### exploitation: The Solution (command 2)

Simple fix: just remove that one bad clause and solve again. Z3 found a solution in seconds. I converted it to a string of '0's and '1's and fed it to the binary:

```bash
python3 solve.py | ./three_sat_problem
Have you solved the Three-Sat Problem?
Incredible! Let me get the flag for you...
<REDACTED_FLAG>
```

## Lessons Learned

- SAT solvers are your friend - Z3 can handle thousands of clauses easily 2.
- MaxSAT is great for debugging - When regular SAT fails, MaxSAT tells you exactly which clauses are problematic 3.
- Extraction is tricky - One wrong clause out of 2848 was enough to make the whole thing unsolvable 4.
- Trust but verify - Always test partial solutions to narrow down issues

## Source

- Repository: `hax1ng/LACTF2026`
- Path: `rev/three_sat_problem/README.md`
- Commit: `53a87adf323c6e03326965f13b4286ea2867df82`
- URL: https://github.com/hax1ng/LACTF2026/blob/53a87adf323c6e03326965f13b4286ea2867df82/rev/three_sat_problem/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
